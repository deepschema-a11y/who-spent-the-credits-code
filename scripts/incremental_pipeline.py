"""incremental_pipeline.py - process new rows then stop. Runs on Databricks."""
def run(spark):
    from pyspark.sql import functions as F
    source = spark.readStream.table("support.raw.comments")
    labelled = source.withColumn(
        "label",
        F.expr("ai_classify(body, array('damage','delay','billing','other'))"),
    )
    (labelled.writeStream
        .option("checkpointLocation", "/Volumes/support/ai/checkpoints/comments")
        .trigger(availableNow=True)
        .toTable("support.ai.comment_labels"))

if __name__ == "__main__":
    print("import run() from a notebook and pass the Spark session")
