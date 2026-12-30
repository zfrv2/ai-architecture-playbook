# Decision log

A decision without its price is an opinion. Each line says what I gave up. The full records are in the repositories.

| Case | Decision | Given up | I would change it if |
| --- | --- | --- | --- |
| 1 | Classify rows, never delete | A smaller table | The client must delete by law |
| 2 | Load once a day | Live figures | A decision needs data in minutes |
| 2 | Lakehouse with pay per query | Very fast repeated queries | Many people need answers in under a second |
| 2 | Test on a copy, then publish | Disk space, a few seconds | The data is too large to copy. Then use an Iceberg branch |
| 3 | Metric layer, no generated SQL | Free questions | Analysts need to explore |
| 3 | Search inside the process | Scale and live updates | More than about 50,000 sections |
| 3 | One gateway for all models | Some new features arrive later | Never for production systems |
| 4 | Kafka with saved position in the database | A little speed | The target supports Kafka transactions |
| 4 | Relative signals only | Some information | Each well has months of its own data |
| 5 | Filter inside the index | Rights must be copied to the index | Rights change every minute. Then check again when showing |
| 5 | The model copies, it does not explain | Friendly summaries | Lawyers ask for them and accept the check |
| 6 | Small trained model | No explanation in words | There are too few examples |
| 6 | Risky topics always to a person | Less automation | Never |
| 7 | Fixed workflow, not an agent | Flexibility | Invoices need steps that nobody can list |
| 7 | Limit of €5,000 | 75 correct invoices need a click | The company sees six months without an error |
