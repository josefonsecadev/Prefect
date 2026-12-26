# TASK-0027 — Definir modelo e relações das tabelas Ouro

## Identificação

- Status: cancelada
- Categoria: dados
- Tipo: investigacao
- Etiquetas: [iceberg, duckdb, ouro, camara-deputados]
- Prioridade: P1
- Complexidade: TEM QUE PENSAR
- Origem: conversa com usuário sobre como clientes compreendem relações e fazem LEFT JOIN entre tabelas.
- Criada em: 2026-11-07
- Atualizada em: 2026-11-07
- Dependências: nenhuma

## Encerramento

Cancelada em 2026-12-26 após a remoção do objetivo de consumo SQL por catálogo,
conforme TASK-0042. Reavaliar se surgir novo consumidor.

## Objetivo e contexto

Definir como as tabelas Ouro dos flows existentes devem representar dados analíticos
e se relacionar, para que clientes possam combinar os conjuntos com joins previsíveis.
Ouro atual identificado no flow de Despesas é `despesas_mensais`, agregada por ano,
mês e deputado. O escopo é investigar também os demais flows existentes antes de
propor modelo. Não presumir relacionamento físico com constraints.

## Escopo e referências

- Incluído: inventário de tabelas Ouro, granularidade, colunas, chaves candidatas,
  cardinalidades, relações e consultas de negócio exemplares.
- Fora do escopo: implementar alterações de schema antes de aprovar o modelo.
- Arquivos/componentes: `pipelines/camara_deputados/*/ouro.py`, `info.py` e schemas associados.
- Contratos: preservar dados publicados e os recortes atuais até decisão explícita.
- Premissas: consumidores SQL podem executar JOIN quando as tabelas estiverem legíveis.

## Critérios de aceite

- [ ] Documento de modelo lista tabelas Ouro existentes, granularidade e colunas-chave.
- [ ] Relações candidatas incluem cardinalidade e condições necessárias para evitar duplicação.
- [ ] Exemplos de JOIN são coerentes com os schemas e dados disponíveis.
- [ ] Mudanças necessárias de schema são registradas como decisão, sem migração implícita.

## Etapas

### E01 — Inventariar e propor modelo

- Status: backlog
- Estimativa: 3.000 tokens
- Premissas da estimativa: leitura dos flows e schemas existentes, sem executar pipelines.
- Dependências: nenhuma
- Arquivos previstos: schemas dos flows existentes e registro desta task.
- Ações e entrega: mapear granularidade, chaves e joins úteis para consumo analítico.
- Validação e evidência esperada: revisão das relações contra transformações e agregações implementadas.
- Resultado e evidências obtidas: pendente
- Branch/commit, quando aplicável: pendente

## Retomada

- Etapa atual/próxima: E01
- O que já foi feito: registrada necessidade de documentar como tabelas Ouro se relacionam.
- Próxima ação concreta: inventariar Ouro dos flows existentes e confirmar chaves/granularidades.
- Bloqueio e condição de desbloqueio: nenhum
- Validações pendentes: revisão com usuário dono dos requisitos analíticos.

## Histórico

| Data | Evento, decisão ou mudança de escopo | Evidência/motivo |
|---|---|---|
| 2026-11-07 | Tarefa registrada | Requisito de permitir clientes entenderem relações e executar LEFT JOIN |
