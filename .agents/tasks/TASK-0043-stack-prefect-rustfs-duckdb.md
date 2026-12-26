# TASK-0043 — Simplificar stack para Prefect, RustFS e DuckDB

## Identificação

- Status: bloqueada
- Categoria: arquitetura
- Tipo: melhoria
- Etiquetas: [prefect, rustfs, duckdb, parquet]
- Prioridade: P1
- Complexidade: TEM QUE PENSAR
- Origem: pedido explícito do usuário em 2026-12-26.
- Criada em: 2026-12-26
- Atualizada em: 2026-12-26
- Dependências: nenhuma

## Objetivo e contexto

Simplificar a plataforma para manter Prefect na orquestração, RustFS no armazenamento
dos arquivos Parquet e DuckDB nas transformações. Remover Nessie, Iceberg e ClickHouse
do contrato, da infraestrutura e dos flows. Preservar os dados existentes no RustFS e
volumes locais, sem remoção destrutiva ou migração implícita.

## Escopo e referências

- Incluído: tornar Parquet o único formato, adaptar leitura e escrita dos flows,
  remover serviços/configuração/dependências exclusivos dos componentes retirados,
  atualizar documentação e arquitetura.
- Fora do escopo: apagar volumes Docker ou objetos existentes, executar pipelines
  para reprocessar dados, alterar regras de negócio e publicar mudanças externamente.
- Arquivos/componentes: `docker-compose.yml`, `utils/`, `pipelines/`, `infra/`,
  dependências Python, `.env.example`, `README.md`, `.agents/knowledge/planning.md`.
- Contratos a preservar: Prefect Server/Worker, credenciais S3 locais, dados no RustFS,
  schemas e regras já existentes nos flows. Novo caminho de persistência segue Parquet
  direto no RustFS com leitura de volta e substituição restrita ao recorte processado.
- Premissa: tabelas Iceberg existentes permanecem intactas, porém deixam de ser lidas
  ou escritas pela aplicação após a mudança.

## Critérios de aceite

- [x] Compose padrão contém RustFS e Prefect, sem Nessie, inicializador Nessie ou ClickHouse.
- [x] Código não requer catálogo Iceberg e usa apenas Parquet no RustFS para os flows.
- [x] Dependências, configurações e documentação não exigem Nessie, Iceberg ou ClickHouse.
- [x] `docker compose config -q` passa e os serviços listados são os esperados.
- [ ] Flows completos são validados pelo Prefect quando o ambiente e as fontes permitirem.
- [x] Dados e volumes preexistentes não são removidos.

## Etapas

### E01 — Migrar contrato de storage para Parquet exclusivo

- Status: concluida
- Estimativa: 4.500 tokens
- Premissas da estimativa: código compartilhado controla as rotas de storage dos flows.
- Dependências: nenhuma
- Arquivos previstos: task, índice, `utils/config.py`, `utils/conexoes.py`, `utils/pipeline.py`.
- Ações e entrega: remover escolha Iceberg/Parquet e tornar Parquet a rota única, preservando
  leitura/escrita S3, validações e comportamento de recorte.
- Validação e evidência esperada: referências de catálogo removidas do runtime e revisão
  direcionada do contrato usado pelos pipelines.
- Resultado e evidências obtidas: configuração e conexão comuns removem variáveis e
  extensão Iceberg. A classe Pipeline publica e lê Parquet exclusivamente. `py_compile`
  passou para os três módulos compartilhados.
- Branch/commit, quando aplicável: checkout atual `codex/tasks-contexto`; sem commit.

### E02 — Remover serviços e dependências exclusivos

- Status: concluida
- Estimativa: até 5.000 tokens
- Premissas da estimativa: alterações limitadas a Compose, arquivos infra, deps e exemplos.
- Dependências: E01
- Arquivos previstos: até cinco arquivos por subetapa.
- Ações e entrega: adaptar chamadas de flow ao storage Parquet e remover manutenção Iceberg;
  em seguida retirar serviços Nessie/ClickHouse, arquivos exclusivos e dependências/configuração.
