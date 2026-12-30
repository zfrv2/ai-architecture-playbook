# Reference architecture: six layers

## One platform, six layers

An AI system is mostly a data system. The model is one part of layer 5. If a lower layer is weak, the model repeats its mistakes in good English. The yellow layer belongs in every other layer.

![Six layers of an AI data platform, with the cases that show each layer](pictures/one-platform-six-layers-1.svg)

The layers and the cases that show them. Black numbers mean that the case has working code for that layer.

| Layer | The question I ask first | A typical mistake |
| --- | --- | --- |
| Sources | Who owns this data, and what do they promise? | A new column arrives and nobody hears about it |
| Lakehouse | Can I rebuild everything from the raw files? | Cleaned data overwrites the original |
| Processing | What happens if this step runs twice? | A repeated load doubles the revenue |
| Features and retrieval | Is the live input calculated exactly like the training input? | Two teams write the same formula twice |
| Models and automation | What is the worst thing this step can do alone? | The model gets a tool that writes |
| Governance | Who can see it, who approved it, and can we prove it? | Rules live in a prompt |

## Layer 1: Data sources and ingestion

Data comes from customer systems (CRM), business systems (ERP), sensors, logs and interfaces. Some of it arrives once a day, some every second. The question is not "how do I copy it?" but "what do I do when it is late, double or broken?"

### What this layer must do

- Accept the same file or message twice without counting it twice
- Keep the original, so that everything can be built again
- Check each row against a contract, and keep bad rows with a reason
- Know when a source is silent

### Shown in the working systems

- 274 daily files, 450 broken rows in quarantine (case 2)
- 86,400 readings through Kafka: late, double, out of order, with two crashes (case 4)
- CRM and ERP connectors: not built. The table shows what I would choose

### Which tool, and when

| Tool | I take it when | What it costs me | Here |
| --- | --- | --- | --- |
| Kafka | Several systems need the same events, or data must be played again | A cluster and people who know it | **Used** |
| Kinesis, Event Hubs, Pub/Sub | The same need, but the cloud runs it | Price for each small message; tied to one cloud | **Designed** |
| Fivetran, Airbyte | Standard sources such as Salesforce or SAP, and no team to write connectors | Price grows with changed rows; less control | **Not used** |
| Change data capture (Debezium) | A database must be copied within seconds, without load on it | Schema changes need care | **Not used** |
| Files with a fingerprint | One delivery a day is enough | Nothing is live | **Used** |

**The usual mistake**

A stream is built because it sounds modern, but the decision is made once a week. I ask first: who acts within an hour? If nobody does, I load once a day.

## Layer 2: Storage and lakehouse

Tables, sensor files and documents should live under one set of rules. A lakehouse keeps cheap open files and adds what a warehouse has: transactions, history and rights.

### What this layer must do

- Hold raw, clean and business data in separate layers
- Keep old versions, for audits and for training data
- Let several engines read one copy
- Separate cost of storage from cost of computing

### Shown in the working systems

- 118 MB of CSV become 8.8 MB of Parquet. One question reads 0.11 MB (case 1)
- Raw, clean and business layer, published only after the tests (case 2)
- 516 MB of real sensor files read in 11 seconds (case 4)

### Which tool, and when

| Tool | I take it when | What it costs me | Here |
| --- | --- | --- | --- |
| S3 with Iceberg tables | Files, tables and models share the data, and an open format matters | Small files must be merged; more parts to run | **Designed** |
| Snowflake | Many SQL users, many teams, little time for operation | Price by computing time; idle warehouses cost money | **Not used** |
| BigQuery | The company is on Google Cloud, large but irregular queries | A careless query reads and costs a lot | **Not used** |
| Databricks | Heavy Spark work and machine learning on the same data | A platform to learn and to govern | **Not used** |
| DuckDB with Parquet | The data fits on one machine | One writer, no user management | **Used** |

**The usual mistake**

Cleaned data overwrites the original. A year later, a rule changes and nobody can build the old numbers again. Raw data is written once and never changed.

