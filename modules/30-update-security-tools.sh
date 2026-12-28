#!/usr/bin/env bash
# Atualizações das ferramentas presentes nos perfis locais. Simula por padrão.
set -Eeuo pipefail
umask 077
root="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd -P)"
exec /usr/bin/python3 -I "$root/scripts/tool_profiles.py" --installed-only "$@"
