# TASK-0039 — Publicar imagem versionada do Prefect

## Identificação

- Status: backlog
- Categoria: infraestrutura
- Tipo: criacao
- Etiquetas: [ci-cd, github-actions, prefect]
- Prioridade: P2
- Origem: solicitação para registrar tarefas de CI/CD do projeto.
- Criada em: 2026-11-08
- Atualizada em: 2026-11-08
- Dependências: [TASK-0038](TASK-0038-ci-github-actions.md)

## Objetivo e escopo

Publicar a imagem do worker Prefect após o CI passar em uma referência autorizada. Avaliar GHCR, reutilizar o Dockerfile e usar uma referência imutável por commit ou digest. Coordenar ajustes de build com a [TASK-0036](TASK-0036-reprodutibilidade-dockerfile.md).

## Critérios de aceite

- [ ] A imagem publicada pode ser recuperada pelo digest e rastreada até o commit aprovado. Um CI com falha impede a publicação.

## E01 — Publicar imagem versionada do Prefect

- Status: backlog
- Estimativa: 3.000 tokens
- Arquivos previstos: `.github/workflows/publicar-imagem.yml`, task e índice.
- Resultado e evidências: pendentes.

## Retomada

Definir registro e política de tags após o CI.

## Histórico

| Data | Evento | Evidência |
|---|---|---|
| 2026-11-08 | Tarefa registrada | Solicitação do usuário |
