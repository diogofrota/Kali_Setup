#!/usr/bin/env bash
# Módulo 01. Configura somente uma nova conta local do proprietário da máquina.
set -Eeuo pipefail
umask 077
export PATH=/usr/sbin:/usr/bin:/sbin:/bin
readonly account='diogo'
readonly account_home="/home/$account"

fail() {
    printf '%s\n' "$*" >&2
    exit 1
}

case "$*" in
    ''|--defer-password|--preview) ;;
    *) fail 'Uso: 01-create-user.sh [--defer-password | --preview]' ;;
esac
if [[ "${1:-}" != --preview && $EUID -ne 0 ]]; then
    fail 'Execute como administrador.'
fi
grep -Eq '^ID="?kali"?$' /etc/os-release || fail 'Esta configuração requer Kali Linux.'
if getent passwd "$account" >/dev/null; then
    getent -s files passwd "$account" >/dev/null ||
        fail 'Já existe uma identidade externa chamada diogo. Conta preservada.'
    printf 'A conta local %s já existe. Senha, shell, grupos e arquivos preservados.\n' "$account"
    exit 0
fi
if [[ -e "$account_home" || -L "$account_home" ]] || getent group "$account" >/dev/null; then
    fail 'Já existe a pasta pessoal ou o grupo diogo sem a conta correspondente. Nada foi sobrescrito.'
fi
getent group sudo >/dev/null || fail 'Grupo sudo ausente.'
[[ -x /bin/bash ]] || fail 'Bash ausente.'
if [[ "${1:-}" == --preview ]]; then
    printf 'Criaria diogo com /home/diogo, Bash e grupo sudo.\n'
    exit 0
fi

# useradd inicia a conta bloqueada. A senha fica exclusivamente a cargo do passwd.
useradd --create-home --home-dir "$account_home" --user-group --groups sudo \
    --shell /bin/bash --comment 'Diogo Frota' "$account"
printf 'Conta %s criada com a pasta pessoal padrão.\n' "$account"
if [[ "${1:-}" == --defer-password ]]; then
    printf 'Antes do primeiro login, defina a senha pela conta atual com sudo passwd diogo.\n'
else
    passwd "$account" || fail 'A conta ficou bloqueada. Para definir a senha, use sudo passwd diogo.'
fi
