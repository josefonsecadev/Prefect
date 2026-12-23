# TASK-0031 — Avaliar organização do Dockerfile e Compose

## Identificação

- Status: backlog
- Categoria: docker
- Tipo: investigacao
- Etiquetas: [docker, prefect, clickhouse, nessie, rustfs]
- Prioridade: P2
- Complexidade: TEM QUE PENSAR
- Origem: análise solicitada pelo usuário sobre Dockerfile e Compose em 2026-11-07.
- Criada em: 2026-11-07
- Atualizada em: 2026-11-07
- Dependências: nenhuma

## Objetivo e contexto

Decidir se vale separar definições Compose ou imagens por responsabilidade e quais
ajustes no build reduzem complexidade sem piorar operação. Hoje `docker-compose.yml`
descreve RustFS, Nessie, ClickHouse e os serviços Prefect, com âncora comum para
server/worker. Um único `Dockerfile` constrói a imagem usada por ambos. A separação
por arquivo ainda não tem justificativa demonstrada: profiles já controlam o grupo
Prefect, e os serviços compartilham volumes/rede. O Compose único é a opção inicial
mais simples até que cenários de operação distintos provem o contrário. No build,
foram observados Poetry instalado via script remoto sem versão fixada, instalação de
dependências em duas etapas e `build-essential` presente na imagem final. Avaliar
cache, reprodutibilidade e dependências realmente necessárias em runtime.

## Escopo e referências

- Incluído: avaliar Compose atual, Dockerfile, contextos de build e operações documentadas.
- Fora do escopo: separar arquivos ou imagens sem benefício demonstrado.
- Referências: `docker-compose.yml`, `Dockerfile`, `.dockerignore` se existente, README.
- Contratos: preservar serviços, volumes nomeados, endpoints e operação contínua.
- Premissas: comparação deve considerar `-f`/profiles e dependências de cada conjunto.

## Critérios de aceite

- [ ] Decisão registrada entre arquivo único, Compose base com overrides ou outra composição.
- [ ] Justificativa considera casos reais de subir, parar, atualizar e depurar serviços.
- [ ] A decisão sobre separar Compose é sustentada por cenários operacionais distintos observados.
- [ ] Build considera cache, tamanho, reprodutibilidade da instalação e dependências de runtime.
- [ ] Se houver mudança, comandos operacionais e README são atualizados e Compose é validado.

## Etapas

### E01 — Avaliar e decidir

- Status: backlog
- Estimativa: 2.500 tokens
- Premissas da estimativa: análise estática e revisão dos comandos usados pelo projeto.
- Dependências: nenhuma
- Arquivos previstos: `Dockerfile`, `docker-compose.yml`, README e esta task.
- Ações e entrega: comparar alternativas e documentar decisão com critérios observáveis.
- Validação e evidência esperada: cenários de operação cobertos pela composição proposta.
- Resultado e evidências obtidas: pendente
- Branch/commit, quando aplicável: pendente

### E02 — Aplicar decisão, se justificada

- Status: backlog
- Estimativa: até 5.000 tokens
- Premissas da estimativa: mudanças limitadas à estrutura de build/Compose e docs afetadas.
- Dependências: E01
- Arquivos previstos: até cinco arquivos.
- Ações e entrega: implementar decisão e atualizar instruções de operação.
- Validação e evidência esperada: `docker compose config` e serviços conforme capacidade ambiental disponível.
- Resultado e evidências obtidas: pendente
- Branch/commit, quando aplicável: pendente

## Retomada

- Etapa atual/próxima: E01
- O que já foi feito: Compose usa âncora comum e perfil `processing`; imagem compartilhada por Prefect Server e Worker.
- Próxima ação concreta: comparar operações reais e custo de separar configurações ou imagens.
- Bloqueio e condição de desbloqueio: nenhum
- Validações pendentes: validação Compose se alterações forem adotadas.

## Histórico

| Data | Evento, decisão ou mudança de escopo | Evidência/motivo |
|---|---|---|
| 2026-11-07 | Tarefa registrada | Solicitação de avaliar estrutura do Dockerfile e Compose |
