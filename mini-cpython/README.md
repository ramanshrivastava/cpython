# Mini-CPython: A Learning-Focused Python Interpreter

> **Learn how Python works by building a simplified interpreter from scratch**

## 🎯 Project Vision

This project implements a **mini version of CPython** (500-1000 lines per component vs 10,000+ in real CPython) to teach interpreter design through hands-on implementation. Every commit is a learning milestone with historical context and design rationale.

## 🏗️ What You'll Build

A complete (simplified) Python interpreter with:
- **Tokenizer**: Lexical analysis (identifiers, numbers, strings, operators)
- **Parser**: Recursive descent parser producing an Abstract Syntax Tree
- **Compiler**: Bytecode compiler with symbol table
- **Virtual Machine**: Stack-based bytecode interpreter
- **Object System**: Basic Python objects (int, str, list, dict, function)
- **Runtime**: REPL, file execution, error handling

## 📚 Learning Approach

### 1. **Reasoning-Based**
Each commit includes an Architecture Decision Record (ADR) explaining:
- Why this design?
- What alternatives exist?
- What trade-offs were made?
- How does real CPython do it?

### 2. **Historically-Grounded**
Map our implementation to Python's evolution:
- Commit 1.1 → Python 0.9.0 (1991) - First tokenizer
- Commit 3.2 → Python 3.6 (2016) - Wordcode format
- See `HISTORICAL_TIMELINE.md` for complete mapping

### 3. **Hands-On Learning**
- Checkpoints with comprehension quizzes
- Coding exercises to extend features
- Debugging challenges
- CPython code reading guides

## 🗺️ Project Structure

```
mini-cpython/
├── docs/
│   ├── adrs/              # Architecture Decision Records
│   ├── comparisons/       # Mini vs Real CPython analysis
│   ├── checkpoints/       # Learning checkpoints per phase
│   └── references/        # PEPs, papers, CPython links
├── src/
│   ├── lexer/            # Phase 1: Tokenization
│   ├── parser/           # Phase 2: Parsing & AST
│   ├── compiler/         # Phase 3: Bytecode compilation
│   ├── vm/               # Phase 4: Virtual machine
│   ├── objects/          # Phase 5: Object system
│   └── runtime/          # Phase 6: REPL & integration
├── tests/                # Unit, integration, benchmarks
├── examples/             # Python programs to run
└── tools/                # Visualizer, debugger, profiler
```

## 🚀 Quick Start

### Prerequisites
- C compiler (GCC/Clang)
- Make
- Basic understanding of C programming

### Build & Run

```bash
# Clone and navigate
cd mini-cpython

# Build the interpreter
make

# Run the REPL
./mini-python

# Execute a file
./mini-python examples/fibonacci.py

# Run tests
make test

# Visualize bytecode
./tools/visualizer/show_bytecode.py examples/loops.py
```

## 📖 Learning Path

### Phase 1: Tokenizer (~4 commits, 500 lines)
**Learn**: Lexical analysis, state machines, token types
- [ ] Commit 1.1: Basic integer & operator tokens
- [ ] Commit 1.2: String literals & identifiers
- [ ] Commit 1.3: Indentation-based syntax
- [ ] Commit 1.4: Comments & error handling
- [ ] **Checkpoint**: Implement a Python lexer that tokenizes itself

### Phase 2: Parser (~5 commits, 1200 lines)
**Learn**: Parsing techniques, AST design, grammar rules
- [ ] Commit 2.1: AST node definitions
- [ ] Commit 2.2: Expression parser (precedence climbing)
- [ ] Commit 2.3: Statement parser
- [ ] Commit 2.4: Control flow (if/while/for)
- [ ] Commit 2.5: Function definitions
- [ ] **Checkpoint**: Parse a function and visualize its AST

### Phase 3: Compiler (~4 commits, 1500 lines)
**Learn**: Code generation, symbol tables, bytecode design
- [ ] Commit 3.1: Symbol table & scope analysis
- [ ] Commit 3.2: Bytecode instruction set
- [ ] Commit 3.3: Expression compilation
- [ ] Commit 3.4: Control flow & jumps
- [ ] **Checkpoint**: Disassemble bytecode, execute by hand

