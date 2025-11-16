#include "tokenizer.h"
#include <stdlib.h>
#include <string.h>
#include <ctype.h>
#include <stdio.h>

/* Helper: Check if we're at the end of source */
static int is_at_end(Lexer* lexer) {
    return *lexer->current == '\0';
}

/* Helper: Peek at current character without consuming */
static char peek(Lexer* lexer) {
    return *lexer->current;
}

/* Helper: Consume and return current character */
static char advance(Lexer* lexer) {
    if (is_at_end(lexer)) {
        return '\0';
    }

    char c = *lexer->current++;
    lexer->column++;
    return c;
}

/* Helper: Skip whitespace (spaces, tabs, newlines) */
static void skip_whitespace(Lexer* lexer) {
    for (;;) {
        char c = peek(lexer);
        switch (c) {
            case ' ':
            case '\t':
            case '\r':
                advance(lexer);
                break;
            case '\n':
                lexer->line++;
                lexer->column = 0;  /* Will be incremented to 1 by advance() */
                advance(lexer);
                break;
            default:
                return;
        }
    }
}

/* Helper: Create a token from current lexeme */
static Token make_token(Lexer* lexer, TokenType type) {
    Token token;
    token.type = type;
    token.line = lexer->line;
    token.column = lexer->start_column;

    /* Copy the lexeme */
    size_t length = lexer->current - lexer->start;
    token.lexeme = (char*)malloc(length + 1);
    if (token.lexeme != NULL) {
        memcpy(token.lexeme, lexer->start, length);
        token.lexeme[length] = '\0';
    }

    return token;
}

/* Helper: Create an error token with a message */
static Token error_token(Lexer* lexer, const char* message) {
    Token token;
    token.type = TOKEN_ERROR;
    token.line = lexer->line;
    token.column = lexer->column;
    token.lexeme = (char*)malloc(strlen(message) + 1);
    if (token.lexeme != NULL) {
        strcpy(token.lexeme, message);
    }
    return token;
}

/* Scan an integer literal */
static Token scan_integer(Lexer* lexer) {
    /* Consume all consecutive digits */
    while (isdigit(peek(lexer))) {
        advance(lexer);
    }

    return make_token(lexer, TOKEN_INTEGER);
}

/* Public API Implementation */

void lexer_init(Lexer* lexer, const char* source) {
    lexer->source = source;
    lexer->start = source;
    lexer->current = source;
    lexer->line = 1;
    lexer->column = 1;
    lexer->start_column = 1;
}

Token lexer_next_token(Lexer* lexer) {
    /* Skip whitespace before each token */
    skip_whitespace(lexer);

    /* Mark the start of the next token */
    lexer->start = lexer->current;
    lexer->start_column = lexer->column;

    /* Check for end of file */
    if (is_at_end(lexer)) {
        return make_token(lexer, TOKEN_EOF);
    }

    /* Consume one character and decide what to do */
    char c = advance(lexer);

    /* Check for integer literals */
    if (isdigit(c)) {
        return scan_integer(lexer);
    }

    /* Check for single-character tokens */
    switch (c) {
        case '+': return make_token(lexer, TOKEN_PLUS);
        case '-': return make_token(lexer, TOKEN_MINUS);
        case '*': return make_token(lexer, TOKEN_STAR);
        case '/': return make_token(lexer, TOKEN_SLASH);
        case '(': return make_token(lexer, TOKEN_LPAREN);
        case ')': return make_token(lexer, TOKEN_RPAREN);
    }

    /* Unknown character - create an error token */
    char error_msg[64];
    snprintf(error_msg, sizeof(error_msg), "Unexpected character: '%c'", c);
    return error_token(lexer, error_msg);
}

void token_free(Token* token) {
    if (token != NULL && token->lexeme != NULL) {
        free(token->lexeme);
        token->lexeme = NULL;
    }
}

const char* token_type_to_string(TokenType type) {
    switch (type) {
        case TOKEN_INTEGER:  return "INTEGER";
        case TOKEN_PLUS:     return "PLUS";
        case TOKEN_MINUS:    return "MINUS";
        case TOKEN_STAR:     return "STAR";
        case TOKEN_SLASH:    return "SLASH";
        case TOKEN_LPAREN:   return "LPAREN";
        case TOKEN_RPAREN:   return "RPAREN";
        case TOKEN_EOF:      return "EOF";
        case TOKEN_ERROR:    return "ERROR";
        default:             return "UNKNOWN";
    }
}
