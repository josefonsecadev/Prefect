from __future__ import annotations

from prefect import flow, task
from prefect.cache_policies import NO_CACHE

from utils.pipeline import Pipeline

try:
    from .info import Info
except ImportError:  # pragma: no cover
    from info import Info


class PipePrata(Pipeline):
    """Publica na Prata o mesmo contrato recebido na Bronze."""

    def __init__(self):
        super().__init__(Info.PROJECT_NAME, Info.PIPELINE_NAME, "prata")

    @flow(
        name="camara_legislaturas_prata",
        description="Publica o Parquet Bronze em Parquet na camada Prata sem regra de negócio.",
        log_prints=True,
    )
    def execute(self) -> dict:
        self.log.info("[PRATA] INICIANDO PUBLICAÇÃO DAS LEGISLATURAS")
        resultado = self._publicar_legislaturas()
        self.log.info("[PRATA] PARQUET PUBLICADO: %s", resultado)
        return resultado

    @task(name="publicar_legislaturas", cache_policy=NO_CACHE)
    def _publicar_legislaturas(self) -> dict:
        self._read_dataframe(
            nome_tabela=Info.PIPELINE_NAME,
            subpath=Info.BRONZE_SUBPATH,
            schema=Info.SCHEMA,
            camada="bronze",
        )
        return self._save_table(
            tabela_origem=Info.PIPELINE_NAME,
            tabela_destino=Info.PIPELINE_NAME,
            schema=Info.SCHEMA,
            replace_all=True,
        )
