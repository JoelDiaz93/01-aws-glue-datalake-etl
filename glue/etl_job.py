import sys
from awsglue.context import GlueContext
from awsglue.dynamicframe import DynamicFrame
from awsglue.job import Job
from awsglue.utils import getResolvedOptions
from pyspark.context import SparkContext
from pyspark.sql.functions import col, to_date

args = getResolvedOptions(sys.argv, ['JOB_NAME', 'RAW_PATH', 'PROCESSED_PATH'])
glue_context = GlueContext(SparkContext.getOrCreate())
spark = glue_context.spark_session
job = Job(glue_context)
job.init(args['JOB_NAME'], args)

source = glue_context.create_dynamic_frame.from_options(
    connection_type='s3', format='csv',
    format_options={'withHeader': True, 'separator': ','},
    connection_options={'paths': [args['RAW_PATH']]},
)
df = source.toDF()
processed = (df
    .withColumn('fecha', to_date(col('fecha'), 'yyyy-MM-dd'))
    .withColumn('monto', col('monto').cast('double'))
    .filter(col('monto') > 0)
    .fillna({'categoria': 'Sin Clasificar'}))

glue_context.write_dynamic_frame.from_options(
    frame=DynamicFrame.fromDF(processed, glue_context, 'processed'),
    connection_type='s3',
    connection_options={'path': args['PROCESSED_PATH']},
    format='parquet',
)
job.commit()
