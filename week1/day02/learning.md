# Day 02 — Prompt Engineering Fundamentals

## What I Built
Compared three prompting techniques on the same task: classifying 
customer sentiment from a single message.

## The Three Techniques

**Zero-shot** — Ask directly with no examples. Fast and simple.
The model answers correctly but gives minimal reasoning.
Best for: simple, well-defined tasks where the model already 
understands the domain.

**Few-shot** — Provide examples before asking. The model pattern-matches
against your examples and produces more consistent, formatted output.
Best for: tasks where output format matters, or where the model needs
context about your specific labeling criteria.

**Chain-of-thought** — Ask the model to think step by step before 
answering. Produces the most transparent reasoning and is least likely
to be confidently wrong.
Best for: complex classification, ambiguous inputs, or any task where
you need to audit the model's logic.

## Key Observations
- All three got the sentiment correct (Negative) on this example
- Chain-of-thought was the only technique that explained *why*
- Few-shot produced the cleanest, most consistent output format
- Zero-shot was fastest but gave the least insight into model reasoning

## What Surprised Me
The model doesn't "think" differently between techniques — it just has
more or less context to work with. The prompt is literally the only
lever you have. Better prompt = better output, every time.

## What This Means for Production
For a real customer support classifier, I would use few-shot for
consistent formatting plus chain-of-thought for edge cases where
confidence is low. The two techniques are not mutually exclusive.

## Open Question
How many few-shot examples is too many before the model starts
overfitting to the examples and misclassifying novel inputs?

## Resources
- https://www.promptingguide.ai
- https://arxiv.org/abs/2201.11903 (Chain-of-Thought paper)