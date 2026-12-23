# TASK-0035 — Reduzir pico de memória na ingestão de Despesas

## Identificação

- Status: backlog
- Categoria: pipelines
- Tipo: melhoria
- Etiquetas: [camara-deputados, bronze, prata, duckdb]
- Prioridade: P2
- Complexidade: TEM QUE PENSAR
- Origem: análise do caminho de ingestão de Despesas em 2026-11-07.
- Criada em: 2026-11-07
- Atualizada em: 2026-11-07
- Dependências: nenhuma

## Objetivo e contexto

Avaliar e reduzir o pico de memória durante a ingestão anual de Despesas. `bronze.py`
usa `requests.get` e mantém `response.content` integral em memória, valida o ZIP,
depois o envia ao armazenamento. Em Prata, o ZIP inteiro é lido em `BytesIO` e o CSV
descompactado também é lido integralmente antes de carregar no DuckDB. O uso acumulado
pode exceder o limite de memória configurado para o Worker. Medir com recorte real e
adotar fluxo temporário/streaming compatível com retries e escrita segura.

## Escopo e referências

- Incluído: etapas Bronze e Prata de Despesas e temporários locais.
- Fora do escopo: mudar o schema ou o recorte anual processado.
- Referências: `pipelines/camara_deputados/despesas/bronze.py`, `prata.py`, Compose worker.
- Contratos: ZIP validado antes de publicação e Prata só consome Bronze íntegra.

## Critérios de aceite

- [ ] Pico de memória medido antes e após em execução real com recorte equivalente.
- [ ] Falha ou interrupção não publica ZIP/arquivo parcial como Bronze válida.
- [ ] Flow completo de Despesas conclui no perfil debug e reconcilia Bronze/Prata/Ouro.

## Etapas

### E01 — Medir e desenhar ingestão incremental

- Status: backlog
- Estimativa: 2.500 tokens
- Premissas da estimativa: ambiente habilitado para reproduzir flow e observar memória.
- Dependências: nenhuma
- Arquivos previstos: código de Despesas, configuração de memória e esta task.
- Ações e entrega: medir custo atual e decidir streaming para download/descompactação/leitura.
- Validação e evidência esperada: pico de memória e plano compatível com integridade do arquivo.
- Resultado e evidências obtidas: pendente
- Branch/commit, quando aplicável: pendente

### E02 — Implementar e reproduzir flow

- Status: backlog
- Estimativa: até 5.000 tokens
- Premissas da estimativa: mudança contida a Bronze/Prata e temporários.
- Dependências: E01
- Arquivos previstos: até cinco por etapa.
- Ações e entrega: aplicar estratégia aprovada com limpeza de temporários em sucesso/falha.
- Validação e evidência esperada: flow completo sem falhas, registros conferidos e redução de pico medida.
- Resultado e evidências obtidas: pendente
- Branch/commit, quando aplicável: pendente

## Retomada

- Etapa atual/próxima: E01
- O que já foi feito: caminho integral de ZIP e CSV confirmado por leitura de código.
- Próxima ação concreta: medir o flow real e registrar tamanho de entrada e pico de memória.
- Bloqueio e condição de desbloqueio: ambiente de execução precisa estar disponível.
- Validações pendentes: execução completa do flow.

## Histórico

| Data | Evento, decisão ou mudança de escopo | Evidência/motivo |
|---|---|---|
| 2026-11-07 | Tarefa criada a partir da análise | ZIP e CSV são materializados integralmente em memória |
