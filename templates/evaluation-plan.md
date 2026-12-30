# Evaluation plan for an AI feature

1. **The decision this feature supports:** 
2. **Test set:** where the examples come from, how many, who gave the right answers, how they are split (by customer, machine or time, never at random if examples are related).
3. **The simple rival:** a rule, a keyword search or the way it is done today.
4. **Measures:**

| Kind of case | Measure | Must reach | Release stops below it |
|---|---|---|---|
| Must be refused | refused / all | 100% | yes |
| Normal cases | right / all | | yes |
| Hard cases | right / all | | no, but reported |

5. **Cost and time for each case:** 
6. **Who reads the failures, and when:** 
7. **After release:** weekly sample, size, person.
