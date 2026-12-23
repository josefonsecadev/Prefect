# TASK-0030 — Melhorar qualidade e reduzir complexidade dos flows

## Identificação

- Status: backlog
- Categoria: pipelines
- Tipo: melhoria
- Etiquetas: [prefect, duckdb, iceberg, bronze, prata, ouro]
- Prioridade: P1
- Complexidade: TEM QUE PENSAR
- Origem: análise da estrutura do projeto solicitada pelo usuário em 2026-11-07.
- Criada em: 2026-11-07
- Atualizada em: 2026-11-07
- Dependências: nenhuma

## Objetivo e contexto

Reduzir complexidade incidental nos flows e tornar comportamento, falhas e contratos
de dados fáceis de revisar. A inspeção encontrou três pontos concretos: `Pipeline`
em `utils/pipeline.py` concentra IO de arquivos, leitura DuckDB, publicação Iceberg e
Parquet, inspeção e reparticionamento; alguns módulos decoram métodos de instância
com `@flow` e `@task` enquanto outros flows chamam métodos diretamente; os imports
relativos têm fallback para imports sem pacote, duplicando caminhos de execução. Em
Despesas, o ZIP inteiro é carregado em memória e depois o CSV também é lido integralmente.
Avaliar essas responsabilidades e o impacto em execução, retries e recursos antes
de refatorar. Não criar abstrações genéricas sem necessidade.

## Escopo e referências

- Incluído: avaliar flows existentes, dependências e fronteiras entre orquestração,
  transformação, IO, configuração e validações; propor e aplicar melhorias pequenas.
- Fora do escopo: alterar regra de negócio, schema ou resultados sem requisito aprovado.
- Referências: `pipelines/camara_deputados/*`, `pipelines/manutencao/*`, `utils/pipeline.py`.
- Contratos: execução pelo Prefect e pelo módulo local; manter resultados e recortes.
- Validação: alterações nos flows exigem reprodução do flow completo conforme AGENTS.md.

## Critérios de aceite

- [ ] Diagnóstico define convenção consistente para limites Prefect flow/task e métodos de domínio.
- [ ] Diagnóstico avalia divisão de `Pipeline` por responsabilidade e imports com fallback.
- [ ] Diagnóstico avalia o caminho de memória da extração de Despesas e se precisa mudar.
- [ ] Mudanças propostas preservam contratos e têm escopo por etapa pequeno.
- [ ] Cada alteração aplicada reduz complexidade identificada sem introduzir camada genérica desnecessária.
- [ ] Flows alterados concluem pelo orquestrador no ambiente debug com resultados conferidos.

## Etapas

### E01 — Diagnóstico e plano de refatoração

- Status: backlog
- Estimativa: 3.000 tokens
- Premissas da estimativa: leitura direcionada dos módulos atuais, sem executar pipelines.
- Dependências: nenhuma
- Arquivos previstos: flows existentes, `utils/pipeline.py` e esta task.
- Ações e entrega: mapa de responsabilidades, pontos de acoplamento e sequência de mudanças.
- Validação e evidência esperada: achados ligados a módulos e chamadas concretas.
- Resultado e evidências obtidas: pendente
- Branch/commit, quando aplicável: pendente

### E02 — Refatorar em entregas pequenas

- Status: backlog
- Estimativa: até 5.000 tokens por etapa
- Premissas da estimativa: plano E01 prioriza um flow ou contrato por etapa.
- Dependências: E01
- Arquivos previstos: até cinco por etapa, incluindo task e índice.
- Ações e entrega: aplicar a menor refatoração aprovada, preservando comportamento.
- Validação e evidência esperada: flow completo executado sem falhas e resultados conferidos.
- Resultado e evidências obtidas: pendente
- Branch/commit, quando aplicável: pendente

## Retomada

- Etapa atual/próxima: E01
- O que já foi feito: observada estrutura repetida por flow e núcleo compartilhado extenso.
- Próxima ação concreta: mapear métodos públicos e dependências entre camadas.
- Bloqueio e condição de desbloqueio: nenhum
- Validações pendentes: flows completos após cada mudança de comportamento ou estrutura executável.

## Histórico

| Data | Evento, decisão ou mudança de escopo | Evidência/motivo |
|---|---|---|
| 2026-11-07 | Tarefa registrada | Pedido de minimizar complexidade e garantir qualidade, principalmente nos flows |
