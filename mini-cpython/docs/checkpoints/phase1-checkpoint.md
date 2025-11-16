# Phase 1 Checkpoint: Lexical Analysis

## Completion Criteria

Before moving to Phase 2, ensure you can answer these questions and complete these exercises.

## Part 1: Self-Assessment Quiz

### Conceptual Understanding

**Question 1**: What is the purpose of lexical analysis in the compilation pipeline?

<details>
<summary>Click to see answer</summary>

Lexical analysis (tokenization) converts raw source code (characters) into tokens. It:
- Identifies lexical structure (what is a number? what is an operator?)
- Removes irrelevant details (whitespace, comments)
- Simplifies the parser by providing structured input
- Tracks position information for error reporting

This separation of concerns makes both the lexer and parser simpler.
</details>

**Question 2**: What's the difference between a token's `type` and its `lexeme`?

<details>
<summary>Click to see answer</summary>

- **Type**: The category/classification (e.g., `TOKEN_INTEGER`)
- **Lexeme**: The actual text from the source code (e.g., `"123"`)

Multiple lexemes can have the same type:
- `"42"`, `"0"`, `"999"` all have type `TOKEN_INTEGER`
- `"+"`, `"-"`, `"*"` have types `TOKEN_PLUS`, `TOKEN_MINUS`, `TOKEN_STAR`
</details>

**Question 3**: Why do we need `TOKEN_EOF`?

<details>
<summary>Click to see answer</summary>

`TOKEN_EOF` signals the end of input to the parser. Without it:
- The parser wouldn't know when to stop
- Infinite loops could occur
- Error detection would be harder

It's a sentinel value that cleanly terminates the token stream.
</details>

**Question 4**: Why track line and column numbers?

<details>
<summary>Click to see answer</summary>

Position tracking enables helpful error messages:
- **Bad**: "Syntax error"
- **Good**: "Syntax error at line 42, column 15"

This is essential for:
- Debugging
- IDE integration (syntax highlighting, diagnostics)
- User experience
</details>

### Technical Understanding

**Question 5**: How does our tokenizer handle whitespace?

<details>
<summary>Click to see answer</summary>

The `skip_whitespace()` function:
1. Peeks at the current character
2. If it's a space/tab/newline, advance past it
3. Repeat until a non-whitespace character is found
4. Update line numbers when encountering `\n`

Whitespace is skipped BEFORE each token, not after.
</details>

**Question 6**: What does single-character lookahead mean?

<details>
<summary>Click to see answer</summary>

Single-character lookahead means we can `peek()` at the next character without consuming it.

Example:
```c
if (isdigit(peek(lexer))) {
    // Next char is a digit, so scan an integer
    return scan_integer(lexer);
}
```

This is sufficient for our current tokens but would need extending for multi-char operators like `==`.
</details>

**Question 7**: Walk through tokenizing `"2+3"` step-by-step.

<details>
<summary>Click to see answer</summary>

1. **Initialize**: `current = "2+3"`, `line=1`, `column=1`
2. **Token 1**:
   - Skip whitespace (none)
   - Mark start: `start = "2+3"`
   - Peek: `'2'` (digit) → call `scan_integer()`
   - Advance: consume `'2'`, `current = "+3"`
   - Peek: `'+'` (not digit) → stop
   - Create token: `TOKEN_INTEGER`, lexeme=`"2"`, line=1, col=1
3. **Token 2**:
   - Skip whitespace (none)
   - Mark start: `start = "+3"`
   - Advance: consume `'+'`, `current = "3"`
   - Match `'+'` → create token: `TOKEN_PLUS`, lexeme=`"+"`, line=1, col=2
4. **Token 3**:
   - Skip whitespace (none)
   - Mark start: `start = "3"`
   - Peek: `'3'` (digit) → call `scan_integer()`
   - Advance: consume `'3'`, `current = ""`
   - Peek: `'\0'` (end) → stop
   - Create token: `TOKEN_INTEGER`, lexeme=`"3"`, line=1, col=3
5. **Token 4**:
   - At end: create `TOKEN_EOF`

Result: `[ INTEGER("2"), PLUS("+"), INTEGER("3"), EOF ]`
</details>

### Design Understanding

**Question 8**: Why did we choose a manual state machine over regex?

<details>
<summary>Click to see answer</summary>

**Advantages of manual state machine**:
- **Educational**: See exactly how character → token works
- **Control**: Custom logic for edge cases
- **Debuggable**: Easy to step through with a debugger
- **No dependencies**: Just C, no regex library needed
- **Performance**: Can optimize hot paths

