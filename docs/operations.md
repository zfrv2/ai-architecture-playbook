# Keeping it alive: tests, releases, monitoring

A demonstration works once. A product must work on a Monday when nobody is watching. This is how I would run all seven systems.

| Before each release | What must pass |
| --- | --- |
| Code | Unit tests, format, a second person reads it |
| Data | Contracts, dbt tests, and the total must match the ledger |
| Model | The new model must beat the old one and the simple rival on the same test, split by well, customer or time |
| Language model or prompt | All evaluation questions. Every question that must be refused, must be refused |
| Infrastructure | Template check, change preview, and a way back |

| Signal | I look at it | Alarm when |
| --- | --- | --- |
| No load has succeeded | Every hour | 26 hours have passed |
| Rejected rows | Every day | More than 1% or five times the usual number |
| Input data has changed | Every week | A signal leaves the range of the training data |
| Share sent to people | Every day | It moves by more than five points |
| Answers replaced by the number check | Every day | More than 2% |
| Cost for each question | Every day | Above the budget |
| Users who said "not helpful" | Every week | I read all of them |

## When something breaks

- **First stop the damage.** Switch off the automation, and people continue the old way.
- **Then tell the users.** One message: what is wrong, which numbers to ignore, when the next message comes.
- **Go back.** The last good version is still there.

- **Then find the cause.** Follow one record through each layer.
- **Write a test** that would have caught it.
- **Share what you learned** without blaming a person.

The alarm limits above are starting values. After a month, I set them from real data.
