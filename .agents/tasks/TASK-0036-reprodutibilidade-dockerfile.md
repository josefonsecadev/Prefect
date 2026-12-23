# TASK-0036 — Tornar build da imagem Prefect reproduzível e enxuto

## Identificação

- Status: backlog
- Categoria: docker
- Tipo: melhoria
- Etiquetas: [docker, python, prefect]
- Prioridade: P2
- Complexidade: SIMPLES
- Origem: análise do `Dockerfile` em 2026-11-07.
- Criada em: 2026-11-07
- Atualizada em: 2026-11-07
- Dependências: nenhuma

## Objetivo e contexto

Melhorar reprodutibilidade e tamanho da imagem usada por Prefect Server e Worker.
O Dockerfile instala Poetry por script remoto sem versão fixada, roda `poetry install`
sem `--no-root` e depois roda novamente com o restante do código, e mantém
`build-essential` na imagem final. Avaliar necessidade de compilação no build e
dependências efetivas em runtime antes de alterar etapas ou usar build multi-stage.

## Escopo e referências

- Incluído: `Dockerfile`, dependências Poetry, `.dockerignore` e build dos serviços Prefect.
- Fora do escopo: criar imagens diferentes para Server e Worker sem necessidade comprovada.
- Referências: `Dockerfile`, `pyproject.toml`, `poetry.lock`, `.dockerignore`, Compose.
- Contrato: server e worker permanecem executáveis com mesma configuração e entrypoints.

## Critérios de aceite

- [ ] Versão e instalação do Poetry são reprodutíveis.
- [ ] Dependências são instaladas sem duplicação desnecessária e cache segue aproveitável.
- [ ] Imagem final não contém ferramentas de build sem necessidade de runtime.
- [ ] Build da imagem e inicialização dos serviços Prefect são validados.

## Etapas

### E01 — Revisar build e dependências

- Status: backlog
- Estimativa: 2.000 tokens
- Premissas da estimativa: inspeção de lock e dependências nativas da imagem.
- Dependências: nenhuma
- Arquivos previstos: Dockerfile, pyproject, lock, dockerignore e esta task.
- Ações e entrega: definir pinagem, camadas de dependências e ferramentas necessárias.
- Validação e evidência esperada: plano que preserve compatibilidade e cache.
- Resultado e evidências obtidas: pendente
- Branch/commit, quando aplicável: pendente

### E02 — Implementar e validar imagem

- Status: backlog
- Estimativa: até 5.000 tokens
- Premissas da estimativa: alterações localizadas no build.
- Dependências: E01
- Arquivos previstos: até cinco arquivos.
- Ações e entrega: implementar ajustes decididos.
- Validação e evidência esperada: build reproduzível e inicialização Prefect validada.
- Resultado e evidências obtidas: pendente
- Branch/commit, quando aplicável: pendente

## Retomada

- Etapa atual/próxima: E01
- O que já foi feito: identificados instalador sem pin, install em duas etapas e build-essential no runtime.
- Próxima ação concreta: conferir dependências nativas e versão adequada do Poetry.
- Bloqueio e condição de desbloqueio: nenhum
- Validações pendentes: build e inicialização no Docker.

## Histórico

| Data | Evento, decisão ou mudança de escopo | Evidência/motivo |
|---|---|---|
| 2026-11-07 | Tarefa criada a partir da análise | Achados concretos no Dockerfile atual |
