# TASK-0040 — Configurar deploy e rollback na VPS

## Identificação

- Status: backlog
- Categoria: infraestrutura
- Tipo: criacao
- Etiquetas: [ci-cd, github-actions, prefect]
- Prioridade: P2
- Origem: solicitação para registrar tarefas de CI/CD do projeto.
- Criada em: 2026-11-08
- Atualizada em: 2026-11-08
- Dependências: [TASK-0039](TASK-0039-publicar-imagem-prefect.md) e VPS provisionada

## Objetivo e escopo

Atualizar o worker na VPS via Compose com a imagem publicada, usando disparo manual inicial e um deploy por vez. Preservar volumes, dados e credenciais. Manter o runner de CI fora da VPS e documentar a restauração da imagem anterior.

## Critérios de aceite

- [ ] Registrar deploy e rollback controlados pelo digest, checar serviços e executar um flow completo pelo Prefect em ambiente de validação. Se a VPS tiver 2 GB, medir pico de RAM com os serviços previstos ligados antes de aceitar o ambiente.

## E01 — Configurar deploy e rollback na VPS

- Status: backlog
- Estimativa: 3.000 tokens
- Arquivos previstos: Workflow de deploy, configuração Compose aplicável, task e índice.
- Resultado e evidências: pendentes.

## Retomada

Definir acesso, volumes e capacidade da VPS.

## Histórico

| Data | Evento | Evidência |
|---|---|---|
| 2026-11-08 | Tarefa registrada | Solicitação do usuário |
