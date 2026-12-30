# Which technology, and when

I start from the need and name the product last. The first column is what I would use on AWS, the last two show that the idea moves to another cloud.

| Need | AWS | Azure | Google Cloud | I would not use it when |
| --- | --- | --- | --- | --- |
| Files and tables | S3 with Iceberg | Data Lake Storage, Fabric OneLake | Cloud Storage with Iceberg | A single PostgreSQL holds everything well |
| Queries for reports | Athena or Redshift | Fabric or Synapse | BigQuery | Users need answers in milliseconds |
| Large transformations | dbt, or Spark on Glue or EMR | Databricks or Fabric Spark | Dataproc or BigQuery | The data fits on one machine |
| Events | Kinesis or MSK (Kafka) | Event Hubs | Pub/Sub | Nobody acts within an hour |
| Steps with waiting and approval | Step Functions | Durable Functions, Logic Apps | Workflows | It is one short job |
| Models through an interface | Bedrock | Microsoft Foundry | Gemini Enterprise Agent Platform | A rule solves it |
| Train and run own models | SageMaker AI | Azure Machine Learning | Gemini Enterprise Agent Platform | There is no team to look after them |
| Vector search | pgvector or OpenSearch | AI Search or pgvector | AlloyDB or Vector Search | Keyword search wins the test |
| Rights and lineage | Lake Formation, DataZone | Purview | Knowledge Catalog (Dataplex) | Never. Start small, but start |

## Three choices that come up in each project

| Choice | Take the first when | Take the second when |
| --- | --- | --- |
| **Warehouse or lakehouse** | Mostly tables, SQL users, one team | Files, sensors and models use the same data, and an open format matters |
| **Search (RAG) or fine-tuning** | Facts change, and sources must be shown | The style or a fixed task must be learned, and there are thousands of good examples |
| **Model as a service or own model** | Load is uneven and the team is small | Data may not leave, or the load is high and steady |

Cloud names change often. I check the current name and price before each offer. These were checked in December 2026.
