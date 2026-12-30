# AI automation systems

## The execution loop

Normal software gives the same answer each time. A model does not. So the design puts limits around the model: time, money, tools, a fixed form for the answer, and a check after it.

![An event starts a workflow; the model proposes inside limits, code checks, a person approves risky actions, and each result is logged and fed back](pictures/the-execution-loop-1.svg)

The model has one box. Everything around it is normal code that can be tested.

| Limit | What I set | Where it works |
| --- | --- | --- |
| Fixed form | The answer must match a schema. A metric can only come from a list | Case 3: the list of metrics is part of the schema |
| Time and retries | Two tries, then a second model or a person | Case 3: gateway. Case 7: after three failed tries, a person |
| Money | A budget for each question | Case 3: the call stops above the budget |
| Not sure | A limit on the confidence | Case 6: 27% go to a person |
| One time only | A unique key for each payment | Case 7: 12 crash moments, same payments |
| Record | Each step with its reason | Case 7: log table |

### What can still go wrong

Limits catch what I expected. In case 7, a model read half of an invoice number and one copy was paid in the test. So I keep every answer of the model. A new rule can then be tested on old answers.

### Closed loop

Corrections by people become new examples and new test questions. The system may not learn from them by itself. A new version passes the same gate as new code.

## Tools and actions: draw the border first

An agent is as dangerous as its tools. Before I write a prompt, I write this table. It is the contract between the model and the company.

| Tool | Right | Check before it runs | Can it be undone? |
| --- | --- | --- | --- |
| Ask for a metric (case 3) | Read | Role from the sign-in, metric from the list | Nothing changes |
| Search the rules (case 3) | Read | Only approved documents | Nothing changes |
| Draft an incident (case 3) | Draft | The program stops and waits for an engineer | Yes, reject it |
| Send a message to a team (case 6) | Route | Confidence above the limit, no risky topic | Yes, the team sends it back |
| Pay an invoice (case 7) | Write | 14 rules, unique key, limit of €5,000 | **No.** So the model has no such tool |

### When must it stop?

- **Goal reached:** the answer passes the check
- **Steps used up:** a fixed maximum, for example six
- **Money or time used up:** say so, and give the partial result

- **No progress:** the same call twice
- **Right missing:** refuse and name the reason
- **Cannot be undone:** wait for a person

### A real approval, step by step

1. An employee writes: "Open an incident: tracking coverage fell 8 points today."
2. The model recognises the intent. It prepares a draft and nothing else.
3. The program saves its state and stops. It uses no computer time while it waits.
4. An engineer sees the draft and approves or rejects it. Their name is stored.
5. Only now does normal code write the incident.

### When more than one agent makes sense

Only if the work crosses several systems with different owners and rights, and one agent would need too many tools. Then each agent gets its own account, and one program decides about the order. In these seven cases, one workflow was always enough. More agents mean more calls, more cost and more places to search for a mistake.

## Compute and delivery

The right machine depends on the pattern of the load, not on the model. I start with the smallest thing that reaches the target time.

| Pattern | I choose | Because | Watch out for |
| --- | --- | --- | --- |
| A file arrives, a message comes in | Serverless function | No cost while nothing happens | Time limit (15 minutes on AWS Lambda), slow first start |
| Steps with waiting | Managed workflow | State is kept while people decide | Price for each step at high volume |
| Irregular questions to a language model | Hosted model | No machine to look after | Limits for each minute, price of long texts |
| Scoring all day, small model | Container on normal processors | Cheap and simple | Two copies in two zones |
| Heavy scoring, large model | Machines with graphics cards | Many requests side by side | Expensive if they are idle |
| Millions of rows at night | Batch job | Lowest price for each row | Must finish before the morning |
| A site with a weak line | Small computer on site | Works when the line is down | Updates on many sites |

### What I measured on four normal processor cores

- Route a bank message (case 6): **0.005 s**
- Answer a question, small model (case 3): **5.4 s**
- Read an invoice, small model (case 7): **10.4 s**
- Answer a question, larger model (case 3): **18.1 s**

The small trained model is more than 2,000 times faster than the small language model in case 7. Where ten thousand examples exist, that decides the design.

### One example with numbers

In the proposal for 1,000 wells, a managed stream costs $413 a month if each sensor message is sent alone. If the gateway packs ten seconds into one message, it costs $111. The operator sees the alarm ten seconds later. That is a good trade.

### How it goes live

- First beside the old process, without any effect
- Then for one team, with a way back
- Then more traffic in steps, while the numbers stay good
