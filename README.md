# Pipelines da Câmara dos Deputados

Projeto local de coleta e transformação de dados com Prefect, DuckDB e RustFS.
Os flows publicam arquivos Parquet diretamente no armazenamento S3 do RustFS.

```text
Fontes → Bronze (RustFS) → Prata (RustFS/Parquet) → Ouro (RustFS/Parquet)
                 Prefect orquestra · DuckDB transforma
```

## Configuração e serviços

O arquivo `.env` local é preservado e ignorado pelo Git. Para uma nova instalação,
copie `.env.example` para `.env` e configure as credenciais S3/RustFS. Não versione
segredos ou tokens.

Pré-requisitos: Docker com engine Linux, Compose V2, Python 3.14.6 e Poetry para
execução/debug no host.

```powershell
$env:POETRY_VIRTUALENVS_IN_PROJECT='true'
poetry install --no-root
docker compose up --build -d
docker compose ps
```

O Compose inicia RustFS, Prefect Server e Worker. Os serviços permanecem ativos e
o Worker registra os deployments. Endpoints locais: Prefect em
`http://localhost:4200`, RustFS S3 em `localhost:9000` e console em `localhost:9001`.
Não use `docker compose down -v` para reiniciar, pois esse comando remove volumes.

## Flows

Os perfis do VS Code em `.vscode/launch.json` usam o `.env` e o ambiente `.venv`.
Execute um flow por vez. Legislaturas deve preceder Deputados. Despesas percorre
Bronze → Prata → Ouro.

```powershell
./.venv/Scripts/python.exe -m pipelines.camara_deputados.legislaturas.orquestrador
./.venv/Scripts/python.exe -m pipelines.camara_deputados.deputados.orquestrador
./.venv/Scripts/python.exe -m pipelines.camara_deputados.despesas.orquestrador
```

## Criar um flow

1. Crie `pipelines/<dominio>/<flow>/` e adicione `info.py` com nomes, caminhos e
   schemas usando tipos DuckDB. Crie os módulos das camadas necessárias.
2. Implemente o processamento usando `Pipeline`. O módulo `orquestrador.py` define
   o flow Prefect e chama as camadas na ordem.
3. Use `_save_table` para publicar Parquet no RustFS. Escritas substituem um recorte
   explicitamente informado ou a tabela integral. O método valida schema e contagem
   e relê o objeto remoto após a publicação.
4. Registre o entrypoint em `prefect.yaml` e declare os parâmetros do orquestrador.
5. Execute pelo ambiente local para depurar e reconstrua o Worker para registrar
   deployments atualizados.

```powershell
./.venv/Scripts/python.exe -m pipelines.meu_dominio.minha_tabela.orquestrador
docker compose up --build -d prefect-worker
```

Parquet direto não oferece transações multiobjeto, catálogo ou snapshots. Reprocessar
uma partição substitui o arquivo daquele recorte. Preserve recortes não solicitados.
Histórico e limitações conhecidas dos flows estão nas respectivas tasks em
[`.agents/tasks`](.agents/tasks/README.md).
