# Example proposal for a fictional energy company

## A client proposal, from the problem to the price

An example of how I would answer a client. The client is fictional: an oil and gas company with 1,000 wells. The findings come from the well-watch project and the prices from AWS.

### The problem in the client's words

"Our engineers find problems too late. The answer to an old problem is often in a report from 2014 that nobody can find."

| Question in the first workshop | Assumed answer |
| --- | --- |
| Who decides something with the result? | The operator on shift, and the reliability engineer in the morning |
| What does a late alarm cost? | The client must tell us. Without this number there is no business case |
| What may never happen? | An automatic action on a well. Data that leaves the region |
| What exists already? | A site historian, 5,000 reports as PDF files, company sign-in |
| How will we know that it worked? | Events found, false alarms for each shift, minutes until a report is found |

### In scope

- Sensor health for each well
- Alarms for slow and sudden events, as advice
- Search in reports, with the source
- Handover to the client's team

### Not in scope

- Control of machines
- New sensors
- Replacing the historian

### Requirements that shape the design

| Quality | Target | Effect on the design |
| --- | --- | --- |
| Delay from sensor to screen | Under 5 minutes | A stream with one-minute averages, no special hardware |
| Availability of the alarms | 99.5% in a month (about 3.6 hours down) | Two zones, and the old limits keep running on site |
| Data loss | None if the line is down for 24 hours | The site gateway stores and sends later |
| Privacy | Operator names are not stored with alarms | Roles instead of names |
| Location | European Union only | Region and model access are fixed in the template |

## Three options and the target picture

A client should see real options, also the cheap one. The points run from 1 (weak) to 5 (strong). I set the weights together with the client, not alone.

| Criterion | Weight | A. Better limits on the old system | B. New platform in steps | C. Large ready-made product |
| --- | --- | --- | --- | --- |
| Finds slow events | 30% | 1 | 4 | 3 |
| Time until the first use | 20% | 5 | 3 | 2 |
| Fits existing systems | 20% | 5 | 4 | 2 |
| Cost over three years | 15% | 5 | 3 | 2 |
| Client can run it alone | 15% | 4 | 3 | 3 |
| **Points** |  | **3.65** | **3.50** | **2.45** |

**The simple option wins on points, and I would say so.** Case 4 shows why it is not enough alone: the simple limit found none of the 36 slow scale events. So I recommend A at once and B in steps. Better limits and sensor health come in the first ten weeks, and the model comes only if it proves its value there.

![Target picture for the fictional client: site, platform, and three groups of users](pictures/three-options-1.svg)

Yellow: the part with a language model. The site keeps its own limits. If the cloud is down, the site is as safe as before.

### Assumptions I would write into the offer

- The historian can export history and send live data
- At least 50 wells have labelled events
- The client names one engineer for each region

- Reports are readable or can be scanned well
- Cloud accounts are ready in week 1
- If one of these is wrong, we agree on time and price again

## Effort and plan

For each package I give three numbers: if all goes well, the likely case, and if much goes wrong. The estimate is (good + 4 × likely + bad) / 6.

| Work package | Phase | Good | Likely | Bad | Estimate in days |
| --- | --- | --- | --- | --- | --- |
| Discovery, definitions, access to data | 1 | 15 | 25 | 45 | 27 |
| Cloud base, security, sign-in | 1 | 15 | 20 | 40 | 22 |
| Data from 50 wells, history and live | 1 | 25 | 40 | 80 | 44 |
| Data quality rules and monitoring | 1 | 10 | 15 | 30 | 17 |
| Alarm model, evaluation, silent test | 2 | 30 | 45 | 90 | 50 |
| Alarm screen, feedback from operators | 2 | 15 | 25 | 45 | 27 |
| Document search for 5,000 reports | 2 | 25 | 35 | 70 | 39 |
| Roll-out to 1,000 wells | 3 | 30 | 45 | 90 | 50 |
| Training, runbook, handover | 3 | 15 | 20 | 35 | 22 |
| **Total** |  |  |  |  | **298** |

If the packages are independent, we stay under 324 days in about nine of ten cases. They are not fully independent, because a late data export delays all of them. So I would offer 298 days and show a reserve of 20% separately.

![Three phases over 26 weeks with a decision after each](pictures/effort-and-plan-1.svg)

26 weeks for a team of three with the client's experts. After A, B and C, the client can stop and keep a useful result.

| Decision point | We go on only if |
| --- | --- |
| **A**, week 10 | The sensor health page is in use, and data from 50 wells is complete |
| **B**, week 18 | In a silent test on new wells, the alarm finds more than the simple limit at the same number of false alarms |
| **C**, week 26 | The client's team has solved one planned failure without us |

## Running cost, risks and responsibilities

| Running cost for 1,000 wells | US dollars per month |
| --- | --- |
| Stream (Kinesis, readings packed in 10-second records) | $111 |
| Stream readers (4 small Fargate tasks) | $157 |
| Files on S3, first year average | $6 |
| Queries (Athena, 500 a day, 0.1 GB each) | $8 |
| Language model for document search | $139 |
| **Total of these lines** | **$419** |

One design detail matters here. The stream service bills each record as at least 1 KB. If each well sends one small record a second, the stream costs $413 a month. If the gateway packs ten seconds together, it costs $111. Not included: test environment, network from the sites, monitoring tools, support and people.

| Risk | Chance | Effect | What we do | Owner |
| --- | --- | --- | --- | --- |
| Too few labelled events | High | High | Start with sensor health, collect feedback from day one | Reliability lead |
| Operators ignore the alarms | Medium | High | Silent test, operators set the limits, false alarms are shown openly | Operations lead |
| Data export is late | High | Medium | Ask in week 1, start with files | Client IT |
| A language model quotes an old report as current | Medium | Medium | Show the date and source, mark replaced reports | Document owner |
| The model gets worse on new wells | Medium | High | Weekly check for each well, fall back to the limit | Data scientist |

### Who does what

| Task | Architect | Data team | Operations | Security | Sponsor |
| --- | --- | --- | --- | --- | --- |
| Definitions and targets | Does | Helps | Decides | Is asked | Is told |
| Platform and data | Decides | Does | Is told | Is asked | Is told |
| Alarm limits | Helps | Does | Decides |  | Is told |
| Security review | Helps | Helps |  | Decides |  |
| Go or stop at A, B, C | Advises | Advises | Advises | Advises | Decides |

Only one person decides on each line. That is the whole value of this table.
