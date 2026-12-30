# How much freedom should an automation have?

The next three cases automate office work. People often begin with an agent. I begin with the lowest step that solves the problem, because each step up is harder to test, slower and more expensive.

| Step | Use it when | Example in this book |
| --- | --- | --- |
| **1. Rule** | The answer follows from clear facts | Is the bank account the same as in our records? (case 7) |
| **2. Small trained model** | There are thousands of labelled examples | Which team gets this message? (case 6) |
| **3. One call to a language model** | The input is free text and the output has a fixed form | Read ten fields from an invoice (case 7) |
| **4. Fixed workflow with a model inside** | The steps are known, and one or two need language | The revenue assistant (case 3) |
| **5. Agent that plans its own steps** | The number of steps is unknown, and a mistake is cheap or can be undone | Not needed in any case here. A good use is research with read-only tools |

## Questions before any automation

- **What happens if it is wrong?** Money, safety and rights need a person or a hard rule.
- **Can it be undone?** A draft can. A payment cannot.
- **How will it say "I do not know"?** Without that answer, it will guess.

- **What happens if it runs twice?** Networks repeat messages. The result must be the same.
- **Who owns the exceptions?** The hard 25% need people with time, not only software.
- **How do we switch it off?** The old way must keep working on that day.

## Tools and rights

| Kind of tool | Example | Control |
| --- | --- | --- |
| Read | Query a metric, search a contract | Rights of the person who asks, not of the system |
| Draft | Prepare an incident or a reply | Marked as a draft, a person sends it |
| Write | Pay, delete, send outside | Rule in code or approval by a named person, with a unique key and a log |