### Phase 4: Virtual Machine (~4 commits, 1800 lines)
**Learn**: Stack machines, execution models, calling conventions
- [ ] Commit 4.1: Stack machine & arithmetic
- [ ] Commit 4.2: Variables & namespaces
- [ ] Commit 4.3: Control flow execution
- [ ] Commit 4.4: Function calls & frames
- [ ] **Checkpoint**: Implement tail call optimization

### Phase 5: Object System (~3 commits, 1000 lines)
**Learn**: Object models, type systems, memory layout
- [ ] Commit 5.1: Base object & type system
- [ ] Commit 5.2: Integers & strings
- [ ] Commit 5.3: Lists & dictionaries
- [ ] **Checkpoint**: Implement your own object type

### Phase 6: Runtime (~3 commits, 800 lines)
**Learn**: Memory management, REPL design, error handling
- [ ] Commit 6.1: Reference counting
- [ ] Commit 6.2: REPL implementation
- [ ] Commit 6.3: Error handling & tracebacks
- [ ] **Checkpoint**: Run a real Python program

## 📊 Comparison: Mini vs Real CPython

| Component | Mini-CPython | Real CPython | Simplifications |
|-----------|--------------|--------------|-----------------|
| **Tokenizer** | 500 lines | ~2,000 lines | No Unicode normalization, basic error recovery |
| **Parser** | 1,200 lines | ~15,000 lines | Recursive descent vs PEG, subset of syntax |
| **Compiler** | 1,500 lines | ~10,000 lines | No optimization passes, simple CFG |
| **VM** | 1,800 lines | ~5,000 lines | 30 opcodes vs 100+, no specialization |
| **Objects** | 1,000 lines | ~100,000 lines | 5 types vs 50+, simple implementations |
| **Runtime** | 800 lines | ~20,000 lines | Basic GC, no threading/GIL |
| **TOTAL** | ~6,800 lines | ~400,000+ lines | **98% smaller!** |

## 🎓 Educational Features

### Architecture Decision Records (ADRs)
Every design choice is documented:
```markdown
ADR-003: Why Indentation-Based Syntax?
- Context: Python uses whitespace for blocks
- Decision: Track INDENT/DEDENT tokens with a stack
- CPython: Parser/lexer.c:600-800
- History: Influenced by ABC language (1980s)
```

### Historical Timeline
See how each commit maps to Python's evolution:
```
Commit 1.1 (1991) → Python 0.9.0 - Guido's first tokenizer
Commit 2.1 (2005) → PEP 339 - AST design accepted
Commit 3.2 (2016) → PEP 509 - Wordcode optimization
```

### Interactive Tools
- **Bytecode Visualizer**: See source → AST → bytecode → execution
- **Step Debugger**: Walk through VM execution frame-by-frame
- **Performance Profiler**: Compare mini-cpython vs CPython

## 🔗 References

### CPython Source
- `/home/user/cpython/Parser/lexer/lexer.c` - Tokenizer
- `/home/user/cpython/Python/ast.c` - AST construction
- `/home/user/cpython/Python/compile.c` - Bytecode compiler
- `/home/user/cpython/Python/ceval.c` - Virtual machine

### Python Enhancement Proposals (PEPs)
- [PEP 339](https://peps.python.org/pep-0339/) - Design of the Compiler AST
- [PEP 509](https://peps.python.org/pep-0509/) - Wordcode format
- [PEP 227](https://peps.python.org/pep-0227/) - Nested scopes
- See `docs/references/peps-referenced.md` for complete list

### Academic Papers
- Pratt, V. (1973) - "Top Down Operator Precedence"
- Aho, Sethi, Ullman (1986) - "Compilers: Principles, Techniques, and Tools"

## 🤝 Contributing

This is a learning project! To contribute:
1. Each commit must include an ADR
2. Update the historical timeline
3. Add tests and examples
4. Create a checkpoint quiz
5. Document CPython comparisons

## 📝 License

MIT License - See LICENSE file

## 🙏 Acknowledgments

- **Guido van Rossum** - For creating Python
- **CPython Core Developers** - For the reference implementation
- **Python Community** - For excellent documentation and PEPs

---

**Ready to learn?** Start with `LEARNING_GUIDE.md` then dive into Phase 1!

---

**Project Statistics:**
- Total Commits: ~23 (across 6 phases)
- Total Lines: ~6,800
- Learning Time: 40-60 hours
- Concepts Covered: 50+ core CS topics
- CPython Files Referenced: 30+
- PEPs Referenced: 15+
