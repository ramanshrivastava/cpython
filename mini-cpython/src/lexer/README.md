# Phase 1: Lexer (Tokenizer)

## Overview

The lexer (lexical analyzer / tokenizer) is the first phase of the interpreter pipeline. It converts raw source code (a stream of characters) into a stream of tokens.

```
Input:  "(10 + 20) * 3"
Output: [ LPAREN, INTEGER(10), PLUS, INTEGER(20), RPAREN, STAR, INTEGER(3), EOF ]
```

## Learning Goals

By the end of Phase 1, you will understand:
- What lexical analysis is and why it's needed
- How to implement a simple state machine
- Token types and lexeme extraction
- Position tracking for error reporting
- Character classification and lookahead

## Implementation Status

### Phase 1.1: Basic Integer & Operator Tokens ✅
**Status**: Complete
**Files**:
- `tokenizer.h` - Token and lexer definitions
- `tokenizer.c` - Implementation (~150 lines)

**Supported Tokens**:
- Integers: `0`, `42`, `12345`
- Operators: `+`, `-`, `*`, `/`
- Grouping: `(`, `)`
- Special: `EOF`, `ERROR`

**ADR**: [ADR-001](../../docs/adrs/ADR-001-tokenizer-design.md)

### Phase 1.2: Strings & Identifiers (Coming Next)
**Planned Tokens**:
- String literals: `"hello"`, `'world'`
- Identifiers: `variable`, `function_name`
- Keywords: `if`, `while`, `def`, `return`

### Phase 1.3: Indentation Tracking (Future)
**Planned Tokens**:
- `INDENT` - Indentation increase
- `DEDENT` - Indentation decrease
- `NEWLINE` - Significant newlines

### Phase 1.4: Comments & Error Recovery (Future)
**Planned Features**:
- Line comments: `# this is a comment`
- Better error messages
- Error recovery (continue after errors)

## Code Structure

```
src/lexer/
├── tokenizer.h       # Public API (Token, Lexer, functions)
└── tokenizer.c       # Implementation
    ├── Helper functions (peek, advance, is_at_end)
    ├── skip_whitespace()
    ├── scan_integer()
    └── lexer_next_token() [main entry point]
```

## How to Use

### Basic Usage

```c
#include "lexer/tokenizer.h"

const char* source = "2 + 3";
Lexer lexer;
lexer_init(&lexer, source);

Token token;
do {
    token = lexer_next_token(&lexer);
    printf("%s: %s\n", token_type_to_string(token.type), token.lexeme);
    token_free(&token);
} while (token.type != TOKEN_EOF);
```

### With Error Handling

```c
Token token = lexer_next_token(&lexer);
if (token.type == TOKEN_ERROR) {
    fprintf(stderr, "Error at line %d, col %d: %s\n",
            token.line, token.column, token.lexeme);
    token_free(&token);
    return 1;
}
```

## Testing

```bash
# Run all tokenizer tests
make test-tokenizer

# Run specific test
./build/test_tokenizer
```

## Key Design Decisions

1. **Manual State Machine**: We chose manual character scanning over regex or parser generators for educational clarity.

2. **Single-Character Lookahead**: Using `peek()` for one-character lookahead is sufficient for our current tokens.

3. **Position Tracking**: We track both line and column for helpful error messages.

4. **Memory Management**: Tokens own their lexeme strings (must be freed with `token_free()`).

5. **Error Handling**: Unknown characters produce `TOKEN_ERROR` rather than crashing.

## Comparison to CPython

| Aspect | Mini-CPython | Real CPython |
|--------|--------------|--------------|
| Lines of Code | ~150 | ~2000 |
| Unicode Support | No (ASCII only) | Yes (full UTF-8) |
| Buffered I/O | No | Yes (4KB chunks) |
| F-strings | No | Yes |
| Error Recovery | Basic | Sophisticated |

See [tokenizer-comparison.md](../../docs/comparisons/tokenizer-comparison.md) for detailed comparison.

## Common Pitfalls

### Pitfall 1: Forgetting to Free Tokens
```c
// BAD: Memory leak
Token token = lexer_next_token(&lexer);
// ... use token ...
// Oops, forgot to free!

// GOOD:
Token token = lexer_next_token(&lexer);
// ... use token ...
token_free(&token);  // Always free!
```

### Pitfall 2: Using Token After Free
```c
// BAD:
Token token = lexer_next_token(&lexer);
token_free(&token);
printf("%s\n", token.lexeme);  // Oops, use-after-free!

// GOOD:
Token token = lexer_next_token(&lexer);
printf("%s\n", token.lexeme);
token_free(&token);
```

### Pitfall 3: Not Checking TOKEN_ERROR
```c
// BAD:
Token token = lexer_next_token(&lexer);
int value = atoi(token.lexeme);  // Crash if TOKEN_ERROR!

// GOOD:
Token token = lexer_next_token(&lexer);
if (token.type == TOKEN_ERROR) {
    // Handle error
}
```

## Exercises

See [ADR-001](../../docs/adrs/ADR-001-tokenizer-design.md) for exercises:
1. Add floating-point numbers (`3.14`)
2. Add multi-character operators (`==`, `!=`)
3. Add line comments (`# ...`)

## Next Phase

After mastering the tokenizer, move to **Phase 2: Parser**, where we'll convert token streams into Abstract Syntax Trees (ASTs).

## References

- **ADR**: [ADR-001 - Tokenizer Design](../../docs/adrs/ADR-001-tokenizer-design.md)
- **Comparison**: [Tokenizer Comparison](../../docs/comparisons/tokenizer-comparison.md)
- **CPython**: `/home/user/cpython/Parser/lexer/lexer.c`
- **Tests**: `tests/unit/test_tokenizer.c`

---

**Need help?** Read the ADR for design rationale, or check the comparison doc for how CPython does it!
