# From a use case to a blueprint

## Three questions before any diagram

Most of the design follows from three answers. I ask them in the first workshop.

| Question | If the answer is... | then... |
| --- | --- | --- |
| **1. What is the main work?** | Answer questions from documents | Blueprint A: search and grounding |
|  | Predict or warn | Blueprint B: trained model with a simple rival |
|  | Do several steps in several systems | Blueprint C: workflow first, agent only for the open part |
| **2. What does the data look like?** | Once a day, tables | Files, dbt, warehouse or lakehouse |
|  | Every second | Stream, event time, repair of late data |
|  | Documents, scans, pictures | Text recognition first, with quality checks by people |
| **3. What are the hard limits?** | Data may not leave the company | Own models, smaller and slower |
|  | Answer in under two seconds | Small model, prepared answers, fewer steps |
|  | Law, audit | Logs, approvals and versions from day one |
|  | One cloud is fixed | Its own services, open formats for the data |

### The same questions for the cases in these systems

| Case | Work | Data | Limit that shaped the design |
| --- | --- | --- | --- |
| 3. Assistant | Questions on numbers and rules | Tables, 27 rule sections | No invented number, margin only for finance |
| 4. Oil wells | Warning | Every second, 27 signals | Data only flows out of the site |
| 5. Contracts | Find a clause | 510 documents | Each team sees its own contracts |
| 6. Messages | Route | Short texts, 77 topics | A wrong route costs more than a minute of work |
| 7. Invoices | Read, check, pay | Documents, order table | Money leaves only once |

## Three blueprints

These are starting points. The yellow box is the part that decides about success, so I build and test it first.

### A. Document assistant (RAG)

![Blueprint of a document assistant](pictures/three-blueprints-1.svg)

First test: is the right passage in the top five? If not, no model can help. Cases 3 and 5.

| Topic | Content |
| --- | --- |
| **Parts on AWS** | S3, pgvector or OpenSearch, Bedrock, Lambda, Cognito |
| **Target to agree** | Right passage in the top five for 85% of real questions, answer under 5 seconds |

### B. Prediction

![Blueprint of a prediction system](pictures/three-blueprints-2.svg)

First test: are the sensors healthy, and does the model beat a simple rule on new machines? Case 4.

| Topic | Content |
| --- | --- |
| **Parts on AWS** | Kinesis or MSK, S3 with Iceberg, SageMaker or a container, dashboard |
| **Target to agree** | Events found, and false alarms for each shift |

### C. Agent with several steps

![Blueprint of an agent](pictures/three-blueprints-3.svg)

First test: does it stop when it should? Read-only tools for the first weeks. Building blocks in cases 3 and 7.

| Topic | Content |
| --- | --- |
| **Parts on AWS** | Step Functions around the agent, Bedrock, one account for each tool, approval screen |
| **Target to agree** | Share of tasks finished, cost for each task, zero actions without a right |

## Rollout in five phases

Each phase ends with a question that can be answered with no. Stopping early is a good result if the answer is no.

| Phase | Usual length | Work | We go on only if |
| --- | --- | --- | --- |
| **1. Understand** | 2 to 3 weeks | Owner, users, one use case, 50 to 200 real questions or examples, access to data | Someone can say what a right answer is worth |
| **2. Prove** | 3 to 5 weeks | The yellow box of the blueprint, on real data, against a simple rival | It beats the rival on data it has not seen |
| **3. Pilot** | 6 to 10 weeks | Sign-in, rights, logs, one team. The system advises, it does not act | People use it, and errors stay below the agreed line |
| **4. Release** | 4 to 6 weeks | Tests before each release, alarms, runbook, training, emergency stop | The team can solve a planned failure without the builders |
| **5. Extend** | open | More teams, next use case, more freedom in small steps | Cost and benefit of the first use case are known |

The lengths are my planning values for one team, not measurements. The proposal in the portfolio shows a full calculation.

### How the freedom grows

| Step | The system may... | Needs before |
| --- | --- | --- |
| Silent | run beside the old process, nobody sees it | Log and comparison |
| Advise | show a suggestion | Source or reason for each suggestion |
| Act with approval | prepare the action | Approval with a name |
| Act inside limits | do safe and clear cases alone | Months of good numbers, limit set by the owner |

### What usually delays a project

- Access to data takes longer than the model
- Nobody has time to judge test answers
- Security is asked at the end

### What I do about it

- Ask for access in the first week
- Plan two hours a week of an expert, in the offer
- Invite security to the first design meeting
