# One platform, six layers

An AI system is mostly a data system. The model is one part of layer 5. If a lower layer is weak, the model repeats its mistakes in good English. The yellow layer belongs in every other layer.

![Six layers of an AI data platform, with the cases that show each layer](pictures/one-platform-six-layers-1.svg)

The layers and the cases that show them. Black numbers mean that the case has working code for that layer.

| Layer | The question I ask first | A typical mistake |
| --- | --- | --- |
| Sources | Who owns this data, and what do they promise? | A new column arrives and nobody hears about it |
| Lakehouse | Can I rebuild everything from the raw files? | Cleaned data overwrites the original |
| Processing | What happens if this step runs twice? | A repeated load doubles the revenue |
| Features and retrieval | Is the live input calculated exactly like the training input? | Two teams write the same formula twice |
| Models and automation | What is the worst thing this step can do alone? | The model gets a tool that writes |
| Governance | Who can see it, who approved it, and can we prove it? | Rules live in a prompt |
