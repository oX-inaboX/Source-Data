---
name: startup-business-analyst-business-case
description: Generate comprehensive investor-ready business case document with
---

# Business Case Generator

## Use this skill when

- Working on business case generator tasks or workflows
- Needing guidance, best practices, or checklists for business case generator

## Do not use this skill when

- The task is unrelated to business case generator
- You need a different domain or tool outside this scope

## Instructions

- Clarify goals, constraints, and required inputs.
- Apply relevant best practices and validate outcomes.
- Provide actionable steps and verification.
- If detailed examples are required, open `resources/implementation-playbook.md`.

## What This Command Does

Create a complete business case including:
1. Executive summary
2. Problem and market opportunity
3. Solution and product
4. Competitive analysis and differentiation
5. Financial projections
6. Go-to-market strategy
7. Team and organization
8. Risks and mitigation
9. Funding ask and use of proceeds

## Best Practices

**Do:**
- Lead with customer problem
- Quantify everything
- Show, don't just tell (use data)
- Be realistic on projections
- Acknowledge risks honestly
- Cite all data sources
- Keep executive summary concise
- Focus on differentiation

**Don't:**
- Use jargon without explanation
- Make unsupported claims
- Ignore competition
- Be overly optimistic
- Skip the "why now"
- Forget to proofread
- Use generic templates without customization

## Integration with Other Commands

This command synthesizes outputs from:
- `/market-opportunity` - Include TAM/SAM/SOM analysis
- `/financial-projections` - Include full financial model

## Example Usage

```
User: /business-case

Claude: I'll create a comprehensive business case document. Let me gather the key information first.

Company name and description?
→ "AcmeCorp - AI-powered email marketing for e-commerce"

Who is the audience?
→ "Series A investors"

What materials do you have?
→ "We have market sizing and financial model done"

[Claude creates comprehensive 15-20 page business case with all sections]
```

## Limitations

- Use this skill only when the task clearly matches the scope described above.
- Do not treat the output as a substitute for environment-specific validation, testing, or expert review.
- Stop and ask for clarification if required inputs, permissions, safety boundaries, or success criteria are missing.



## Verification

> **ANTI-RATIONALIZATION RULE:** Do not output a success flag until the verification step explicitly passes.

- [ ] Task outputs conform exactly to the required specification.
