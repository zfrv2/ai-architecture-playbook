# Governance that fits on two pages

Governance fails when it is a document that nobody opens. I tie each rule to something that runs: a test, a right, a log or a named person.

| Question | Answer in these systems | Proof |
| --- | --- | --- |
| What data do we have, and who owns it? | One owner for each source, contract in the code | Contract files, quarantine report |
| Where does this number come from? | Each layer is built from the one before | dbt lineage, bridge test |
| Who may see it? | Role from sign-in, filter in the query or the index | Tests with a forbidden role |
| Which model answered, and which version? | The gateway writes it for each call | Usage log |
| Who approved this action? | Name and time are stored with the action | Audit table |
| How do we delete a person's data? | Find by the keyed code, remove from raw files, rebuild | Written process, not automated yet |

## Personal data

- Collect less: the warehouse never receives the email address.
- A keyed code replaces it. In law this is still personal data, because the key exists.

- Logs hold cost and time, not the text of the question.
- Reports with fewer than ten people in a group are not shown. This rule is a proposal, not in the demo.

## EU AI Act, my first reading

| System | Likely group | What I would do now |
| --- | --- | --- |
| Revenue assistant | Low risk. People must know that they talk to an AI | Label it, keep the sources visible |
| Well alarm | Needs a legal check, because it could count as a safety part of critical infrastructure | Treat it as high risk from the start: logs, tests, human control |
| Contract search | Low risk as a help for lawyers | Show the source, a person decides |
| Message routing | Low risk. A person is always reachable | Tell the customer when a machine answers |
| Invoices | Low risk. It does not judge people | Keep the log, let people correct it |

The rules for high-risk systems in Annex III are now planned for 2 December 2027, and for AI inside regulated products (Annex I) for 2 August 2028. I am not a lawyer. A lawyer must confirm the group of each system.
