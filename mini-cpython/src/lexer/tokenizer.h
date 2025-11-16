#ifndef TOKENIZER_H
#define TOKENIZER_H

#include <stddef.h>

/* Token types for mini-cpython lexer */
typedef enum {
    /* Literals */
    TOKEN_INTEGER,        // 123, 456, 0, etc.

    /* Operators */
    TOKEN_PLUS,           // +
    TOKEN_MINUS,          // -
    TOKEN_STAR,           // *
    TOKEN_SLASH,          // /
    TOKEN_LPAREN,         // (
    TOKEN_RPAREN,         // )

    /* Special */
    TOKEN_EOF,            // End of file
    TOKEN_ERROR           // Lexical error
} TokenType;

/* Token structure - represents a lexeme with metadata */
typedef struct {
    TokenType type;       // What kind of token is this?
    char* lexeme;         // The actual text (owned by this token)
    int line;             // Line number (1-indexed)
    int column;           // Column number (1-indexed)
} Token;

/* Lexer state */
typedef struct {
    const char* source;   // Pointer to source code (not owned)
    const char* start;    // Start of current lexeme
    const char* current;  // Current character being examined
    int line;             // Current line number (1-indexed)
    int column;           // Current column number (1-indexed)
    int start_column;     // Column where current token started
} Lexer;

/* Public API */

/**
 * Initialize a lexer with source code.
 *
 * @param lexer Lexer to initialize
 * @param source Source code (must remain valid for lexer's lifetime)
 */
void lexer_init(Lexer* lexer, const char* source);

/**
 * Get the next token from the source.
 * Returns TOKEN_EOF when source is exhausted.
 * Caller is responsible for freeing token.lexeme.
 *
 * @param lexer Lexer instance
 * @return Next token
 */
Token lexer_next_token(Lexer* lexer);

/**
 * Free memory associated with a token.
 *
 * @param token Token to free
 */
void token_free(Token* token);

/**
 * Get string representation of token type (for debugging).
 *
 * @param type Token type
 * @return String name of token type
 */
const char* token_type_to_string(TokenType type);

#endif /* TOKENIZER_H */