- Validação e evidência esperada: config Compose válida e inspeção dos serviços padrão.
- Resultado e evidências obtidas: flows usam `_save_table`/`_read_table`; manutenção Iceberg,
  deployment e arquivos infra de Nessie/ClickHouse removidos. Compose contém só Prefect e
  RustFS. `docker compose config -q` passou e `config --services` listou os três serviços.
  Nenhuma dependência Iceberg, Nessie ou ClickHouse existe em `pyproject.toml`/lock.
- Branch/commit, quando aplicável: checkout atual `codex/tasks-contexto`; sem commit.

### E03 — Atualizar flows, arquitetura e documentação

- Status: concluida
- Estimativa: até 5.000 tokens por subetapa
- Premissas da estimativa: dividir mudanças em grupos de até cinco arquivos.
- Dependências: E01 e E02
- Arquivos previstos: pipelines afetados, `.agents/knowledge/planning.md`, README e tasks relacionadas.
- Ações e entrega: remover rotas Iceberg administrativas e alinhar documentos ao contrato final.
- Validação e evidência esperada: busca direcionada sem referências operacionais obsoletas.
- Resultado e evidências obtidas: README, `.env.example`, perfis debug, `AGENTS.md`,
  planning e plano histórico alinhados. Tasks SQL/catalogadas foram encerradas como
  canceladas e TASK-0019 mantém suas pendências de fonte/regra com nota de contrato supersedido.
- Branch/commit, quando aplicável: pendente

### E04 — Validar resultado e flows

- Status: bloqueada
- Estimativa: até 5.000 tokens
- Premissas da estimativa: validação local estática e, com engine disponível, flows via Prefect.
- Dependências: E01, E02 e E03
- Arquivos previstos: task e índice.
- Ações e entrega: revisar referências, compilar módulos afetados e executar Compose config;
  reproduzir flows completos quando Docker, Prefect, RustFS e fontes estiverem disponíveis.
- Validação e evidência esperada: checks estáticos aprovados; runs terminais dos flows ou
  bloqueio externo claramente documentado sem fabricar aceite.
- Resultado e evidências obtidas: `compileall -q utils pipelines`, `docker compose config -q`
  e `git diff --check` passaram. O Compose lista `prefect-server`, `prefect-worker` e
  `rustfs`; busca não encontrou referências antigas nos arquivos ativos de runtime. A
  engine Docker não respondeu no endpoint `dockerDesktopLinuxEngine`, impedindo consulta
  aos containers e execução dos flows via Prefect. Graphify e o grafo local também não
  estão disponíveis, conforme checagem única prevista nas instruções.
- Branch/commit, quando aplicável: pendente

## Retomada

- Etapa atual/próxima: E04 bloqueada
- O que já foi feito: runtime, flows, Compose, configurações, perfis debug, arquitetura e
  documentação foram migrados para Parquet direto. Configuração Compose está válida.
- Próxima ação concreta: revisar compile/diff e tentar validação completa se a engine estiver disponível.
- Bloqueio e condição de desbloqueio: Docker engine local e graphify ausentes; retomar a
  reprodução de flows após o endpoint `dockerDesktopLinuxEngine` responder e serviços
  necessários estarem ativos. Atualizar o grafo após a CLI estar disponível.
- Validações pendentes: flows completos e readback nos serviços reais.

## Histórico

| Data | Evento, decisão ou mudança de escopo | Evidência/motivo |
|---|---|---|
| 2026-12-26 | Tarefa registrada | Usuário solicitou manter Prefect, RustFS e DuckDB e remover Nessie, Iceberg e ClickHouse |
| 2026-12-26 | Implementação e validação estática | Runtime, Compose, docs e flows migrados; validações estáticas passaram, flows bloqueados pela engine Docker indisponível |
