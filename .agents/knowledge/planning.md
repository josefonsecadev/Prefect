# A Arquitetura
Decisão atual (2026-12-26, TASK-0043): manter Prefect para orquestração, DuckDB
para leitura e transformação e RustFS como armazenamento S3. Prata e Ouro são
publicadas diretamente como arquivos Parquet. Nessie, Iceberg e ClickHouse foram
retirados do contrato operacional. Objetos e volumes preexistentes são preservados,
sem migração implícita ou remoção destrutiva.



## O que é o projeto

O projeto coleta, transforma e disponibiliza dados com valor de negócio para diferentes consumidores, principalmente ferramentas de Business Intelligence, aplicações analíticas e APIs.

O planejamento é responsável por decidir como cada demanda se integra a essa plataforma. Antes de enviar uma etapa para desenvolvimento, deve definir arquitetura, escopo, contratos, riscos, critérios de aceite e validações esperadas.

## Estrutura do projeto

| Componente | Responsabilidade |
|---|---|
| Prefect Server | API, interface web, agendamentos e estado das execuções |
| Prefect Worker | Execução dos flows e tasks |
| DuckDB | Leitura e transformação dos dados |
| RustFS | Armazenamento S3 dos dados brutos e arquivos Parquet |
| Parquet | Formato de publicação e leitura entre camadas |

## Arquitetura de dados

A arquitetura usa Bronze, Prata e Ouro conforme a necessidade do domínio. Bronze
preserva o dado recebido. DuckDB transforma e valida os dados. Prata e Ouro são
publicadas diretamente no RustFS como Parquet. Caminho padrão:
`<camada>/<projeto>/<pipeline>/<tabela>/<coluna>=<recorte>/data.parquet`, sem
recorte quando a tabela é integral. A escrita substitui somente a chave lógica
solicitada e valida schema, contagem e leitura de volta do objeto remoto.

Parquet direto não oferece catálogo, snapshots ou transação multiobjeto. A
substituição de arquivo é limitada ao recorte processado. Não apagar ou migrar
objetos Iceberg preexistentes automaticamente. As regras de negócio de cada flow
permanecem no pipeline correspondente.

## Decisões históricas

TASK-0003 a TASK-0025 registram arquiteturas anteriores com catálogos Iceberg e
engines SQL. Essas decisões estão supersedidas por TASK-0043 e não definem
configuração, dependência ou serviço obrigatório na operação atual.

## Organização do código

| Caminho | Responsabilidade arquitetural |
|---|---|
| `pipelines/<mini_projeto>/<flow>/orquestrador.py` | Compor o flow completo e definir a ordem das camadas |
| `pipelines/<mini_projeto>/<flow>/bronze.py` | Extrair dados da origem e persistir o conteúdo bruto |
| `pipelines/<mini_projeto>/<flow>/prata.py` | Limpar, tipar, validar e publicar dados tratados |
| `pipelines/<mini_projeto>/<flow>/ouro.py` | Criar produtos agregados orientados ao consumo, quando necessário |
| `pipelines/<mini_projeto>/<flow>/info.py` | Centralizar metadados, nomes e schemas específicos do pipeline |
| `utils/` | Concentrar capacidades reutilizadas por dois ou mais pipelines |
| `prefect.yaml` | Declarar deployments, entrypoints, parâmetros e work pools |
| `docker-compose.yml` | Definir os serviços e as dependências do ambiente |

Funções específicas de uma demanda permanecem em seu pipeline. Uma implementação só deve ir para `utils/` quando representar uma capacidade comum a mais de um flow.

## Decisões arquiteturais obrigatórias

Todo planejamento deve definir, quando aplicável:

1. fonte e forma de acesso aos dados;
2. domínio e pipeline responsáveis;
3. camadas afetadas e responsabilidade de cada uma;
4. contratos de entrada e saída;
5. schemas, formatos e regras de qualidade;
6. estratégia de particionamento e recorte de reprocessamento;
7. comportamento idempotente da escrita;
8. parâmetros do flow e limites de concorrência;
9. estratégia de falha, retry e timeout;
10. logs e evidências operacionais necessárias;
11. impacto em infraestrutura, configuração e segurança;
12. critérios de aceite e validações da implementação.

Uma decisão arquitetural não pode ser transferida implicitamente ao desenvolvimento. Se uma dessas definições afetar a solução, ela deve estar explícita antes da execução.

## Regras por camada

### Bronze

- Preserva o conteúdo e o formato recebidos da origem sempre que possível.
- Organiza objetos por projeto, pipeline e recorte lógico, como data ou ano.
- Valida a resposta da origem antes da persistência.
- Não sobrescreve dados fora do recorte solicitado.

### Prata

