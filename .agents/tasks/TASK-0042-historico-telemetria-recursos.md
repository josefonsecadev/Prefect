# TASK-0042 — Visualizar histórico de CPU e RAM

## Identificação

- Status: backlog
- Categoria: observabilidade
- Tipo: criacao
- Etiquetas: [docker, prefect, telemetria]
- Prioridade: P2
- Origem: solicitação de acompanhamento do consumo de CPU e RAM por serviço.
- Criada em: 2026-11-08
- Atualizada em: 2026-11-08
- Dependências: [TASK-0041](TASK-0041-coleta-telemetria-recursos.md)

## Objetivo e escopo

Disponibilizar uma visualização privada com filtros por serviço e período. Mostrar uso atual, evolução e picos observados de CPU e RAM, com referência ao horário de execução dos flows Prefect. Definir retenção e limite de disco adequados à VPS de 2 GB em avaliação.

## Critérios de aceite

- [ ] Demonstrar a consulta de um período em repouso e outro com flow em execução, distinguir lacunas de coleta de uso zero e validar retenção e custo do armazenamento e da visualização.

## E01 — Definir a abordagem e o orçamento de recursos

- Status: backlog
- Estimativa: 2.000 tokens
- Arquivos previstos: task e índice.
- Resultado e evidências: pendentes. Delimitar os arquivos de implementação após escolher a abordagem.

## Retomada

Definir retenção e visualização após a coleta.

## Histórico

| Data | Evento | Evidência |
|---|---|---|
| 2026-11-08 | Tarefa registrada | Solicitação do usuário |