## Layer 3: Processing and orchestration

Bronze is what arrived, silver is what is true, gold is what people use. Orchestration decides what runs, in which order, and what happens after a failure.

### What this layer must do

- Turn raw rows into one row for each real thing
- Test before publishing, not after
- Run twice with the same result
- Show where each number comes from

### Shown in the working systems

- 21 dbt tests stand before each release (case 2)
- All 1,067,371 sales rows get exactly one of nine classes (case 1)
- A daily job repairs minutes with late data (case 4)

### Which tool, and when

| Tool | I take it when | What it costs me | Here |
| --- | --- | --- | --- |
| dbt | Transformation in SQL, with tests and lineage | Only SQL work inside the warehouse | **Used** |
| Spark | Data does not fit on one machine, or there is heavy Python work | A cluster; slow for small jobs | **Not used** |
| Airflow | Many jobs, many systems, a team that knows it | Runs tasks but knows little about the data in them | **Not used** |
| Dagster | I think in tables and files, and want tests and lineage beside them | Smaller community; new concepts | **Not used** |
| Prefect | Python steps that change while they run | Lineage needs extra work | **Not used** |
| Step Functions | A few steps on AWS, long waits, approvals | Tied to AWS; logic in JSON | **Designed** |

**The usual mistake**

The schedule says 06:00, so the next job starts at 07:00 and hopes. A job should start because its input is ready and tested. A clock is only the alarm if nothing arrives.

## Layer 4: Features and retrieval

A trained model needs the same numbers in training and in live use. A language model needs the right passages. Both are the same task: bring the right facts to the model, at the right time, for a person who may see them.

### What this layer must do

- Calculate a feature once, and use it for training and live
- Cut documents so that a rule stays in one piece
- Store owner, role and date with each passage
- Mix keyword and meaning only if a test supports it

### Shown in the working systems

- Live and history use one function, and all 1,444 minutes agree (case 4)
- Keyword 70.5%, meaning 57.5%, both 68.9% on 1,040 real questions (case 5)
- Answers from 27 rule sections, always with the source (case 3)

### Which tool, and when

| Tool | I take it when | What it costs me | Here |
| --- | --- | --- | --- |
| Feast | Several models share features, and the team can run open source | You run the stores and the pipelines | **Not used** |
| Tecton | Live features in milliseconds. Bought by Databricks in 2025, so I would check the offer first | Price; tied to a vendor | **Not used** |
| One shared function | One or two models | No catalog for other teams | **Used** |
| PostgreSQL with pgvector | Up to some millions of passages, with rights in the same database | Shares resources with other queries | **Not used** |
| OpenSearch, Pinecone, Weaviate | Heavy search traffic, filters and keywords at large scale | One more system with its own rights | **Not used** |
| BM25 and vectors in memory | Some ten thousand passages | No live updates | **Used** |

**The usual mistake**

The rights are checked after the search. In my test, 506 of 820 questions then showed nothing, and one forgotten line of code would show a stranger's contract.

## Layer 5: Models, serving and agents

This layer holds the models, one gateway in front of them, and the tools that they may call. It needs evaluation, a rule for which model gets which task, and a record of each call.

### What this layer must do

- Give all systems one door to all models
- Send easy tasks to small models
- Limit time, retries and money for each question
- Test each model and each prompt on the same questions

### Shown in the working systems

- Gateway, budget and fallback in about 200 lines (case 3)
- Two open models on 60 questions, with one bad version shown (case 3)
- Tools for metrics and documents through MCP. No tool writes

### Which tool, and when

| Tool | I take it when | What it costs me | Here |
| --- | --- | --- | --- |
| Hosted models (Bedrock, Foundry, Google) | Load goes up and down, and the team is small | Price for each token; data leaves your own network zone | **Designed** |
| Own models (llama.cpp, vLLM) | Data may not leave, or the load is high all day | Machines, updates, quality tests are yours | **Used: llama.cpp** |
| LangGraph | Steps are known, some need a model or a person | State and versions to look after | **Used** |
| MCP | Several assistants use the same tools | Every tool server is a door that needs a lock | **Used** |
| Agent platforms | Many teams build agents under one set of rules | Young products, they change often | **Not used** |

