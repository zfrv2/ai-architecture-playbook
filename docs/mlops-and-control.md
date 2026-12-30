# MLOps, observability and control

## Code, data, prompts and models under one release process

A prompt changes the behaviour of a system as much as code does. So everything gets a version, passes the same tests, and can go back.

| What | Where the version lives | Test before release | State here |
| --- | --- | --- | --- |
| Code | Git | Unit tests, second person | Tests run on GitHub at each change |
| Data | Fingerprint of each file, load number | Contracts and dbt tests | Built in case 2 |
| Prompt | Git, beside the code | 60 fixed questions | Built in case 3 |
| Model | Exact name in the settings file. For own models: a registry such as MLflow or SageMaker | Same questions, old against new | File names only. No registry yet |
| Search index | Built from a stated document version | 1,040 questions | Built in case 5 |
| Infrastructure | Template in Git | Template check, preview of changes | Checked, never deployed |

### What a gate is good for: a true story from case 3

- Prompt 1: first try: **24 of 40**
- Prompt 2: metrics explained better: **17 of 40**
- Prompt 3: with seven examples: **38 of 40**

Prompt 2 looked better to me when I read it. It was clearly worse. Without the fixed questions, I would have released it.

### Three loops

| Loop | Starts when | Ends with |
| --- | --- | --- |
| **CI**, integration | Someone changes code, a prompt or a contract | Tests are green, or the change is refused |
| **CD**, delivery | The tests are green | 5% of traffic, then more. Back to the old version if errors, cost or refusals rise |
| **CT**, training | Enough new corrected examples exist, or drift is seen | A new model that beat the old one on the same test. A person releases it |

### A/B test or not?

An offline test says which version is more often right. An A/B test says which one helps people more. I use the second only after the first, never for safety rules, and I fix the size of the test before it starts.

## Observability and drift

A normal system fails with an error. An AI system can fail with a friendly wrong answer. So I watch quality and not only the machine.

| Signal | How I measure it | What it can mean | In the systems |
| --- | --- | --- | --- |
| Speed | Half of the answers and the slowest 5% | Model overloaded, texts too long | Case 3: 18 s and 33 s, too slow for users |
| Cost | Tokens for each question and team | A loop, or a prompt that grew | Case 3: log for each call |
| Accuracy | Weekly sample, judged by people | The world has changed | Designed |
| Retrieval misses | Is the right passage in the first results? | New words, missing documents | Case 3: 28 of 33. Case 5: 70.5% |
| Data drift | Range of each input against the training data | A sensor or a source has changed | Case 4: sensor health |
| Model drift | Share of sure answers over time | New topics | Case 6, see below |
| Refusals | Share of refused and unclear answers | Rule too strict, or an attack | Designed |

### A drift signal that costs nothing

In case 6 I removed ten topics from the training data and then sent their messages. The system did not know the topics, but it became less sure:

- Known topics, sent to a person: **8.3%**
- New topics, sent to a person: **57.8%**

So a rising share of "not sure" is an early sign that customers ask about something new. It also shows the limit of this method: 42% of the new messages were still routed with confidence, and wrongly.

### What I store for each answer

- Time, user role, version of model, prompt and index
- Sources and tools that were used
- Tokens, cost, time, result of the check
- Not the text of the question, if it can hold personal data

### What I do when a number moves

- Look at ten examples before I change anything
- Find the layer: data, search, model or rule
- Go back to the old version if people are affected
- Add the case to the fixed questions

## Compliance and control

Rules from law and from the company become things that run: a right, a limit, a log, a place.

| Need | How I build it | Shown |
| --- | --- | --- |
| Role-based access (RBAC) | The role comes from the sign-in. It is checked in the metric layer and in the search index | Cases 3 and 5 |
| Audit log | Who, when, which version, which decision. Only new lines, no changes | Case 7 |
| Spending limit | Budget for each question in the gateway, monthly alarm in the cloud | Case 3, AWS template |
| Data stays in the region | Storage and model access in one EU region | AWS design |
| Delete a person (GDPR) | Find by the keyed code, delete in raw data, build again | Written, not automated |
| Keep only what is needed | Email replaced before storage, old raw data removed after 13 months | Case 2 |
| People can object | A person can look at each automated decision again | Cases 6 and 7 |

### Who decides what?

| Decision | Machine alone | Machine proposes, person decides | Person alone |
| --- | --- | --- | --- |
| Answer a question from approved sources | Yes |  |  |
| Route a normal bank message | Above 98% on tests | Below the limit |  |
| Stolen card, unknown payment |  |  | Yes |
| Pay an invoice | All rules fit, up to €5,000 | Everything else |  |
| Alarm at an oil well |  | Always |  |
| Change a limit or a rule |  |  | Yes, two people |

### Who sets the border?

The business owner, with the numbers from the test. I bring the table, for example: at the 98% limit, 46 of 3,080 messages go to the wrong team. The owner says whether that is acceptable.

### Emergency stop

Each automation needs a switch that one person can use at night. After it, the old process must still work. I test this before the start, not after the first accident.
