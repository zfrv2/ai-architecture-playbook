# Three principles and what happens without them

These three decide more than the choice of any product.

## 1. Start with one valuable use case

The use case decides how fresh the data must be, how it is stored and how it is searched. A platform for "all future needs" is expensive and fits nobody.

| Use case | Freshness | Storage | Retrieval |
| --- | --- | --- | --- |
| Monthly revenue (case 1 and 2) | Once a day | Star schema | Fixed metrics |
| Well alarm (case 4) | Under 5 minutes | Time series by well | Last hour of each well |
| Contract question (case 5) | Same day | Passages with position | Keyword search with rights |
| Invoice (case 7) | Hours | State table | Order by number |

## 2. Bring data and AI teams together

If they plan alone, both build a table "customer" and both define "revenue". In case 2, three systems had three revenue numbers. The answer was one file with the definitions. Reports, the interface and the assistant all read it.

| Sign that teams work apart | What I do |
| --- | --- |
| Two tables with nearly the same name | One owner for each table, the second one is removed |
| The assistant and the report disagree | Both read one metric file, and a test compares them |
| Nobody knows who may change a field | A contract with a name and a date |

## 3. Plan for change

AI projects change more often than normal software: a new model, a new rule, a new question. So I ask what the next change will cost. Data cleaned once for one project is old after a few months.

| What will change | What I build so that it is cheap | Seen in |
| --- | --- | --- |
| The model | One gateway, model names in a settings file | Case 3: rules, two open models, one interface |
| The search method | A fixed set of questions to compare | Case 5: three methods, same 1,040 questions |
| A business rule | One place for each rule, with a test | Case 7: one new rule after a mistake, tested in a second |
| The definition of a metric | One file, used everywhere | Case 2 |
