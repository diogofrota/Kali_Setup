"""Perfis locais de ferramentas. O modo automático usa apenas os seis perfis locais."""
import argparse
from contextlib import nullcontext
import os
from pathlib import Path
import re
import subprocess
import sys

CONFIG = Path(__file__).resolve().parents[1] / "config"
# Reaproveita ferramentas pontuais sem disparar os módulos de origem.
SHARED = {
    "06-packages-base.txt": {
        "terminal": "tmux fzf ripgrep fd-find jq yq 7zip",
        "auditoria": "shellcheck",
    },
    "14-packages-network.txt": {"pcap": "tcpdump tshark wireshark"},
    "17-packages-vulnerability.txt": {"auditoria": "lynis", "forense": "yara"},
}
PROTECTED = re.compile(
    r"^(?:linux(?:-|$)|kernel|kali-|grub|shim-|initramfs|dracut|u-boot|flash-kernel|"
    r"firmware|kmod|dkms|systemd-boot|efibootmgr|cryptsetup-initramfs|raspi-firmware|"
    r"busybox-initramfs|initramfs-tools|zfs-dkms|kernelstub|refind|lilo|extlinux|syslinux|"
    r"gcc-multilib|.*-multilib|.*-cross(?:-|$)|.*-dkms|.*-microcode)"
)


def inventory(filename):
    path = CONFIG / filename
    for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if not line.strip() or line.startswith("#"):
            continue
        fields = line.split("|")
        if len(fields) != 7:
            raise SystemExit(f"{filename}, linha {number} inválida.")
        name, group, priority, method, package, _, _ = fields
        if method == "apt" and priority in {"CORE", "RECOMMENDED", "OPTIONAL"}:
            if not re.fullmatch(r"[a-z0-9][a-z0-9.+-]+", package):
                raise SystemExit(f"Pacote inválido em {filename}, linha {number}.")
            yield name, group, package


def profiles():
    groups = {}
    for filename, selections in SHARED.items():
        packages = {name: pkg for name, _, pkg in inventory(filename)}
        for group, names in selections.items():
            for name in names.split():
                if name not in packages:
                    raise SystemExit(f"Falta {name} no inventário {filename}.")
                groups.setdefault(group, {})[name] = packages[name]
    for name, group, package in inventory("30-packages-tools.txt"):
        groups.setdefault(group, {})[name] = package
    return groups


def select(groups, items):
    tools = {name: pkg for values in groups.values() for name, pkg in values.items()}
    selected = set()
    for item in items:
        if item in groups:
            selected.update(groups[item].values())
        elif item in tools:
            selected.add(tools[item])
        else:
            raise SystemExit(f"Perfil ou ferramenta desconhecida: {item}. Consulte --tools.")
    return selected


def output(*command):
    return subprocess.check_output(command, text=True).strip()


class Refused(RuntimeError):
    """O conjunto de ferramentas não satisfaz as restrições da instalação."""


def check_plan(cache, targets, arch, held):
    changes = sorted(cache.get_changes(), key=lambda pkg: pkg.fullname)
    blocked = []
    if cache.broken_count or cache.delete_count or cache.req_reinstall_pkgs:
        blocked.append("dependências quebradas, remoção ou reinstalação")
    for pkg in changes:
        name, version = pkg.shortname, pkg.candidate
        if pkg.marked_delete or pkg.marked_downgrade or pkg.marked_reinstall or not version:
            blocked.append(f"{pkg.fullname} (remoção, downgrade ou reinstalação)")
            continue
        if not (pkg.marked_install or pkg.marked_upgrade):
            blocked.append(f"{name} (operação desconhecida)")
        if pkg.installed and name not in targets:
            blocked.append(f"{name} (mudança em dependência já instalada)")
        if name in held or pkg.fullname in held:
            blocked.append(f"{name} (retido)")
        if (version.architecture not in {arch, "all"} or pkg.architecture() != arch
                or (pkg.installed and pkg.installed.architecture != version.architecture)):
            blocked.append(f"{pkg.fullname} (outra arquitetura)")
        if (PROTECTED.match(name) or PROTECTED.match(version.source_name)
                or version.section.split("/")[-1] == "kernel"):
            blocked.append(f"{name} (sistema, inicialização ou kernel)")
        sources = [origin for origin in version.origins if origin.archive != "now"]
        if not sources or not all(origin.trusted and origin.origin == "Kali" for origin in sources):
            blocked.append(f"{name} (sem origem Kali autenticada)")
    if blocked:
        raise Refused("Plano recusado. " + ", ".join(blocked))
    return changes


