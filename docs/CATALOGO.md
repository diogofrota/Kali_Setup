# Catálogo dos 33 módulos

Há **178 nomes distintos** de ferramentas, pacotes e ambientes de execução nos fluxos ativos, incluindo as alternativas de Docker Compose. O modo automático seleciona **28** deles. Os outros **150** ficam fora desse modo. Sete entradas desativadas aparecem no fim e não entram na contagem.

O levantamento cobre as entradas diretas dos inventários e dos scripts. Não inclui dependências resolvidas pelo gerenciador de pacotes, arquivos auxiliares, comandos de validação nem programas apenas mencionados em comentários. Uma entrada no catálogo não comprova instalação ou disponibilidade em uma arquitetura.

## As 28 ferramentas do modo automático

| Perfil | Quantidade | Nomes do inventário |
| --- | ---: | --- |
| terminal | 10 | `tmux`, `fzf`, `ripgrep`, `fd-find`, `jq`, `yq`, `7zip`, `micro`, `htop`, `dos2unix` |
| pcap | 3 | `tcpdump`, `tshark`, `wireshark` |
| auditoria | 4 | `shellcheck`, `lynis`, `lnav`, `gitleaks` |
| cloud | 2 | `awscli`, `trivy` |
| forense | 6 | `yara`, `sleuthkit`, `exiftool`, `hashdeep`, `sqlite3`, `sqlitebrowser` |
| relatorios | 3 | `libreoffice-writer`, `pandoc`, `flameshot` |

Os nomes de catálogo podem diferir dos nomes dos comandos. Por exemplo, o pacote do ExifTool é `libimage-exiftool-perl` e o executável de `fd-find` no Debian é `fdfind`.

### Onde as 28 entradas aparecem

| Nome | Módulos |
| --- | --- |
| `7zip` | 06, 30 |
| `awscli` | 21, 30 |
| `dos2unix` | 30 |
| `exiftool` | 24, 30 |
| `fd-find` | 06, 30 |
| `flameshot` | 25, 30 |
| `fzf` | 06, 30 |
| `gitleaks` | 30 |
| `hashdeep` | 24, 30 |
| `htop` | 30 |
| `jq` | 06, 30 |
| `libreoffice-writer` | 25, 30 |
| `lnav` | 30 |
| `lynis` | 17, 30 |
| `micro` | 30 |
| `pandoc` | 25, 30 |
| `ripgrep` | 06, 30 |
| `shellcheck` | 06, 30 |
| `sleuthkit` | 24, 30 |
| `sqlite3` | 24, 30 |
| `sqlitebrowser` | 24, 30 |
| `tcpdump` | 06, 14, 30 |
| `tmux` | 06, 30 |
| `trivy` | 21, 30 |
| `tshark` | 14, 30 |
| `wireshark` | 14, 30 |
| `yara` | 17, 24, 30 |
| `yq` | 06, 30 |

## Os outros 150 nomes em ordem alfabética

Cada nome aparece uma vez. A segunda coluna mostra os números dos módulos em que consta como entrada de instalação ou manutenção. Não há execução desses módulos pelo modo automático.

