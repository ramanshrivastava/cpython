#include "../../src/lexer/tokenizer.h"
#include <stdio.h>
#include <string.h>
#include <assert.h>

/* Test counter */
static int tests_run = 0;
static int tests_passed = 0;

/* Helper: Print test result */
static void test_result(const char* test_name, int passed) {
    tests_run++;
    if (passed) {
        tests_passed++;
        printf("[PASS] %s\n", test_name);
    } else {
        printf("[FAIL] %s\n", test_name);
    }
}

/* Test: Single integer token */
void test_single_integer() {
    Lexer lexer;
    lexer_init(&lexer, "42");

    Token token = lexer_next_token(&lexer);
    int passed = (token.type == TOKEN_INTEGER &&
                  strcmp(token.lexeme, "42") == 0 &&
                  token.line == 1 &&
                  token.column == 1);
    token_free(&token);

    token = lexer_next_token(&lexer);
    passed = passed && (token.type == TOKEN_EOF);
    token_free(&token);

    test_result("test_single_integer", passed);
}

/* Test: Multiple integer tokens */
void test_multiple_integers() {
    Lexer lexer;
    lexer_init(&lexer, "123 456 789");

    Token token1 = lexer_next_token(&lexer);
    Token token2 = lexer_next_token(&lexer);
    Token token3 = lexer_next_token(&lexer);
    Token token_eof = lexer_next_token(&lexer);

    int passed = (token1.type == TOKEN_INTEGER && strcmp(token1.lexeme, "123") == 0 &&
                  token2.type == TOKEN_INTEGER && strcmp(token2.lexeme, "456") == 0 &&
                  token3.type == TOKEN_INTEGER && strcmp(token3.lexeme, "789") == 0 &&
                  token_eof.type == TOKEN_EOF);

    token_free(&token1);
    token_free(&token2);
    token_free(&token3);
    token_free(&token_eof);

    test_result("test_multiple_integers", passed);
}

/* Test: Arithmetic operators */
void test_operators() {
    Lexer lexer;
    lexer_init(&lexer, "+ - * /");

    Token plus = lexer_next_token(&lexer);
    Token minus = lexer_next_token(&lexer);
    Token star = lexer_next_token(&lexer);
    Token slash = lexer_next_token(&lexer);

    int passed = (plus.type == TOKEN_PLUS &&
                  minus.type == TOKEN_MINUS &&
                  star.type == TOKEN_STAR &&
                  slash.type == TOKEN_SLASH);

    token_free(&plus);
    token_free(&minus);
    token_free(&star);
    token_free(&slash);

    test_result("test_operators", passed);
}

/* Test: Parentheses */
void test_parentheses() {
    Lexer lexer;
    lexer_init(&lexer, "( )");

    Token lparen = lexer_next_token(&lexer);
    Token rparen = lexer_next_token(&lexer);

    int passed = (lparen.type == TOKEN_LPAREN &&
                  rparen.type == TOKEN_RPAREN);

    token_free(&lparen);
    token_free(&rparen);

    test_result("test_parentheses", passed);
}

/* Test: Simple expression */
void test_simple_expression() {
    Lexer lexer;
    lexer_init(&lexer, "2 + 3");

    Token tokens[5];
    for (int i = 0; i < 4; i++) {
        tokens[i] = lexer_next_token(&lexer);
    }

    int passed = (tokens[0].type == TOKEN_INTEGER && strcmp(tokens[0].lexeme, "2") == 0 &&
                  tokens[1].type == TOKEN_PLUS &&
                  tokens[2].type == TOKEN_INTEGER && strcmp(tokens[2].lexeme, "3") == 0 &&
                  tokens[3].type == TOKEN_EOF);

    for (int i = 0; i < 4; i++) {
        token_free(&tokens[i]);
    }

    test_result("test_simple_expression", passed);
}

/* Test: Complex expression with parentheses */
void test_complex_expression() {
    Lexer lexer;
    lexer_init(&lexer, "(10 + 20) * 3");

    TokenType expected[] = {
        TOKEN_LPAREN, TOKEN_INTEGER, TOKEN_PLUS, TOKEN_INTEGER,
        TOKEN_RPAREN, TOKEN_STAR, TOKEN_INTEGER, TOKEN_EOF
    };
    int num_tokens = sizeof(expected) / sizeof(expected[0]);

    int passed = 1;
    for (int i = 0; i < num_tokens; i++) {
        Token token = lexer_next_token(&lexer);
        if (token.type != expected[i]) {
            passed = 0;
        }
        token_free(&token);
    }

    test_result("test_complex_expression", passed);
}