def resolve(cache, targets, arch, held):
    cache.clear()
    for name in targets:
        pkg = cache[name]
        automatic = pkg.is_installed and pkg.is_auto_installed
        pkg.mark_install(auto_fix=False, auto_inst=True, from_user=not automatic)
    changes = check_plan(cache, targets, arch, held)
    planned = {pkg.shortname: pkg.candidate.version for pkg in changes}
    for name, version in targets.items():
        if planned.get(name) != version:
            raise Refused(f"O APT não resolveu {name} na versão solicitada.")
    return changes


def plan(cache, selected, installed_only, arch, automatic):
    if cache.dpkg_journal_dirty or cache.broken_count or cache.req_reinstall_pkgs:
        raise SystemExit("O APT tem pendências. Resolva-as antes de alterar ferramentas.")
    held = set(output("/usr/bin/apt-mark", "showhold").splitlines())
    targets, skipped = {}, {}
    print(f"Arquitetura nativa: {arch}  |  versões dos índices locais do APT")
    for name in sorted(selected):
        pkg = cache[name] if name in cache else None
        if installed_only and (pkg is None or not pkg.installed):
            continue
        if pkg is None or pkg.candidate is None:
            if not automatic:
                raise SystemExit(f"{name} sem versão candidata. Confira os índices.")
            skipped[name] = "sem versão candidata nos índices"
            continue
        if pkg.installed and not pkg.is_upgradable:
            print(f"  {name:<26} {pkg.installed.version} (sem atualização candidata)")
            continue
        targets[name] = pkg.candidate.version

    try:
        changes = resolve(cache, targets, arch, held)
    except Refused:
        if not automatic:
            raise
        # Considera conjuntos cumulativos. Nunca aplica o plano recusado ou uma
        # ferramenta isolada sem conferir novamente a transação completa.
        accepted = {}
        for name, version in targets.items():
            candidate = {**accepted, name: version}
            try:
                resolve(cache, candidate, arch, held)
            except Refused as exc:
                skipped[name] = str(exc)
            else:
                accepted = candidate
        targets = accepted
        changes = resolve(cache, targets, arch, held)

    for pkg in changes:
        old = pkg.installed.version if pkg.installed else "novo"
        role = "ferramenta" if pkg.shortname in targets else "dependência"
        print(f"  {role:<12} {pkg.fullname:<36} {old} -> {pkg.candidate.version}")
    if changes:
        print(f"Download: {cache.required_download / 2**20:.1f} MiB | "
              f"Impacto no disco: {cache.required_space / 2**20:+.1f} MiB")
    if automatic:
        print(f"{len(selected)} selecionadas, {len(targets)} a instalar ou atualizar, "
              f"{len(selected) - len(targets) - len(skipped)} sem mudança, "
              f"{len(skipped)} pendentes.")
        for name, reason in skipped.items():
            print(f"  Pendente: {name} — {reason}")
    return changes, skipped


def setup_account(preview):
    module = CONFIG.parent / "modules" / "01-create-user.sh"
    if module.is_symlink() or not module.is_file():
        raise SystemExit("Módulo da conta indisponível.")
    subprocess.run([str(module), "--preview" if preview else "--defer-password"], check=True)


def prepare_automatic(apt_pkg):
    os.environ.update(DEBIAN_FRONTEND="noninteractive", APT_LISTCHANGES_FRONTEND="none",
                      NEEDRESTART_MODE="l", UCF_FORCE_CONFFOLD="1")
    apt_pkg.config.set("DPkg::Options::", "--force-confold")
    # Atualiza somente os índices. Nenhum pacote é aplicado por este comando.
    subprocess.run(["/usr/bin/apt-get", "--error-on=any", "update"],
                   check=True, stdin=subprocess.DEVNULL)