- Consome a Bronze e aplica schema, tipos, nomes e regras de qualidade explícitos.
- Trata mudanças de contrato e dados inválidos como falhas identificáveis.
- Usa particionamento alinhado aos filtros e reprocessamentos frequentes.
- Publica no RustFS como Parquet, substituindo somente o recorte lógico processado.

### Ouro

- Primeiro produto planejado: `ouro_camara_deputados.despesas_mensais`, granularidade
  deputado (`ideCadastro`), ano e mês; soma decimal de `vlrLiquido`, incluindo
  negativos, sem novo desconto de glosa; contagem de lançamentos. Reprocessar
  somente o ano solicitado. Contrato detalhado e aceite na TASK-0009.

- Existe apenas quando há uma necessidade de consumo definida.
- Mantém métricas e regras de negócio explícitas e testáveis.
- Consome preferencialmente a Prata e não acessa diretamente a fonte ou a Bronze sem justificativa arquitetural.

## Orquestração

- O flow completo da demanda é composto em `orquestrador.py`.
- Parâmetros de execução entram pelo orquestrador e devem ser resolvidos uma única vez.
- Cada camada expõe uma entrada clara e tipada.
- Tasks representam unidades de trabalho que precisam de observabilidade, retry, timeout ou estado operacional próprio.
- Funções puras e auxiliares pequenas não precisam se tornar tasks.
- Falhas de tasks devem alcançar o estado do flow; exceções não podem ser silenciadas para manter uma execução aparentemente bem-sucedida.

## Dados, reprocessamento e disponibilidade

- Reexecutar o mesmo recorte não pode duplicar dados.
- Escritas devem substituir somente a partição lógica processada quando o contrato exigir reprocessamento.
- Schemas, nomes de tabelas, partições e formatos são contratos explícitos.
- Operações externas precisam de timeout.
- Retry é reservado a falhas transitórias e deve ter limite definido.
- Erros de schema, contrato ou regra de negócio falham imediatamente.
- Alterações de concorrência, particionamento ou recursos exigem justificativa baseada em volume, latência, disponibilidade ou custo.
- Healthchecks devem representar prontidão real do serviço.

### Particionamento Parquet

- Partições seguem os recortes de reprocessamento definidos pelo flow.
- Cada execução substitui o arquivo do recorte explícito, preservando os demais.
- Não remover objetos antigos fora do recorte processado.
- Alterações no formato ou no caminho devem considerar os objetos preexistentes e
  registrar claramente qualquer incompatibilidade de leitura.

## Configuração e segurança

- Configurações variáveis pertencem a variáveis de ambiente.
- Valores seguros de exemplo pertencem ao `.env.example`.
- Credenciais e tokens não podem ser versionados, registrados em logs ou incluídos em mensagens de erro.
- Conexões compartilhadas devem permanecer centralizadas nas abstrações comuns definidas pelo projeto.
- Identificadores e valores usados em SQL devem ser validados ou parametrizados.
- Novas dependências precisam de justificativa arquitetural e devem ser refletidas no arquivo de lock e na imagem Docker.

## Tecnologias utilizadas

- Python é a linguagem principal para coleta e transformação.
- `requests` é usado para APIs, DuckDB para leitura e transformação e Selenium para
  fontes web que realmente dependam de navegador.
- RustFS armazena objetos do datalake em interface S3.
- Parquet é o formato das saídas tratadas e das leituras entre camadas.
- Prefect define flows, tasks, deployments, estados e agendamentos.
- Os serviços da plataforma são dockerizados, e o ambiente local reproduz a
  topologia de operação.

## INFORMAÇÕES INDISPENSÁVEIS PARA PLANEJAMENTO

1. Leia `AGENTS.md` e inspecione a implementação atual antes de propor alterações.
2. Identifique o objetivo do usuário, os consumidores afetados e o resultado observável esperado.
3. Confirme volume, frequência, recorte de reprocessamento e requisitos de disponibilidade.
4. Verifique se a solução respeita as responsabilidades e os contratos definidos neste documento.
5. Divida a solução em etapas que alterem no máximo cinco arquivos cada.
6. Entregue ao desenvolvimento todas as entradas obrigatórias definidas neste knowledge.

## PASSOS PARA SEGUIR 

AO RECEBER A DEMANDA, DEFINA A ARQUITETURA E DIVIDA A EXECUÇÃO EM ETAPAS QUE LEVEM NO MÁXIMO UM MINUTO PARA SEREM ARQUITETADAS. CASO A SOLICITAÇÃO NÃO PERMITA ESSA DECOMPOSIÇÃO, INTERROMPA O PROCESSAMENTO E SOLICITE QUE A DEMANDA SEJA QUEBRADA.

A arquitetura pode evoluir quando a mudança simplificar o sistema ou melhorar comprovadamente a qualidade dos dados, o tempo de resposta, a disponibilidade ou o custo operacional. A decisão e seus impactos devem ser registrados neste documento antes da implementação.

