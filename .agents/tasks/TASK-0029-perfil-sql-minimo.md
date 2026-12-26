# TASK-0029 — Definir perfil mínimo para consultas SQL

## Identificação

- Status: cancelada
- Categoria: seguranca
- Tipo: investigacao
- Etiquetas: [clickhouse, sql, seguranca]
- Prioridade: P1
- Complexidade: TEM QUE PENSAR
- Origem: conversa com usuário sobre o menor perfil que permite consultas SQL de consumo.
- Criada em: 2026-11-07
- Atualizada em: 2026-11-07
- Dependências: TASK-0028

## Encerramento

Cancelada em 2026-12-26 após a remoção do serviço SQL da arquitetura, conforme TASK-0042.

## Objetivo e contexto

Determinar e validar o conjunto mínimo de permissões para um consumidor descobrir
schemas e executar consultas de leitura, incluindo joins entre tabelas Ouro. O perfil
SQL ClickHouse é independente das credenciais S3 usadas internamente pelo serviço.
O perfil existente `analista` usa `readonly=1`, mas ainda precisa ser validado para
o padrão real de consultas aprovado.

## Escopo e referências

- Incluído: permissões SQL, visibilidade de bancos/tabelas/colunas e execução de SELECT/ JOIN.
- Fora do escopo: compartilhar credenciais administrativas ou ampliar acesso de escrita.
- Referências: `infra/clickhouse/users.d/zz-analyst.xml`, TASK-0025 e TASK-0028.
- Premissas: acesso de leitura às tabelas será disponibilizado pelo ClickHouse.

## Critérios de aceite

- [ ] Perfil mínimo documenta permissões para descobrir schemas e ler tabelas necessárias.
- [ ] Consultas SQL representativas, incluindo LEFT JOIN, passam com o perfil mínimo.
- [ ] Escrita, DDL e funções administrativas permanecem indisponíveis ao consumidor.
- [ ] README orienta provisionamento e limites do perfil, sem expor segredos.

## Etapas

### E01 — Levantar e validar permissões mínimas

- Status: backlog
- Estimativa: 3.000 tokens
- Premissas da estimativa: acesso ao ClickHouse e às consultas aceitas em TASK-0028.
- Dependências: TASK-0028
- Arquivos previstos: configuração de usuários ClickHouse, README e esta task.
- Ações e entrega: testar privilégios necessários e ajustar/documentar perfil consumidor.
- Validação e evidência esperada: consultas aceitas executadas com identidade restrita e tentativas de escrita negadas.
- Resultado e evidências obtidas: pendente
- Branch/commit, quando aplicável: pendente

## Retomada

- Etapa atual/próxima: E01
- O que já foi feito: requisito registrado; `analista` existente tem `readonly=1`.
- Próxima ação concreta: validar as permissões contra consultas representativas aprovadas.
- Bloqueio e condição de desbloqueio: depende de TASK-0028 e disponibilidade do acesso SQL ClickHouse.
- Validações pendentes: leitura de tabelas e joins com perfil restrito.

## Histórico

| Data | Evento, decisão ou mudança de escopo | Evidência/motivo |
|---|---|---|
| 2026-11-07 | Tarefa registrada | Pedido de entender o tipo de perfil mínimo para consultas |
