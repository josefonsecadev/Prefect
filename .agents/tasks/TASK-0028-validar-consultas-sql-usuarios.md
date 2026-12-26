# TASK-0028 — Validar consultas SQL com usuários consumidores

## Identificação

- Status: cancelada
- Categoria: dados
- Tipo: investigacao
- Etiquetas: [clickhouse, iceberg, sql, ouro]
- Prioridade: P1
- Complexidade: TEM QUE PENSAR
- Origem: conversa com usuário sobre validar consultas SQL e joins com clientes.
- Criada em: 2026-11-07
- Atualizada em: 2026-11-07
- Dependências: TASK-0027

## Encerramento

Cancelada em 2026-12-26 após a remoção do serviço SQL da arquitetura, conforme TASK-0042.

## Objetivo e contexto

Validar com usuários consumidores se consultas SQL representativas respondem às
necessidades de análise e se os relacionamentos entre tabelas são compreensíveis.
Inclui joins sobre Ouro conforme o modelo aprovado. A capacidade de ler Iceberg pelo
ClickHouse é responsabilidade e dependência técnica do ClickHouse, sem investigar
leitura direta como requisito do projeto.

## Escopo e referências

- Incluído: selecionar consultas e métricas com usuários, validar resultado e registrar ajustes.
- Fora do escopo: resolver internals ou incompatibilidades do leitor ClickHouse.
- Referências: TASK-0027, `infra/clickhouse/initdb/01-nessie.sql`, README.
- Premissas: ClickHouse deve oferecer acesso SQL às tabelas para o teste ser executável.

## Critérios de aceite

- [ ] Consultas representativas foram revisadas por usuários consumidores.
- [ ] Ao menos uma consulta com LEFT JOIN foi executada e resultado conferido com regra de negócio.
- [ ] Feedback, dúvidas de nomenclatura e ajustes de modelo foram registrados.
- [ ] Pendência externa do ClickHouse, se impedir execução, está identificada com condição de retomada.

## Etapas

### E01 — Preparar e conduzir validação

- Status: backlog
- Estimativa: 3.000 tokens
- Premissas da estimativa: grupo e casos de uso serão identificados na execução.
- Dependências: TASK-0027 e acesso SQL funcional oferecido pelo ClickHouse.
- Arquivos previstos: consultas candidatas, README e esta task.
- Ações e entrega: executar consultas com usuários, comparar resultados e registrar feedback.
- Validação e evidência esperada: resultados SQL e aceite ou lista de ajustes acordados.
- Resultado e evidências obtidas: pendente
- Branch/commit, quando aplicável: pendente

## Retomada

- Etapa atual/próxima: E01
- O que já foi feito: requisito registrado.
- Próxima ação concreta: derivar casos de uso após modelo Ouro definido.
- Bloqueio e condição de desbloqueio: acesso SQL do ClickHouse precisa estar disponível para consulta por nome.
- Validações pendentes: consultas e revisão com usuários.

## Histórico

| Data | Evento, decisão ou mudança de escopo | Evidência/motivo |
|---|---|---|
| 2026-11-07 | Tarefa registrada | Pedido de validar consulta SQL com usuários |
