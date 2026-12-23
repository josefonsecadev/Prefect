# TASK-0032 — Simplificar estrutura de diretórios do projeto

## Identificação

- Status: backlog
- Categoria: agentes
- Tipo: investigacao
- Etiquetas: [python, arquitetura, documentacao]
- Prioridade: P2
- Complexidade: TEM QUE PENSAR
- Origem: análise da estrutura de arquivos solicitada pelo usuário em 2026-11-07.
- Criada em: 2026-11-07
- Atualizada em: 2026-11-07
- Dependências: TASK-0030

## Objetivo e contexto

Avaliar se a organização do repositório torna responsabilidades e pontos de entrada
fáceis de localizar. Hoje há flows de domínio em `pipelines/camara_deputados`, rotina
de manutenção em `pipelines/manutencao`, módulos compartilhados em `utils`,
configuração em `infra` e deployments/configuração no diretório raiz (`prefect.yaml`,
`deployment.py`). Cada flow separa camadas em arquivos, importa `Info` para
nomes/schemas e repete fallback de import relativo/absoluto. Avaliar se convenções e
pontos de entrada são claros e se esse fallback é necessário nos modos suportados.
Propor mudanças apenas quando reduzirem ambiguidade para desenvolvimento e operação.

## Escopo e referências

- Incluído: inventário de diretórios, convenções de nomes, entradas executáveis e arquivos de configuração.
- Fora do escopo: reorganização em massa ou mudanças de comportamento dos flows.
- Referências: `pipelines/`, `utils/`, `infra/`, README, `prefect.yaml`.
- Contratos: manter entrypoints registrados no Prefect e comandos de debug documentados.

## Critérios de aceite

- [ ] Mapa do repositório explica função dos diretórios e entradas principais.
- [ ] Ambiguidades ou arquivos fora de lugar são identificados com impacto concreto.
- [ ] Mudança de estrutura, se proposta, inclui plano de compatibilidade para imports e deployments.
- [ ] Documentação e entrypoints permanecem coerentes após mudança aprovada.

## Etapas

### E01 — Mapear e propor organização

- Status: backlog
- Estimativa: 2.500 tokens
- Premissas da estimativa: análise estática com foco em arquivos versionados de aplicação.
- Dependências: TASK-0030/E01
- Arquivos previstos: mapa de diretórios, README e esta task.
- Ações e entrega: apontar agrupamentos claros e mudanças com benefício verificável.
- Validação e evidência esperada: imports, entrypoints e convenções mapeados.
- Resultado e evidências obtidas: pendente
- Branch/commit, quando aplicável: pendente

## Retomada

- Etapa atual/próxima: E01
- O que já foi feito: diretórios principais identificados durante análise inicial.
- Próxima ação concreta: conferir imports, configuração e documentação por responsabilidade.
- Bloqueio e condição de desbloqueio: depende do diagnóstico de flows em TASK-0030.
- Validações pendentes: consistência dos entrypoints após eventual reorganização.

## Histórico

| Data | Evento, decisão ou mudança de escopo | Evidência/motivo |
|---|---|---|
| 2026-11-07 | Tarefa registrada | Solicitação de análise da estrutura e redução de complexidade |
