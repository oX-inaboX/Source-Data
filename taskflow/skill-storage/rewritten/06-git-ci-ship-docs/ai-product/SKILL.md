---
name: ai-product
description: Every product will be AI-powered. The question is whether you'll
---

# AI Product Development

## When to Use

Use this skill when the request clearly matches the capabilities and patterns described above.

## Principles

- LLMs are probabilistic, not deterministic | Description: The same input can give different outputs. Design for variance.
Add validation layers. Never trust output blindly. Build for the
edge cases that will definitely happen. | Examples: Good: Validate LLM output against schema, fallback to human review | Bad: Parse LLM response and use directly in database
- Prompt engineering is product engineering | Description: Prompts are code. Version them. Test them. A/B test them. Document them.
One word change can flip behavior. Treat them with the same rigor as code. | Examples: Good: Prompts in version control, regression tests, A/B testing | Bad: Prompts inline in code, changed ad-hoc, no testing
- RAG over fine-tuning for most use cases | Description: Fine-tuning is expensive, slow, and hard to update. RAG lets you add
knowledge without retraining. Start with RAG. Fine-tune only when RAG
hits clear limits. | Examples: Good: Company docs in vector store, retrieved at query time | Bad: Fine-tuned model on company data, stale after 3 months
- Design for latency | Description: LLM calls take 1-30 seconds. Users hate waiting. Stream responses.
Show progress. Pre-compute when possible. Cache aggressively. | Examples: Good: Streaming response with typing indicator, cached embeddings | Bad: Spinner for 15 seconds, then wall of text appears
- Cost is a feature | Description: LLM API costs add up fast. At scale, inefficient prompts bankrupt you.
Measure cost per query. Use smaller models where possible. Cache
everything cacheable. | Examples: Good: GPT-4 for complex tasks, GPT-3.5 for simple ones, cached embeddings | Bad: GPT-4 for everything, no caching, verbose prompts

## 1. Separate user input:

```typescript
// BAD - injection possible
const prompt = `Analyze this text: ${userInput}`;

// BETTER - clear separation
const messages = [
  { role: 'system', content: 'You analyze text for sentiment.' },
  { role: 'user', content: userInput }, // Separate message
];
```

## 2. Input sanitization:

- Limit input length
- Strip control characters
- Detect prompt injection patterns

## 3. Output filtering:

- Check for system prompt leakage
- Validate against expected patterns

## 4. Least privilege:

- LLM should not have dangerous capabilities
- Limit tool access

## RAG with source verification:

```typescript
const response = await generateWithSources(query);

// Verify each cited source exists
for (const source of response.sources) {
  const exists = await verifySourceExists(source);
  if (!exists) {
    response.sources = response.sources.filter(s => s !== source);
    response.confidence = 'low';
  }
}
```

## Show uncertainty:

- Confidence scores visible to user
- "I'm not sure about this" when uncertain
- Links to sources for verification

## Domain-specific validation:

- Cross-check against authoritative sources
- Human review for high-stakes answers

## Job queue (best for processing):

```typescript
app.post('/process', async (req, res) => {
  const jobId = await queue.add('llm-process', { input: req.body });
  res.json({ jobId, status: 'processing' });
});

// Separate worker processes jobs
// Client polls or uses WebSocket for result
```

## Optimistic UI:

Return immediately with placeholder
Push update when complete

## Serverless consideration:

Edge function timeout is often 30s
Background processing for long tasks

## Store in version control:

```
/prompts
  /chat-assistant
    /v1.yaml
    /v2.yaml
    /v3.yaml
  /summarizer
    /v1.yaml
```

## Version in database:

```typescript
const prompt = await db.prompts.findFirst({
  where: { name: 'chat-assistant', isActive: true },
  orderBy: { version: 'desc' },
});
```

## A/B test prompts:

Randomly assign users to prompt versions
Track metrics per version

## 1. Better prompts:

- Few-shot examples
- Clearer instructions
- Output format specification

## 2. RAG:

- Document retrieval
- Knowledge base integration
- Updates in real-time

## 3. Fine-tuning (last resort):

- When you need specific tone/style
- When context window isn't enough
- When latency matters (smaller fine-tuned model)

# Fine-tuning requirements:
- 100+ high-quality examples
- Clear evaluation metrics
- Budget for iteration

## Limitations

- Use this skill only when the task clearly matches the scope described above.
- Do not treat the output as a substitute for environment-specific validation, testing, or expert review.
- Stop and ask for clarification if required inputs, permissions, safety boundaries, or success criteria are missing.



## Verification

> **ANTI-RATIONALIZATION RULE:** Do not output a success flag until the verification step explicitly passes.

- [ ] Task outputs conform exactly to the required specification.