| Nome | Módulos |
| --- | --- |
| `anew` | 11, 15 |
| `apachebench` | 33 |
| `arjun` | 10, 15, 16 |
| `arp-scan` | 14 |
| `assetfinder` | 11, 15 |
| `bombardier` | 33 |
| `build-essential` | 06 |
| `burpsuite` | 16 |
| `bzip2` | 06 |
| `ca-certificates` | 06 |
| `cargo` | 12 |
| `censys` | 10, 15 |
| `chaos-client` | 11, 15 |
| `checkov` | 10, 15 |
| `chromium` | 16 |
| `cmake` | 06 |
| `cmseek` | 31 |
| `cmsmap` | 31 |
| `curl` | 06 |
| `cvemap` | 11, 15, 17 |
| `default-mysql-client` | 14 |
| `detect-secrets` | 10, 15 |
| `dirsearch` | 10, 15, 16 |
| `dnsenum` | 14 |
| `dnsrecon` | 14 |
| `dnsutils` | 06, 14 |
| `dnsx` | 11, 15 |
| `docker-compose` | 13 |
| `docker-compose-plugin` | 13 |
| `docker.io` | 13 |
| `droopescan` | 31 |
| `enum4linux-ng` | 14 |
| `ettercap-text-only` | 14 |
| `exploitdb` | 17 |
| `feroxbuster` | 11, 12, 15, 16 |
| `ffuf` | 11, 15, 16 |
| `file` | 06 |
| `firefox-esr` | 16 |
| `fping` | 14 |
| `g++` | 06 |
| `gatling` | 33 |
| `gau` | 15 |
| `gcc` | 06 |
| `git` | 06 |
| `gnupg` | 06 |
| `gobuster` | 11, 15, 16 |
| `golang-go` | 11 |
| `gospider` | 15 |
| `gowitness` | 15 |
| `grpcurl` | 32 |
| `gzip` | 06 |
| `h2load` | 33 |
| `hakrawler` | 15 |
| `hey` | 33 |
| `hping3` | 14 |
| `httprobe` | 15 |
| `httpx` | 11, 15 |
| `ike-scan` | 14 |
| `impacket` | 10, 15 |
| `interactsh-client` | 11, 15 |
| `iproute2` | 06 |
| `jmeter` | 33 |
| `joomscan` | 31 |
| `jwt_tool` | 32 |
| `k6` | 33 |
| `katana` | 11, 15 |
| `kiterunner` | 32 |
| `ldap-utils` | 14 |
| `less` | 06 |
| `libc6-dev` | 06 |
| `libffi-dev` | 06 |
| `libpcap-dev` | 06 |
| `libssl-dev` | 06 |
| `locust` | 33 |
| `lsb-release` | 06 |
| `make` | 06 |
| `man-db` | 06 |
| `masscan` | 14 |
| `massdns` | 15 |
| `metasploit-framework` | 17 |
| `mitmproxy` | 10, 15, 16 |
| `mtr-tiny` | 06 |
| `naabu` | 11, 15 |
| `nano` | 06 |
| `net-tools` | 06 |
| `netcat-openbsd` | 06, 14 |
| `netdiscover` | 14 |
| `nikto` | 16 |
| `nmap` | 14 |
| `notify` | 11, 15 |
| `nuclei` | 11, 15, 17 |
| `onesixtyone` | 14 |
| `openssh-client` | 06 |
| `openssh-server` | 06 |
| `pipx` | 06, 10 |
| `pkg-config` | 06 |
| `postgresql-client` | 14 |
| `proxychains4` | 14 |
| `puredns` | 15 |
| `python3` | 06, 10 |
| `python3-dev` | 06, 10 |
| `python3-venv` | 06, 10 |
| `qsreplace` | 11, 15 |
| `redis-tools` | 14 |
| `rlwrap` | 06 |
| `roadrecon` | 10, 15 |
| `rsync` | 06 |
| `rustc` | 12 |
| `rustscan` | 12 |
| `samba-common-bin` | 14 |
| `schemathesis` | 32 |
| `scoutsuite` | 10, 15 |
| `screen` | 06 |
| `semgrep` | 10, 15 |
| `shodan` | 10, 15 |
| `shuffledns` | 11, 15 |
| `siege` | 33 |
| `slowhttptest` | 33 |
| `smbclient` | 14 |
| `snmp` | 14 |
| `socat` | 06, 14 |
| `software-properties-common` | 06 |
| `sqlmap` | 10, 15, 16 |
| `sslscan` | 14, 17 |
| `subfinder` | 11, 15 |
| `tar` | 06 |
| `termshark` | 14 |
| `testssl.sh` | 17 |
| `theHarvester` | 10, 15 |
| `traceroute` | 06 |
| `tree` | 06 |
| `uncover` | 11, 15 |
| `unfurl` | 11, 15 |
| `unzip` | 06 |
| `uro` | 10, 15 |
| `vegeta` | 33 |
| `vim` | 06 |
| `wafw00f` | 10, 15, 16 |
| `wapiti` | 17 |
| `waybackurls` | 15 |
| `waymore` | 10, 15 |
| `wget` | 06 |
| `whatweb` | 16, 31 |
| `whois` | 06 |
| `wpprobe` | 31 |
| `wpscan` | 31 |
| `wrk` | 33 |
| `xz-utils` | 06 |
| `zaproxy` | 16 |
| `zip` | 06 |

## Situação dos módulos

| Módulos | O que está no código |
| --- | --- |
| 01 a 04 | Contas, nome da máquina e configuração local. O automático usa apenas a parte de criação da conta do 01. |
| 05 | Manutenção geral do sistema, fora do automático. |
| 06 | 55 entradas de base. |
| 07 a 09 | Pastas, shell e Git. Não há lista de novos pacotes. |
| 10 e 11 | 20 e 20 entradas, contando também os ambientes de execução. |
| 12 e 13 | 4 entradas e 3 nomes. As duas formas do Compose são alternativas. |
| 14 a 17 | 28, 43, 14 e 9 entradas. O 15 reutiliza os inventários 10 e 11. Uma referência com método Git é apenas informativa no 15. |
| 18, 19, 20, 22, 23, 26, 27, 28 e 29 | Somente planejamento. Esses scripts exibem mensagens e não instalam ferramentas. |
| 21, 24 e 25 | Prévias dos perfis cloud, forense e relatórios. |
| 30 | Consulta atualizações entre as 28 ferramentas que já estiverem instaladas. |
| 31, 32 e 33 | 7, 4 e 12 entradas. |

Os scripts auxiliares de consulta e manutenção usam os mesmos inventários. O arquivo de opcionais também repete nomes já contados. Em alguns módulos antigos, a marca `OPTIONAL` permite a instalação quando o módulo é executado. Ela não é um pedido de confirmação.

## Sete entradas desativadas

`aquatone`, `crackmapexec`, `ripgen`, `rusthound-ce`, `findomain`, `eyewitness`, `urldedupe`.

Esses registros têm método `disabled`. Não fazem parte dos 178 nomes ativos.
