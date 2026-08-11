# Ejecución en AWS

1. Crear bucket S3 privado y las carpetas `raw/` y `processed/`.
2. Crear la política de `iam/datalake-policy.json` reemplazando el bucket.
3. Crear el rol `Lab1-DataEngineer-Role` confiando en Glue y adjuntar la política + `AWSGlueServiceRole`.
4. Subir `data/ventas_raw.csv` a `raw/`.
5. Crear un Glue Spark Job con `glue/etl_job.py` y argumentos `--RAW_PATH` y `--PROCESSED_PATH`.
6. Crear `Crawler-Laboratorio-1` apuntando a `processed/` y base `db_analitica_ia`.
7. Ejecutar job y crawler; validar tabla catalogada.
