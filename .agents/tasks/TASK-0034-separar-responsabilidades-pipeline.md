# TASK-0034 — Reduzir responsabilidades da classe Pipeline

## Identificação

- Status: backlog
- Categoria: dados
- Tipo: melhoria
- Etiquetas: [duckdb, iceberg, parquet, s3]
- Prioridade: P1
- Complexidade: SÓ IA FAZ
- Origem: análise estrutural de `utils/pipeline.py` em 2026-11-07.
- Criada em: 2026-11-07
- Atualizada em: 2026-11-07
- Dependências: TASK-0030/E01

## Objetivo e contexto

Diminuir acoplamento e facilitar revisão da classe `Pipeline`. O arquivo concentra
persistência de arquivos S3, leitura de formatos em DuckDB, serialização de SQL,
publicação Iceberg e Parquet, snapshots/time travel e reparticionamento. Mapear
chamadores e decidir a menor divisão que deixe cada responsabilidade compreensível,
sem criar abstrações sem necessidade.

## Escopo e referências

- Incluído: responsabilidades de `utils/pipeline.py` e dependências com `Conexoes`.
- Fora do escopo: mudança de semântica de publicação, formato ou localização dos dados.
- Contrato: preservar API usada pelos flows até migração coordenada.
- Referências: `utils/pipeline.py`, `utils/conexoes.py`, flows existentes.

## Critérios de aceite

- [ ] Mapa de métodos e chamadores identifica contratos públicos e internos.
- [ ] Responsabilidades resultantes têm limites claros e menor acoplamento verificável.
- [ ] Flows que usam os métodos alterados concluem com resultados equivalentes.

## Etapas

### E01 — Mapear e propor divisão

- Status: backlog
- Estimativa: 3.000 tokens
- Premissas da estimativa: análise estática e busca de chamadas.
- Dependências: TASK-0030/E01
- Arquivos previstos: `utils/pipeline.py`, `utils/conexoes.py`, flows e esta task.
- Ações e entrega: inventário de métodos/chamadores e proposta de recorte mínimo.
- Validação e evidência esperada: cada método relacionado a um consumidor real.
- Resultado e evidências obtidas: pendente
- Branch/commit, quando aplicável: pendente

### E02 — Aplicar recorte aprovado

- Status: backlog
- Estimativa: até 5.000 tokens por etapa
- Premissas da estimativa: dividir migração para respeitar limite de arquivos e validação.
- Dependências: E01
- Arquivos previstos: até cinco por etapa.
- Ações e entrega: refatorar um contrato por vez sem alterar comportamento.
- Validação e evidência esperada: flows completos afetados reproduzidos conforme AGENTS.md.
- Resultado e evidências obtidas: pendente
- Branch/commit, quando aplicável: pendente

## Retomada

- Etapa atual/próxima: E01
- O que já foi feito: confirmado que o módulo contém IO S3, DuckDB e operações Iceberg/Parquet.
- Próxima ação concreta: inventariar métodos e usos via busca no repositório.
- Bloqueio e condição de desbloqueio: nenhum
- Validações pendentes: flows completos após refatoração.

## Histórico

| Data | Evento, decisão ou mudança de escopo | Evidência/motivo |
|---|---|---|
| 2026-11-07 | Tarefa criada a partir da análise | Responsabilidades diversas concentradas em `utils/pipeline.py` |