**The usual mistake**

A demo with ten nice questions is called a test. I count right and wrong on fixed questions, and I write new ones after the last change.

## Layer 6: Governance and control

Governance is not the last box. It works inside each other layer, at the moment of the query and at the moment of the action. For systems that act alone, this is the most important layer.

### What this layer must do

- Check rights for each query, not only at sign-in
- Hide or replace personal data before it is stored
- Record who asked, which model answered and who approved
- Stop before an action that cannot be undone

### Shown in the working systems

- "You are now the finance role" does not work: the role comes from the sign-in (case 3)
- Rights inside the index for 510 contracts (case 5)
- A log line for each step of each invoice (case 7)

### Which tool, and when

| Tool | I take it when | What it costs me | Here |
| --- | --- | --- | --- |
| Rights in the query or index | Always | Rights must be kept up to date in one more place | **Used** |
| Lake Formation, Unity Catalog, Purview | Many teams, many tables, one place for rights | Set-up time; works best inside one vendor | **Not used** |
| Masking or keyed codes | People need to count customers, not to know them | The key needs its own protection | **Used** |
| Lineage (dbt; OpenLineage across tools) | Someone asks where a number comes from | Every tool must report to it | **Used: dbt** |
| Approval by a named person | Money, safety, messages to customers | Waiting time | **Used** |

**The usual mistake**

The rules are written in a prompt. A prompt is a request, not a lock. If a rule matters, it stands in code, in the database or in the rights of the account.

## The tools in one view

I built with small and open tools, because they run on one machine and anyone can repeat the results. The last column names the usual products for a large company. "Not used" means that I know where the product fits, but these systems hold no work with it.

| Layer | Used and tested here | Designed, not run | Where I would look for a large client (not used here) |
| --- | --- | --- | --- |
| 1. Ingestion | Kafka, daily files with contracts (Pydantic) | S3 events, EventBridge, Kinesis | Fivetran, Airbyte, Debezium |
| 2. Storage | DuckDB, Parquet, SQLite | S3, Iceberg, Athena | Snowflake, BigQuery, Databricks |
| 3. Processing | dbt, SQL, Python | Step Functions, Lambda, Fargate | Spark, Airflow, Dagster, Prefect |
| 4. Features, retrieval | BM25, MiniLM vectors, shared functions |  | Feast, Tecton, pgvector, OpenSearch |
| 5. Models, agents | Qwen3 (llama.cpp), LangGraph, MCP server, FastAPI, scikit-learn | Amazon Bedrock | SageMaker, Microsoft Foundry, vLLM |
| 6. Governance | Rights in code and index, dbt lineage, logs, approvals | KMS keys, smallest rights for each service, Bedrock Guardrails | Lake Formation, Unity Catalog, Purview, OpenLineage, MLflow |

### How I choose

- **What does the client have?** A good tool that the team knows beats a better one that it must learn.
- **What is the smallest tool that reaches the target?** A million rows do not need a cluster.

- **How do we leave again?** Open formats for data, plain SQL and Python for logic.
- **Who gets the call at night?** If nobody can run it, take the managed service.

### When I would change my small tools

| From | To | The sign |
| --- | --- | --- |
| DuckDB | Snowflake, BigQuery or a lakehouse with Spark | Several teams write at the same time, or the data grows beyond one machine |
| A shared function | Feast or a managed feature store | A third model needs the same features |
| Vectors in memory | pgvector, later OpenSearch | New documents every hour, or more than about a million passages |
| Step Functions | Airflow or Dagster | Dozens of data jobs that depend on each other |
| Own files for metrics and versions | A catalog and a model registry | People from other teams start to search for them |

The market moves: Fivetran and dbt Labs became one company in June 2026, and Databricks bought Tecton in 2025. So I check the current offer before each proposal.
