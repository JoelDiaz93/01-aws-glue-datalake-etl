# AWS Glue Data Lake ETL

Laboratorio de IAM + S3 + AWS Glue para transformar una capa Raw CSV en Parquet procesado y catalogarla con Glue Data Catalog.

## Arquitectura

```mermaid
flowchart LR
  CSV[CSV Raw] --> S3R[S3 raw/]
  S3R --> GLUE[AWS Glue Spark ETL]
  GLUE --> S3P[S3 processed/ Parquet]
  S3P --> CRAWLER[Glue Crawler]
  CRAWLER --> CAT[Glue Data Catalog]
  CAT --> AI[Analytics / SageMaker]

```

## Qué incluye este repositorio

- Código y configuraciones versionables para reproducir el ejercicio.
- Datos de ejemplo cuando el material no incluía el dataset original.
- Checklist de ejecución y evidencias para documentar el laboratorio.
- Variables sensibles fuera del repositorio mediante `.env`/parámetros.

## Alcance

Este repositorio prepara la implementación, pero los recursos cloud deben crearse/ejecutarse en tu propia cuenta y pueden generar costos.



## Fuente académica

Laboratorio 1 — Ingeniería de Datos con AWS e Inteligencia Artificial (03/05/2026).

> No se incluyen los PDFs/PPTX del curso. El código de este repositorio es una implementación propia basada en los requerimientos del material proporcionado.

## Evidencias sugeridas para la entrega

Consulta `evidence/README.md` y agrega allí tus capturas antes de entregar o publicar.