def main():
    parser = argparse.ArgumentParser(
        prog="./install.sh --tools", allow_abbrev=False,
        description="Mostra os perfis ou calcula uma transação local com as ferramentas escolhidas.",
    )
    parser.add_argument("items", nargs="*", metavar="perfil-ou-ferramenta")
    parser.add_argument("--installed-only", action="store_true",
                        help="Limita a atualização às ferramentas já instaladas.")
    parser.add_argument("--apply", action="store_true",
                        help="Aplica o plano após confirmação interativa como root.")
    parser.add_argument("--auto", action="store_true",
                        help="Configura a conta e as ferramentas dos seis perfis sem confirmações.")
    parser.add_argument("--dry-run", action="store_true",
                        help="Mostra o plano automático sem alterar contas ou pacotes.")
    args = parser.parse_intermixed_args()
    if args.auto and (args.apply or args.items or args.installed_only):
        parser.error("--auto aceita apenas --dry-run.")
    if args.dry_run and not args.auto:
        parser.error("Para a prévia seletiva, basta omitir --apply.")
    automated_install = args.auto and not args.dry_run
    if automated_install and os.geteuid() != 0:
        parser.error("Use sudo ./install.sh --auto ou ./install.sh --auto --dry-run.")
    groups = profiles()
    if not args.auto and not args.items and not args.installed_only:
        if args.apply:
            parser.error("Escolha um perfil ou uma ferramenta.")
        for name, items in groups.items():
            print(f"{name:<12} {' '.join(items)}")
        print("Para simular, use ./install.sh --tools terminal")
        return
    automatic_groups = ("terminal", "pcap", "auditoria", "cloud", "forense", "relatorios")
    items = automatic_groups if args.auto else (args.items or groups.keys())
    selected = select(groups, items)
    os.environ["PATH"] = "/usr/sbin:/usr/bin:/sbin:/bin"
    if args.apply and (os.geteuid() != 0 or not sys.stdin.isatty() or not sys.stdout.isatty()):
        parser.error("--apply exige sudo e terminal interativo.")
    if os.uname().sysname != "Linux" or not re.search(
        r"""^ID=["']?kali["']?$""", Path("/etc/os-release").read_text(), re.M
    ):
        raise SystemExit("A simulação e a instalação exigem Kali Linux.")
    try:
        import apt
        import apt_pkg
    except ImportError:
        raise SystemExit("O Python do sistema precisa do pacote python3-apt. Operação cancelada.") from None

    apt_pkg.init()
    arch = output("/usr/bin/dpkg", "--print-architecture")
    if arch not in {"arm64", "amd64"} or apt_pkg.config.find("APT::Architecture") != arch:
        raise SystemExit(f"Arquitetura não suportada ou divergente entre APT e dpkg ({arch}).")
    apt_pkg.config.set("APT::Install-Recommends", "false")
    apt_pkg.config.set("APT::Install-Suggests", "false")
    if args.auto:
        setup_account(preview=True)
    if automated_install:
        # Impede que scripts de pacotes leiam respostas do terminal em lote.
        with open(os.devnull, "rb") as empty_input:
            os.dup2(empty_input.fileno(), 0)
        prepare_automatic(apt_pkg)
    apply = args.apply or automated_install
    lock = apt_pkg.SystemLock() if apply else nullcontext()
    with lock:
        if output("/usr/bin/dpkg", "--audit"):
            raise SystemExit("O dpkg tem pendências. Consulte dpkg --audit.")
        cache = apt.Cache()
        changes, skipped = plan(cache, selected, args.installed_only, arch, args.auto)
        if not apply:
            print("Simulação concluída. Nenhuma conta ou pacote alterado.")
            return
        if automated_install:
            setup_account(preview=False)
        if changes:
            if args.apply and input("Digite APLICAR para confirmar este plano: ") != "APLICAR":
                print("Operação cancelada.")
                return
            if not cache.commit(allow_unauthenticated=False):
                raise SystemExit("O APT não concluiu a operação. Confira o estado dos pacotes.")
        else:
            print("Nenhuma mudança de pacotes necessária para o plano aprovado.")
    if skipped:
        print("Execução parcial. Pendências: " + ", ".join(skipped), file=sys.stderr)
        sys.exit(2)
    print("Operação concluída.")


if __name__ == "__main__":
    try:
        main()
    except (OSError, subprocess.CalledProcessError, RuntimeError, SystemError) as exc:
        sys.exit(f"Não foi possível concluir a operação: {exc}")
    except (KeyboardInterrupt, EOFError):
        sys.exit("Operação interrompida.")
