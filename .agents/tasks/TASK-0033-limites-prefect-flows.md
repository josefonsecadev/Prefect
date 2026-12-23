# TASK-0033 — Padronizar limites entre flows, tasks e lógica de domínio

## Identificação

- Status: backlog
- Categoria: pipelines
- Tipo: melhoria
- Etiquetas: [prefect, flows]
- Prioridade: P1
- Complexidade: TEM QUE PENSAR
- Origem: análise estrutural dos flows em 2026-11-07.
- Criada em: 2026-11-07
- Atualizada em: 2026-11-07
- Dependências: TASK-0030/E01

## Objetivo e contexto

Padronizar o uso do Prefect para que unidades de execução, retries e observabilidade
sejam explícitos. A inspeção encontrou `@flow` em `PipeBronze.execute` e `PipePrata.execute`
chamados dentro de outros flows, `@task` em helpers de instância e métodos sem
decoradores executados no mesmo caminho. Exemplos estão em Despesas e Deputados.
Decidir quais são flows independentes e quais são tasks, preservando deployments
registrados e execução local suportada.

## Escopo e referências

- Incluído: convenção e migração controlada dos flows de Legislaturas, Deputados e Despesas.
- Fora do escopo: alterar regra de negócio ou agenda dos deployments.
- Referências: `pipelines/camara_deputados/*/orquestrador.py`, `bronze.py`, `prata.py`, `ouro.py`, `prefect.yaml`.
- Contrato: cada execução pelo Prefect deve ter estado, logs e retorno coerentes.

## Critérios de aceite

- [ ] Convenção define limites de flow, tasks, retries e métodos de domínio.
- [ ] Chamadas aninhadas geram a árvore de runs esperada sem duplicar deployments.
- [ ] Flow alterado executa pelo orquestrador e mantém os resultados observáveis.

## Etapas

### E01 — Definir convenção e migrar um flow

- Status: backlog
- Estimativa: até 5.000 tokens
- Premissas da estimativa: escolher flow representativo após E01 da TASK-0030.
- Dependências: TASK-0030/E01
- Arquivos previstos: até cinco, incluindo task e índice.
- Ações e entrega: decidir fronteiras Prefect e migrar um flow preservando o contrato.
- Validação e evidência esperada: reprodução completa pelo orquestrador e inspeção dos runs.
- Resultado e evidências obtidas: pendente
- Branch/commit, quando aplicável: pendente

## Retomada

- Etapa atual/próxima: E01
- O que já foi feito: identificada mistura de métodos decorados e chamadas diretas.
- Próxima ação concreta: mapear deployments e árvores de execução esperadas.
- Bloqueio e condição de desbloqueio: nenhum
- Validações pendentes: flow completo no perfil debug.

## Histórico

| Data | Evento, decisão ou mudança de escopo | Evidência/motivo |
|---|---|---|
| 2026-11-07 | Tarefa criada a partir da análise | Decorações Prefect variam entre os flows e camadas |
