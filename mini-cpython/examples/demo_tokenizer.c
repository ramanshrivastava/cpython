/*
 * Demo: Tokenizer in Action
 *
 * This program demonstrates how the tokenizer converts source code
 * into a stream of tokens.
 */

#include "../src/lexer/tokenizer.h"
#include <stdio.h>

int main() {
    const char* source = "(10 + 20) * 3 - 5";

    printf("Mini-CPython Tokenizer Demo\n");
    printf("============================\n\n");
    printf("Source code: %s\n\n", source);
    printf("Tokens:\n");
    printf("-------\n");

    Lexer lexer;
    lexer_init(&lexer, source);

    Token token;
    do {
        token = lexer_next_token(&lexer);

        printf("%-10s  %-15s  (Line %d, Column %d)\n",
               token_type_to_string(token.type),
               token.lexeme ? token.lexeme : "",
               token.line,
               token.column);

        if (token.type == TOKEN_ERROR) {
            printf("\nError: %s\n", token.lexeme);
            token_free(&token);
            break;
        }

        token_free(&token);
    } while (token.type != TOKEN_EOF);

    printf("\n");
    return 0;
}
