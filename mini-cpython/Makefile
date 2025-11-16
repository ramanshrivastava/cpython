# Mini-CPython Makefile
# Simple build system for our learning interpreter

CC = gcc
CFLAGS = -Wall -Wextra -std=c99 -g -O0
INCLUDE = -Isrc

# Directories
SRC_DIR = src
TEST_DIR = tests/unit
BUILD_DIR = build

# Source files
LEXER_SRCS = $(SRC_DIR)/lexer/tokenizer.c
TEST_TOKENIZER = $(TEST_DIR)/test_tokenizer.c

# Output binaries
TEST_TOKENIZER_BIN = $(BUILD_DIR)/test_tokenizer

.PHONY: all clean test test-tokenizer

all: $(BUILD_DIR) test

# Create build directory
$(BUILD_DIR):
	mkdir -p $(BUILD_DIR)

# Build tokenizer tests
$(TEST_TOKENIZER_BIN): $(LEXER_SRCS) $(TEST_TOKENIZER) | $(BUILD_DIR)
	$(CC) $(CFLAGS) $(INCLUDE) $(LEXER_SRCS) $(TEST_TOKENIZER) -o $@

# Run all tests
test: test-tokenizer

# Run tokenizer tests
test-tokenizer: $(TEST_TOKENIZER_BIN)
	@echo "Running tokenizer tests..."
	@./$(TEST_TOKENIZER_BIN)

# Clean build artifacts
clean:
	rm -rf $(BUILD_DIR)

# Help target
help:
	@echo "Mini-CPython Build System"
	@echo "========================="
	@echo ""
	@echo "Targets:"
	@echo "  all           - Build everything (default)"
	@echo "  test          - Run all tests"
	@echo "  test-tokenizer - Run tokenizer tests only"
	@echo "  clean         - Remove build artifacts"
	@echo "  help          - Show this help message"
	@echo ""
	@echo "Example:"
	@echo "  make test     # Build and run all tests"
