# Instalar ou atualizar ferramentas no Kali

## Preparar a conta e as ferramentas de uma vez

Dentro da pasta do projeto em um Kali ARM64 ou AMD64 com `python3-apt`, execute uma vez com a conta que já administra a máquina.

```bash
sudo ./install.sh --auto
```

O modo automático atualiza o catálogo do APT, calcula as dependências, cria a conta local `diogo` se necessário e tenta instalar ou atualizar as **28 ferramentas** dos seis perfis. O único pedido de autorização é o do próprio `sudo`, quando necessário. O script não inicia os outros instaladores nem cria pastas de projetos, clientes, laboratórios ou relatórios.

**Para uma conta nova**, defina a senha na conta administrativa atual antes de trocar de usuário. Sem esse passo, o login por senha fica bloqueado.

```bash
sudo passwd diogo
```

Se `diogo` já existia, a senha, os grupos, os arquivos e o shell são preservados. Não é necessário redefinir a senha.

Para ver o plano antes, use `./install.sh --auto --dry-run`. A prévia usa os índices existentes e não altera contas nem pacotes. Consulte o [catálogo completo dos 33 módulos](CATALOGO.md) para distinguir as 28 ferramentas das demais entradas.

### Como o modo automático escolhe os pacotes

O instalador calcula o conjunto completo. Se alguma mudança atingir pacotes protegidos, ele descarta o plano e tenta uma seleção menor, acumulando as ferramentas compatíveis em ordem alfabética. Só aplica uma transação depois de conferir novamente o conjunto final. Pacotes ausentes no catálogo ou recusados aparecem com o motivo e o programa termina com código 2 em caso de instalação parcial. Uma falha no APT ou no dpkg interrompe o processo. A criação da conta e a instalação de pacotes são operações separadas e uma falha posterior não desfaz a conta criada.

A instalação usa as respostas padrão do Debconf e preserva arquivos locais de configuração modificados. O `needrestart` opera em modo de listagem. O sistema e os próprios programas podem criar suas pastas habituais. O instalador não cria uma árvore de trabalho no diretório pessoal.

## Escolher só algumas ferramentas

Use `./install.sh --tools` para ver os nomes aceitos. Nesse modo, sem `--apply`, o instalador apenas mostra o plano.

| Perfil | Ferramentas | Uso |
| --- | --- | --- |
| `terminal` | Micro, tmux, fzf, ripgrep, fd-find, jq, yq, 7zip, htop, dos2unix | Editar arquivos, manter sessões, filtrar logs e tratar dados |
| `pcap` | Wireshark, TShark, tcpdump | Inspecionar capturas de rede |
| `auditoria` | Lynis, ShellCheck, lnav, Gitleaks | Revisar a máquina local, scripts, logs e segredos expostos em código próprio |
| `cloud` | AWS CLI, Trivy | Administrar a conta e revisar imagens locais de contêineres |
| `forense` | YARA, Sleuth Kit, ExifTool, hashdeep, sqlite3, SQLite Browser | Examinar cópias de arquivos, metadados, imagens de disco e bases SQLite |
| `relatorios` | LibreOffice Writer, Pandoc, Flameshot | Capturar evidências e produzir relatórios |

## Prévia seletiva

Use uma instalação do Kali ARM64 ou AMD64 com o Python 3 do sistema e o pacote `python3-apt`. O script lê os índices locais dos repositórios já configurados. Em uma instalação nova ou com índices antigos, `sudo apt-get update` atualiza o catálogo de pacotes. Essa etapa é separada no modo seletivo. O modo automático renova os índices por conta própria.

Comece com uma prévia. Cada linha mostra a versão anterior e a candidata, inclusive para dependências. O final informa o download e a estimativa de espaço em disco.

```bash
./install.sh --tools terminal pcap
```

Para escolher apenas alguns programas, use os nomes exibidos na lista.

```bash
./install.sh --tools micro tmux tshark exiftool
```

Se quiser aplicar uma seleção, repita-a com `sudo` e `--apply`. O instalador calcula o plano novamente, mostra todas as mudanças e pede `APLICAR`. Qualquer outra resposta cancela. A transação usa o plano que aparece nessa confirmação.

```bash
sudo ./install.sh --tools micro tmux tshark exiftool --apply
```

## Manutenção

Para consultar apenas as ferramentas dos perfis que já estão instaladas, use o primeiro comando. O segundo limita a consulta a dois perfis.

```bash
./install.sh --tools --installed-only
./install.sh --tools --installed-only cloud auditoria
```

Nesse modo, uma ferramenta ausente fica de fora. Uma versão nova ainda pode exigir dependências novas. A versão candidata vem do APT do Kali e pode diferir da última versão publicada pelo autor.

Os módulos `21`, `24`, `25` e `30` oferecem prévias de cloud, forense, relatórios e atualização das ferramentas instaladas, respectivamente. Para aplicar uma seleção, use a entrada `--tools`. O antigo `--dry-run --module` apenas imprime o caminho do módulo.

## Quando o plano é recusado

- O instalador considera todos os pacotes da transação. Recusa remoções, reinstalações, downgrades, alterações em pacotes retidos, outras arquiteturas e mudanças em pacotes já instalados fora da seleção.
- O filtro usa a seção do APT e os nomes dos pacotes e das fontes para rejeitar pacotes de kernel, módulos, firmware, inicialização, DKMS e compilação cruzada. Aceita versões com origem Kali autenticada e arquitetura nativa ou `all`. As preferências para recomendações e sugestões valem só no processo atual.
- Se uma dependência já instalada precisar de atualização, a prévia seletiva rejeita a transação inteira. Reduza a seleção para localizar qual ferramenta exige a mudança. Se o dpkg tiver pendências, consulte `dpkg --audit`.
- O filtro abrange o plano de pacotes. Scripts de manutenção e gatilhos dos pacotes aceitos ainda podem executar tarefas locais. A prévia não executa esses scripts.

Os demais módulos são independentes. O módulo `05` oferece uma atualização geral do sistema e os módulos antigos têm suas próprias regras de instalação. O fluxo `--tools` não chama esses módulos, não altera repositórios nem adiciona arquiteturas.

## Outras operações do projeto

```bash
./install.sh --list
./install.sh --validate
```

O primeiro comando lista os módulos. O segundo verifica a sintaxe Bash. A verificação de sintaxe Bash não cobre o código Python dos perfis.
