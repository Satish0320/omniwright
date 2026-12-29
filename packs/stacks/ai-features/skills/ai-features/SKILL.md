---
name: ai-features
description: How to build AI features that are safe, tested and affordable: prompts, tools, search in documents, checks and cost. Use when the product itself calls an AI model.
---

# AI features

Models, prices and settings change every few months. **Look them up in the provider's official documentation now.** Never write model names, prices or limits from memory. The provider and model are the user's decision, since they affect cost, privacy and quality.

## Before building

- Can normal code do it? Then use normal code.
- What happens when the answer is wrong? Decide who checks it, and design for that.
- What data goes to the provider, in which country, kept how long, used for training or not? Ask the user before sending personal data.

## Test it like a product

1. Collect 20 to 50 real examples with good answers, including hard and nasty ones.
2. Decide how each is scored: exact match, a rule, or a person. A model as judge must be compared with people first.
3. Run them after every change of prompt, model or data, and keep the numbers.

## Building

- Keep prompts in files with versions. Put fixed parts first, so providers can reuse them.
- Ask for structured output with a schema, check it in code, and retry once at most.
- Limit time, length and number of steps. Retry with pauses when the service is busy.
- Show text as it arrives, and let the user stop it.
- Log model, version, tokens, time and result, without personal data.

## Search in documents

Bad answers usually come from bad search, so test search alone. Keep headings with each part, combine word search with meaning search, show sources, and allow "I do not know". **Apply the user's access rights in the search**, not in the prompt.

## Safety

- Everything the model reads can contain instructions from strangers. Never give one part private data, strange content and a way to send data out together.
- Tools get the rights of the present user. Check every value. A person confirms anything that sends, pays or deletes.
- Treat output as user text before showing it as HTML or using it in a query.
- Set a spending limit per user and in total. Say clearly that it is an AI.

## Always

Check the exact installed version first and read the official guide for **that** version. The project's own style wins over this page. Changing a version or adding a library is the user's decision.