**Disadvantages**:
- More code than regex patterns
- Manual error handling

For learning, the advantages outweigh the disadvantages. See ADR-001 for full rationale.
</details>

## Part 2: Code Comprehension

### Exercise 1: Trace Token Creation

Given this code, what tokens are created?

```c
Lexer lexer;
lexer_init(&lexer, "(10 + 20) * 3");

Token t1 = lexer_next_token(&lexer);
Token t2 = lexer_next_token(&lexer);
Token t3 = lexer_next_token(&lexer);
```

<details>
<summary>Click to see answer</summary>

- `t1`: `TOKEN_LPAREN`, lexeme=`"("`, line=1, col=1
- `t2`: `TOKEN_INTEGER`, lexeme=`"10"`, line=1, col=2
- `t3`: `TOKEN_PLUS`, lexeme=`"+"`, line=1, col=5

(Note: Column numbers reflect position AFTER whitespace skipping)
</details>

### Exercise 2: Identify the Bug

What's wrong with this code?

```c
Token token = lexer_next_token(&lexer);
if (token.type == TOKEN_INTEGER) {
    int value = atoi(token.lexeme);
    printf("Value: %d\n", value);
}
token_free(&token);
```

<details>
<summary>Click to see answer</summary>

**Bug**: Memory leak if token type is NOT `TOKEN_INTEGER`.

The `token_free()` is outside the `if` block, but if we add an `else` branch, we might forget to free. Better:

```c
Token token = lexer_next_token(&lexer);
if (token.type == TOKEN_INTEGER) {
    int value = atoi(token.lexeme);
    printf("Value: %d\n", value);
}
// Always free, regardless of type
token_free(&token);
```

Actually, the original code is correct! But be careful with early returns:

```c
// BAD:
Token token = lexer_next_token(&lexer);
if (token.type != TOKEN_INTEGER) {
    return;  // Memory leak! Forgot to free.
}
token_free(&token);

// GOOD:
Token token = lexer_next_token(&lexer);
if (token.type != TOKEN_INTEGER) {
    token_free(&token);
    return;
}
token_free(&token);
```
</details>

## Part 3: Hands-On Exercises

### Exercise 1: Add Support for Modulo Operator (`%`)

**Difficulty**: ⭐☆☆☆☆ (Very Easy)
**Time**: 15 minutes

**Task**: Add tokenization for the modulo operator `%`.

**Steps**:
1. Add `TOKEN_MODULO` to the `TokenType` enum in `tokenizer.h`
2. Add case for `'%'` in `lexer_next_token()` in `tokenizer.c`
3. Add case in `token_type_to_string()` for debugging
4. Write a test in `test_tokenizer.c`

**Test Code**:
```c
void test_modulo() {
    Lexer lexer;
    lexer_init(&lexer, "10 % 3");

    Token t1 = lexer_next_token(&lexer);
    Token t2 = lexer_next_token(&lexer);
    Token t3 = lexer_next_token(&lexer);

    int passed = (t1.type == TOKEN_INTEGER &&
                  t2.type == TOKEN_MODULO &&
                  t3.type == TOKEN_INTEGER);

    token_free(&t1);
    token_free(&t2);
    token_free(&t3);

    test_result("test_modulo", passed);
}
```

<details>
<summary>Hint</summary>

Follow the pattern of `TOKEN_PLUS`:
```c
case '%': return make_token(lexer, TOKEN_MODULO);
```
</details>

### Exercise 2: Add Support for Equality Operator (`==`)

**Difficulty**: ⭐⭐⭐☆☆ (Medium)
**Time**: 45 minutes

**Task**: Add tokenization for `==` (and keep `=` separate if you want to add it).

**Challenge**: This requires **two-character lookahead**.

**Hint**:
```c
case '=':
    if (peek(lexer) == '=') {
        advance(lexer);  // Consume the second '='
        return make_token(lexer, TOKEN_EQUAL_EQUAL);
    } else {
        return make_token(lexer, TOKEN_EQUAL);
    }
```

**Test Code**:
```c
void test_equality() {
    Lexer lexer;
    lexer_init(&lexer, "10 == 20");

    Token tokens[4];
    for (int i = 0; i < 4; i++) {
        tokens[i] = lexer_next_token(&lexer);
    }

    int passed = (tokens[0].type == TOKEN_INTEGER &&
                  tokens[1].type == TOKEN_EQUAL_EQUAL &&
                  tokens[2].type == TOKEN_INTEGER &&
                  tokens[3].type == TOKEN_EOF);

    for (int i = 0; i < 4; i++) {
        token_free(&tokens[i]);
    }

    test_result("test_equality", passed);
}
```

