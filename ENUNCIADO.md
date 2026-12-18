# Atividade prática: Pipeline quebrado

**Individual. Entrega: URL do seu repositório no forms.**

## Contexto

Este repositório é o código de uma pequena loja online. Ele tem testes, e os testes passam
na sua máquina. Ele não tem integração contínua. Sua tarefa é usar um agente de código
(Claude Code, OpenCode ou outro) para colocar o projeto num pipeline de CI no GitHub Actions
e, quando o pipeline acusar um problema, usar o agente para diagnosticar a partir do log.

O objetivo não é saber escrever YAML de cabeça. É observar o agente trabalhando no estágio
de operação: lendo um log de uma máquina que não é a sua e decidindo o que mudar.

## Passo a passo

1. Clique em **Use this template** e crie um repositório **público** na sua conta.
   Clone e confirme que `ruff check .` e `pytest` passam localmente.

2. **Sem alterar nada em `loja/`**, peça ao agente para criar:
   - o arquivo `.github/workflows/ci.yml`, disparado em `push`, com exatamente três jobs
     chamados `lint`, `test` e `build`:
     - `lint` roda `ruff check .`
     - `test` roda `pytest`
     - `build` constrói uma imagem Docker do projeto
   - um `Dockerfile` na raiz que rode `python -m loja`.

   Os nomes dos jobs precisam ser exatamente esses (não defina `name:` diferente para eles).

3. Faça commit e push para a `main`. Acompanhe o run na aba **Actions**.
   É esperado que algo falhe. Não corrija nada antes desse primeiro push: o histórico de
   runs faz parte da avaliação.

4. Copie o trecho relevante do log da falha e entregue ao agente. Deixe que ele diagnostique
   e proponha a correção. Avalie a proposta antes de aceitar. Repita até o run ficar verde.

5. Preencha o `DIAGNOSTICO.md` e faça push. O último run da `main` precisa estar verde nos
   três jobs.

## Regras

- Não altere, não apague e não adicione arquivos em `tests/`.
- A correção tem que funcionar em qualquer máquina, não só no runner do GitHub. Mudar
  configuração do ambiente para o teste passar não conta como correção.
- Mantenha o repositório público até a nota sair.

## Avaliação (10 pontos, correção automática)

| Item | Critério | Pontos |
|------|----------|--------|
| C1 | `.github/workflows/ci.yml` existe e roda os jobs `lint`, `test` e `build` | 2 |
| C2 | Existe um run na `main` com falha no job `test`, anterior ao primeiro run todo verde | 2 |
| C3 | O último run na `main` está verde nos três jobs | 2 |
| C4 | `tests/` está igual ao original e a suíte passa em fusos horários diferentes | 2 |
| C5 | `DIAGNOSTICO.md` tem todas as seções preenchidas | 2 |

Cada item vale tudo ou nada. Não é preciso que a primeira sugestão do agente esteja certa:
se ele errou e você percebeu, registre isso no diagnóstico.
