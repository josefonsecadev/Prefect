# TASK-0041 — Coletar CPU e RAM por serviço

## Identificação

- Status: pronta
- Categoria: observabilidade
- Tipo: criacao
- Etiquetas: [docker, prefect, telemetria]
- Prioridade: P2
- Origem: solicitação de acompanhamento do consumo de CPU e RAM por serviço.
- Criada em: 2026-11-08
- Atualizada em: 2026-11-08
- Dependências: nenhuma

## Objetivo e escopo

Selecionar uma coleta contínua leve para os serviços Docker e o host. Registrar séries por serviço e instância, CPU com unidade e denominador explícitos, RAM em MiB e limite quando configurado, memória disponível no host e eventos de OOM quando expostos. Reaproveitar as definições da [TASK-0015](TASK-0015-base-testes-carga.md) para comparar com ensaios de carga.

## Critérios de aceite

- [ ] Confirmar amostras em repouso e durante um flow real, identificação após recriação de container e lacunas explícitas quando um serviço estiver indisponível. Medir CPU, RAM e disco do coletor antes de aprovar seu uso na VPS.

## E01 — Definir a abordagem e o orçamento de recursos

- Status: pronta
- Estimativa: 2.000 tokens
- Arquivos previstos: task e índice.
- Resultado e evidências: pendentes. Delimitar os arquivos de implementação após escolher a abordagem.

## Retomada

Definir fonte, intervalo e orçamento da coleta.

## Histórico

| Data | Evento | Evidência |
|---|---|---|
| 2026-11-08 | Tarefa registrada | Solicitação do usuário |
