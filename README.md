# Pazi88 M50TU — continuar no Codex CLI

Pacote de transferência de contexto (08/12/2026). Não é uma exportação integral da conversa ChatGPT.

A [auditoria r3 de 09/12/2026](bom/Pazi88_M50TU_Rev2.3_OEM_AC_BARO_auditoria_r3.xlsx) adota o hardware publicado por Pazi88 como referência de projeto. As [pendências](PENDENCIAS.md) registram a situação das cotações, dos substitutos e da montagem física. [Repositório do autor](https://github.com/pazi88/Speeduino-M5x-PCBs)

## Windows (PowerShell)
1. Instale Node.js LTS em https://nodejs.org/ se ainda não tiver. Reabra o terminal.
2. Execute `node --version` e `npm --version`.
3. Instale: `npm install -g @openai/codex@latest`.
4. Verifique: `codex --version`. Execute `codex login` e autentique com sua conta ChatGPT (ou execute `codex` e siga a autenticação).
5. Extraia o ZIP e entre na pasta `Pazi88_M50TU`. Exemplo: `cd "$HOME\Downloads\Pazi88_M50TU"` (ajuste ao local de extração).
6. Inicie: `codex --search --sandbox workspace-write --ask-for-approval on-request`.
7. Cole o conteúdo de PROMPT_RETOMADA.md. AGENTS.md será lido automaticamente no início da sessão.
8. Para retomar depois, na mesma pasta: `codex resume --last`.

Se PowerShell bloquear npm.ps1 ou codex.ps1, tente `npm.cmd install -g @openai/codex@latest` e `codex.cmd --version` / `codex.cmd login` / `codex.cmd --search --sandbox workspace-write --ask-for-approval on-request`, ou use Prompt de Comando. Não é preciso desativar a política de execução global.

## macOS / Linux
Com Node.js LTS instalado: `npm install -g @openai/codex@latest`, `codex --version`, `codex login`. Entre na pasta extraída e use o mesmo comando Codex do passo 6. No macOS, outra opção é `brew install --cask codex` se disponível.

## Dependências opcionais para ler os arquivos
Python 3 e um ambiente virtual. Windows: `py -m venv .venv`, `.\.venv\Scripts\python.exe -m pip install -r requirements.txt`. Linux/macOS: `python3 -m venv .venv`, `.venv/bin/python -m pip install -r requirements.txt`. Codex CLI não depende dessas bibliotecas para iniciar; servem à auditoria de arquivos.

## Referências oficiais
- https://developers.openai.com/codex/cli
- https://developers.openai.com/codex/cli/reference
- https://developers.openai.com/codex/guides/agents-md
- https://help.openai.com/pt-br/articles/11369540-using-codex-with-your-chatgpt-plan

## Privacidade
O PDF Proesi contém informações pessoais. Não publique o ZIP ou fontes em repositórios públicos. O .gitignore exclui o PDF e dados locais, mas não protege um arquivo previamente rastreado. Nenhuma credencial está incluída. Revise as permissões antes de autorizar acesso à rede ou comandos.
