# ADR-XXX: [Decision Title]

**Status**: [Accepted | Rejected | Superseded]
**Date**: YYYY-MM-DD
**Commit**: [commit hash]
**Phase**: [Phase X.Y]
**CPython Reference**: [file:line]
**Related PEPs**: [PEP numbers]

## Context

What problem are we solving? What constraints exist?

[Describe the situation, requirements, and constraints that led to this decision]

## Decision

What approach did we choose?

[Clear, concise statement of the decision]

### Code Example

```c
// Our mini-cpython implementation
[relevant code snippet showing the decision in action]
```

## Rationale

### Why This Approach?

[Numbered list of reasons supporting this decision]
1. Reason 1
2. Reason 2
3. Reason 3

### Alternatives Considered

**Alternative A: [Name]**
- Description: [what it is]
- Pros: [advantages]
- Cons: [disadvantages]
- **Why rejected**: [specific reason]

**Alternative B: [Name]**
- Description: [what it is]
- Pros: [advantages]
- Cons: [disadvantages]
- **Why rejected**: [specific reason]

## CPython Comparison

### What CPython Does

[Explanation of CPython's approach with file references]

```c
// CPython implementation (simplified excerpt)
// File: /home/user/cpython/[file]:[line range]
[relevant CPython code snippet]
```

### What We're Doing Differently

[Explain our simplifications and why]

| Aspect | Mini-CPython | Real CPython | Why Different? |
|--------|--------------|--------------|----------------|
| Aspect 1 | Our approach | Their approach | Reason |
| Aspect 2 | Our approach | Their approach | Reason |

### Historical Evolution

- **Python 0.9 (1991)**: [original approach or N/A]
- **Python X.Y (YEAR)**: [significant change]
- **Python X.Y (YEAR)**: [modern approach]

## Trade-offs

### Benefits ✅
- Benefit 1: [description]
- Benefit 2: [description]
- Benefit 3: [description]

### Limitations ❌
- Limitation 1: [description and impact]
- Limitation 2: [description and impact]
- Limitation 3: [description and impact]

### Performance Implications
- [Discussion of performance characteristics]
- [Benchmarks if available]
- [Comparison to CPython]

## Learning Outcomes

After implementing this commit, you should understand:

1. **Conceptual**: [High-level concept]
   - [Specific learning point]
   - [Specific learning point]

2. **Technical**: [Implementation detail]
   - [Specific learning point]
   - [Specific learning point]

3. **Practical**: [Real-world application]
   - [Specific learning point]
   - [Specific learning point]

## Self-Check Questions

Test your understanding:

1. **Question**: [Conceptual question]
   - **Answer**: [Expected answer]

2. **Question**: [Technical question]
   - **Answer**: [Expected answer]

3. **Question**: [Design question]
   - **Answer**: [Expected answer]

## References

### CPython Source
- Primary: `/home/user/cpython/[file]:[specific lines]`
- Related: `/home/user/cpython/[file]:[specific lines]`

### PEPs
- [PEP XXX](https://peps.python.org/pep-XXXX/) - [Title]

### Commits
- CPython commit: [hash] - [description]
- Our commit: [hash] - [description]

### Papers & Articles
- [Author, Year] - "[Title]" - [Link]

### External Resources
- [Resource name] - [Link]

## Exercises

### Exercise 1: [Title]
**Difficulty**: ⭐⭐☆☆☆ (Easy/Medium/Hard)
**Estimated Time**: [X minutes/hours]
**Learning Goal**: [What you'll learn]

**Task**: [Detailed description of what to implement]

**Hints**:
- Hint 1
- Hint 2

**Solution Path**: [High-level approach without full code]

### Exercise 2: [Title]
**Difficulty**: ⭐⭐⭐☆☆
**Estimated Time**: [X minutes/hours]
**Learning Goal**: [What you'll learn]

**Task**: [Detailed description]

**Hints**:
- Hint 1
- Hint 2

## Related ADRs

- **Builds on**: ADR-XXX - [Title]
- **Related to**: ADR-XXX - [Title]
- **Superseded by**: ADR-XXX - [Title] (if applicable)

---

**Revision History:**
- YYYY-MM-DD: Initial version
- YYYY-MM-DD: [Update description]