### Exercise 3: Add Floating-Point Numbers

**Difficulty**: ⭐⭐⭐☆☆ (Medium)
**Time**: 1 hour

**Task**: Extend `scan_integer()` to handle floats like `3.14`, `0.5`.

**Challenges**:
- Distinguish `3.14` (float) from `3` followed by `.14`
- Handle edge cases: `3.` (invalid?), `.5` (valid?)

**Hint**:
```c
static Token scan_number(Lexer* lexer) {
    // Scan integer part
    while (isdigit(peek(lexer))) {
        advance(lexer);
    }

    // Check for decimal point
    if (peek(lexer) == '.') {
        // Peek ahead: is next char a digit?
        // If yes, it's a float
        // If no, it's just an integer followed by '.'
    }

    // Decide TOKEN_INTEGER vs TOKEN_FLOAT
}
```

## Part 4: CPython Code Reading

### Exercise 1: Find the Fast Path

Open `/home/user/cpython/Parser/lexer/lexer.c` and find `tok_nextc()`.

**Question**: What is the "fast path" and when is it taken?

<details>
<summary>Click to see answer</summary>

**Fast path** (lines ~64-71):
```c
if (tok->cur != tok->inp) {
    // Character available in buffer
    tok->col_offset++;
    return Py_CHARMASK(*tok->cur++);
}
```

This is taken when:
- Characters are already in the buffer (`tok->cur != tok->inp`)
- No need to call `underflow()` (read from file/stdin)

**Slow path**: When buffer is exhausted, call `tok->underflow()` to refill.

This buffering optimization makes CPython's tokenizer faster for large files.
</details>

### Exercise 2: Understand Null Byte Detection

**Question**: Why does CPython check for null bytes? (line ~89-92)

<details>
<summary>Click to see answer</summary>

```c
if (contains_null_bytes(tok->line_start, tok->inp - tok->line_start)) {
    _PyTokenizer_syntaxerror(tok, "source code cannot contain null bytes");
    tok->cur = tok->inp;
    return EOF;
}
```

**Reasons**:
1. **Security**: Null bytes can be used to bypass security checks
2. **C strings**: C uses `\0` as string terminator, could cause bugs
3. **Unicode**: Null byte is not a valid character in UTF-8 text
4. **PEP 263**: Source encoding declaration requires ASCII-compatible

Python source files must not contain `\0` characters.
</details>

## Part 5: Performance Analysis

### Benchmark Exercise

**Task**: Measure tokenization performance.

```c
#include <time.h>

int main() {
    // Create a large expression
    char source[10000] = "";
    for (int i = 0; i < 1000; i++) {
        strcat(source, "1 + ");
    }
    strcat(source, "2");

    clock_t start = clock();

    Lexer lexer;
    lexer_init(&lexer, source);

    Token token;
    int count = 0;
    do {
        token = lexer_next_token(&lexer);
        token_free(&token);
        count++;
    } while (token.type != TOKEN_EOF);

    clock_t end = clock();

    printf("Tokenized %d tokens in %f ms\n",
           count,
           (double)(end - start) / CLOCKS_PER_SEC * 1000);

    return 0;
}
```

**Questions**:
1. How many tokens per second can you process?
2. What's the bottleneck? (Use a profiler or add timing to individual functions)
3. How could you optimize it?

## Part 6: Teaching Test

**Final Challenge**: Can you explain the tokenizer to someone else?

Try to explain (out loud or in writing):
1. What the tokenizer does (high-level)
2. How it works (step-by-step for `"2 + 3"`)
3. Why we made our design choices
4. How it compares to CPython's tokenizer

If you can do this confidently, you've mastered Phase 1! 🎉

## Completion Checklist

- [ ] Answered all quiz questions correctly
- [ ] Traced token creation for complex expressions
- [ ] Completed at least one hands-on exercise
- [ ] Read and understood CPython's `tok_nextc()` function
- [ ] Can explain the tokenizer design to someone else
- [ ] Understand the trade-offs between mini-cpython and CPython

---

**Ready for Phase 2?** Move on to the parser, where we'll build Abstract Syntax Trees from token streams!

**Need more practice?** Try the exercises in [ADR-001](../adrs/ADR-001-tokenizer-design.md) or extend the tokenizer with new features.

---

_Checkpoint created: 2025-01-16 (Phase 1.1)_