/* Test: Whitespace handling (spaces, tabs, newlines) */
void test_whitespace_handling() {
    Lexer lexer;
    lexer_init(&lexer, "  1  \t\t  +  \n  2  ");

    Token token1 = lexer_next_token(&lexer);
    Token token2 = lexer_next_token(&lexer);
    Token token3 = lexer_next_token(&lexer);

    int passed = (token1.type == TOKEN_INTEGER && strcmp(token1.lexeme, "1") == 0 &&
                  token2.type == TOKEN_PLUS &&
                  token3.type == TOKEN_INTEGER && strcmp(token3.lexeme, "2") == 0 &&
                  token3.line == 2);  /* Should be on line 2 */

    token_free(&token1);
    token_free(&token2);
    token_free(&token3);

    test_result("test_whitespace_handling", passed);
}

/* Test: Line and column tracking */
void test_position_tracking() {
    Lexer lexer;
    lexer_init(&lexer, "1 + 2\n3 * 4");

    Token tokens[8];
    for (int i = 0; i < 8; i++) {
        tokens[i] = lexer_next_token(&lexer);
    }

    /* Check line numbers */
    int passed = (tokens[0].line == 1 && /* 1 */
                  tokens[1].line == 1 && /* + */
                  tokens[2].line == 1 && /* 2 */
                  tokens[3].line == 2 && /* 3 */
                  tokens[4].line == 2 && /* * */
                  tokens[5].line == 2);  /* 4 */

    for (int i = 0; i < 8; i++) {
        token_free(&tokens[i]);
    }

    test_result("test_position_tracking", passed);
}

/* Test: Zero as integer */
void test_zero() {
    Lexer lexer;
    lexer_init(&lexer, "0");

    Token token = lexer_next_token(&lexer);
    int passed = (token.type == TOKEN_INTEGER && strcmp(token.lexeme, "0") == 0);
    token_free(&token);

    test_result("test_zero", passed);
}

/* Test: Large numbers */
void test_large_numbers() {
    Lexer lexer;
    lexer_init(&lexer, "123456789");

    Token token = lexer_next_token(&lexer);
    int passed = (token.type == TOKEN_INTEGER && strcmp(token.lexeme, "123456789") == 0);
    token_free(&token);

    test_result("test_large_numbers", passed);
}

/* Test: Unknown character produces error */
void test_error_token() {
    Lexer lexer;
    lexer_init(&lexer, "@");

    Token token = lexer_next_token(&lexer);
    int passed = (token.type == TOKEN_ERROR);
    token_free(&token);

    test_result("test_error_token", passed);
}

/* Test: Empty input */
void test_empty_input() {
    Lexer lexer;
    lexer_init(&lexer, "");

    Token token = lexer_next_token(&lexer);
    int passed = (token.type == TOKEN_EOF);
    token_free(&token);

    test_result("test_empty_input", passed);
}

/* Test: Only whitespace */
void test_only_whitespace() {
    Lexer lexer;
    lexer_init(&lexer, "   \t\n  ");

    Token token = lexer_next_token(&lexer);
    int passed = (token.type == TOKEN_EOF);
    token_free(&token);

    test_result("test_only_whitespace", passed);
}

int main() {
    printf("Running Tokenizer Tests\n");
    printf("=======================\n\n");

    /* Run all tests */
    test_single_integer();
    test_multiple_integers();
    test_operators();
    test_parentheses();
    test_simple_expression();
    test_complex_expression();
    test_whitespace_handling();
    test_position_tracking();
    test_zero();
    test_large_numbers();
    test_error_token();
    test_empty_input();
    test_only_whitespace();

    /* Print summary */
    printf("\n=======================\n");
    printf("Tests run: %d\n", tests_run);
    printf("Tests passed: %d\n", tests_passed);
    printf("Tests failed: %d\n", tests_run - tests_passed);

    if (tests_passed == tests_run) {
        printf("\n✓ All tests passed!\n");
        return 0;
    } else {
        printf("\n✗ Some tests failed.\n");
        return 1;
    }
}
