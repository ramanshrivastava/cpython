# Mini-CPython Learning Guide

> **How to use this project for maximum learning**

## 🎯 Learning Philosophy

This project follows a **reasoning-based** learning approach:
1. **Understand Why** before What - Every design choice is explained
2. **Historical Context** - See how Python evolved over 30+ years
3. **Hands-On Practice** - Code, don't just read
4. **Comparative Analysis** - Learn by contrasting mini vs real CPython
5. **Active Recall** - Checkpoints test your understanding

## 🗺️ How to Navigate This Project

### For Complete Beginners

**Prerequisites:**
- Basic C programming (pointers, structs, malloc/free)
- Understanding of Python syntax
- Familiarity with command line

**Recommended Path:**
1. Read `README.md` for overview
2. Study `HISTORICAL_TIMELINE.md` to understand Python's evolution
3. For each phase:
   - Read the phase README (`src/lexer/README.md`)
   - Study the ADRs (`docs/adrs/00X-*.md`)
   - Read the code with CPython comparison
   - Complete the checkpoint exercises
   - Extend the code yourself

**Estimated Time:** 40-60 hours total (8-10 hours per phase)

### For Intermediate Learners

**Prerequisites:**
- Compiler theory basics (lexing, parsing, code generation)
- Comfortable with C
- Experience with Python internals

**Recommended Path:**
1. Skim `README.md` and `HISTORICAL_TIMELINE.md`
2. Jump to interesting phases:
   - Curious about parsing? → Phase 2
   - Want to understand bytecode? → Phase 3-4
   - Interested in object model? → Phase 5
3. Read ADRs to understand design rationale
4. Compare our code to CPython's implementation
5. Implement extensions (e.g., add generators, decorators)

**Estimated Time:** 20-30 hours

### For Advanced Learners

**Prerequisites:**
- Deep knowledge of compilers
- Familiar with CPython internals
- Want to contribute to CPython

**Recommended Path:**
1. Use this as a **CPython study guide**
2. Read ADRs for quick design summaries
3. Use comparisons to understand CPython simplifications
4. Focus on **why** CPython made different choices
5. Implement advanced features we skipped:
   - Generators (PEP 255)
   - Descriptors (PEP 252)
   - Type hints (PEP 484)

**Estimated Time:** 10-15 hours

## 📚 Learning Resources by Phase

### Phase 1: Tokenizer (Lexical Analysis)

**Core Concepts:**
- Finite state machines
- Token types and classification
- Lookahead and backtracking
- Error recovery
- Indentation sensitivity

**Before You Start:**
- Read: [Crafting Interpreters - Scanning](https://craftinginterpreters.com/scanning.html)
- Watch: [Stanford CS143 - Lexical Analysis](https://www.youtube.com/watch?v=vcnB3LLERP0)
- Study: `/home/user/cpython/Parser/lexer/lexer.c`

**Checkpoint Questions:**
1. Why does Python use separate INDENT/DEDENT tokens?
2. How does the tokenizer handle string escape sequences?
3. What's the difference between a keyword and an identifier?

**Exercise:**
Modify the tokenizer to support:
- Multiline strings (triple quotes)
- F-strings (formatted string literals)
- Octal and hexadecimal numbers

### Phase 2: Parser (Syntax Analysis)

**Core Concepts:**
- Context-free grammars
- Recursive descent parsing
- Operator precedence
- Abstract Syntax Trees (AST)
- Parse tree vs AST

**Before You Start:**
- Read: [PEP 339 - Design of the Compiler AST](https://peps.python.org/pep-0339/)
- Read: Pratt's "Top Down Operator Precedence" (1973)
- Study: `/home/user/cpython/Python/ast.c`

**Checkpoint Questions:**
1. Why use an AST instead of directly generating bytecode?
2. How does precedence climbing handle operator associativity?
3. What's the difference between a statement and an expression?

**Exercise:**
Add support for:
- List comprehensions
- Lambda functions
- Ternary operator (`x if cond else y`)

### Phase 3: Compiler (Code Generation)

**Core Concepts:**
- Symbol tables
- Scope analysis (local, global, nonlocal)
- Control flow graphs (CFG)
- Bytecode design
- Jump patching

**Before You Start:**
- Read: [PEP 227 - Statically Nested Scopes](https://peps.python.org/pep-0227/)
- Read: [PEP 509 - Add a private version to dict](https://peps.python.org/pep-0509/)
- Study: `/home/user/cpython/Python/compile.c`

**Checkpoint Questions:**
1. Why does Python need a symbol table pass before code generation?
2. How are forward jumps handled (jump target unknown during emission)?
3. What's the difference between LOAD_FAST and LOAD_NAME?

**Exercise:**
Implement optimizations:
- Constant folding (`2 + 3` → `5`)
- Dead code elimination
- Peephole optimization

### Phase 4: Virtual Machine (Execution)

**Core Concepts:**
- Stack machines vs register machines
- Call frames and execution stack
- Bytecode interpretation
- Instruction dispatch (switch vs computed goto)

**Before You Start:**
- Read: [CPython VM Internals](https://github.com/python/cpython/blob/main/InternalDocs/interpreter.md)
- Study: `/home/user/cpython/Python/ceval.c`

**Checkpoint Questions:**
1. Why did Python choose a stack-based VM over register-based?
2. How does the VM handle exceptions during execution?
3. What's the purpose of the frame object?

**Exercise:**
Implement:
- Tail call optimization
- Bytecode tracing/profiling
- JIT compilation (simple example)

### Phase 5: Object System

**Core Concepts:**
- Object model and type hierarchy
- Reference counting
- Hash tables (dict implementation)
- String interning
- Method resolution order (MRO)

**Before You Start:**
- Read: [PEP 252 - Making Types Look More Like Classes](https://peps.python.org/pep-0252/)
- Read: [PEP 253 - Subtyping Built-in Types](https://peps.python.org/pep-0253/)
- Study: `/home/user/cpython/Objects/`

**Checkpoint Questions:**
1. Why are some objects immutable (int, str) and others mutable (list, dict)?
2. How does string interning improve performance?
3. What's the relationship between type and object?

**Exercise:**
Implement:
- Custom object type (e.g., complex numbers)
- Weak references
- Garbage collection (mark-and-sweep)

### Phase 6: Runtime

**Core Concepts:**
- REPL design
- Exception propagation
- Stack traces
- Module system
- Import mechanism

**Before You Start:**
- Read: [PEP 302 - New Import Hooks](https://peps.python.org/pep-0302/)
- Study: `/home/user/cpython/Python/pythonrun.c`

**Checkpoint Questions:**
1. How does the REPL handle incomplete statements?
2. Why does Python use exceptions instead of error codes?
3. How are stack traces generated?

**Exercise:**
Implement:
- Module caching
- Import hooks
- Context managers (`with` statement)

## 🔍 How to Read Architecture Decision Records (ADRs)

Each ADR follows this structure:

```markdown
# ADR-XXX: [Title]

## Context
Why are we making this decision? What constraints exist?
👉 Read this to understand the problem space

## Decision
What did we choose to do?
👉 Read this to see our solution

## Rationale
Why this approach over alternatives?
👉 Read this to understand the trade-offs

## CPython Comparison
How does real CPython do it?
👉 Read this to see the professional implementation

## Trade-offs
What did we gain/lose?
👉 Read this to understand consequences

## Learning Outcomes
What should you understand after this?
👉 Use this as a self-check
```

**How to Study an ADR:**
1. Read "Context" and try to solve the problem yourself
2. Compare your solution to our "Decision"
3. Read "Rationale" to understand why
4. Study the CPython code referenced
5. Test yourself with "Learning Outcomes"

## 🎯 Learning Checkpoints

Each phase ends with a checkpoint containing:

### 1. Self-Assessment Quiz
Test your conceptual understanding:
```markdown
Q: Why did we choose a stack-based VM?
A: [your answer]
Reference: ADR-014
```

### 2. Code Comprehension
Explain what code does:
```c
while (stack_top > 0) {
    op = *pc++;
    // ... what happens here?
}
```

### 3. Hands-On Exercise
Extend the code with a new feature:
```
Task: Add support for 'elif' statements
Hints: Modify parser and compiler
Estimated Time: 1 hour
```

### 4. Debugging Challenge
Find and fix intentional bugs:
```
Bug: Infinite loop in tokenizer for certain inputs
Hint: Check the lookahead logic
```

### 5. Performance Analysis
Benchmark and optimize:
```bash
./tools/profiler/compare.py examples/loops.py
# Identify the bottleneck
# Compare to CPython
```

## 📊 Progress Tracking

Use this checklist to track your learning:

### Phase 1: Tokenizer
- [ ] Read ADRs 001-004
- [ ] Implement basic tokenizer
- [ ] Pass all unit tests
- [ ] Complete checkpoint quiz (80%+)
- [ ] Extend tokenizer with new feature
- [ ] Read CPython's `lexer.c` (lines 1-500)

### Phase 2: Parser
- [ ] Read ADRs 005-009
- [ ] Implement parser and AST
- [ ] Pass all unit tests
- [ ] Complete checkpoint quiz (80%+)
- [ ] Parse a real Python file
- [ ] Read CPython's `ast.c` (lines 1-1000)

### Phase 3: Compiler
- [ ] Read ADRs 010-013
- [ ] Implement bytecode compiler
- [ ] Pass all unit tests
- [ ] Complete checkpoint quiz (80%+)
- [ ] Disassemble bytecode by hand
- [ ] Read CPython's `compile.c` (lines 1-1000)

### Phase 4: Virtual Machine
- [ ] Read ADRs 014-017
- [ ] Implement stack-based VM
- [ ] Pass all unit tests
- [ ] Complete checkpoint quiz (80%+)
- [ ] Trace execution step-by-step
- [ ] Read CPython's `ceval.c` (lines 1-2000)

### Phase 5: Object System
- [ ] Read ADRs 018-020
- [ ] Implement object model
- [ ] Pass all unit tests
- [ ] Complete checkpoint quiz (80%+)
- [ ] Create custom object type
- [ ] Read CPython's `object.c` and type implementations

### Phase 6: Runtime
- [ ] Read ADRs 021-023
- [ ] Implement REPL and runtime
- [ ] Pass all unit tests
- [ ] Complete checkpoint quiz (80%+)
- [ ] Run a real Python program
- [ ] Celebrate! 🎉

## 🛠️ Using the Learning Tools

### Bytecode Visualizer

```bash
# Show source → bytecode transformation
./tools/visualizer/show_bytecode.py examples/fibonacci.py

# Output:
# Source:
#   def fib(n):
#       if n <= 1:
#           return n
#       return fib(n-1) + fib(n-2)
#
# Bytecode:
#   0: LOAD_FAST      n
#   2: LOAD_CONST     1
#   4: COMPARE_LE
#   6: POP_JUMP_IF_FALSE  12
#   ...
```

### Interactive Debugger

```bash
# Step through execution
./tools/debugger/step.py examples/factorial.py

# Commands:
#   n - next instruction
#   s - show stack
#   f - show frame
#   b - set breakpoint
#   c - continue
```

### Performance Profiler

```bash
# Compare performance
./tools/profiler/compare.py examples/loops.py

# Output:
# mini-cpython: 125ms
# CPython:      15ms
# Bottleneck:   Instruction dispatch (no computed goto)
```

## 💡 Learning Tips

### 1. **Learn Actively, Not Passively**
- Don't just read code - modify it!
- Break things and fix them
- Ask "what if?" questions

### 2. **Use the Debugger**
- Step through execution
- Inspect stack and frames
- Understand control flow

### 3. **Compare to CPython**
- Read the referenced source files
- Understand why they're more complex
- Appreciate the optimizations

### 4. **Teach Others**
- Explain concepts to a friend
- Write blog posts about your learning
- Contribute to documentation

### 5. **Build Extensions**
- Add features we skipped
- Implement PEPs
- Optimize hot paths

## 📖 Recommended Reading Order

### Week 1: Foundations
1. `README.md` - Project overview
2. `HISTORICAL_TIMELINE.md` - Python evolution
3. Phase 1 ADRs - Tokenizer design
4. Implement Phase 1

### Week 2: Parsing
1. PEP 339 - AST design
2. Pratt's paper on precedence parsing
3. Phase 2 ADRs - Parser design
4. Implement Phase 2

### Week 3: Compilation
1. PEP 227 - Nested scopes
2. PEP 509 - Wordcode
3. Phase 3 ADRs - Compiler design
4. Implement Phase 3

### Week 4: Execution
1. CPython VM internals doc
2. Phase 4 ADRs - VM design
3. Implement Phase 4
4. Benchmark and profile

### Week 5: Objects
1. PEP 252/253 - Type system
2. Phase 5 ADRs - Object design
3. Implement Phase 5
4. Create custom types

### Week 6: Integration
1. PEP 302 - Import hooks
2. Phase 6 ADRs - Runtime design
3. Implement Phase 6
4. Run real Python code!

## 🎓 Assessment Criteria

You've mastered a phase when you can:
- [ ] **Explain** the design decisions without looking at ADRs
- [ ] **Implement** a new feature in that component
- [ ] **Debug** issues in the code
- [ ] **Compare** to CPython's approach
- [ ] **Optimize** the performance bottlenecks
- [ ] **Teach** the concepts to someone else

## 🚀 Beyond Mini-CPython

After completing this project, you'll be ready to:
- **Contribute to CPython** - You understand the codebase!
- **Build Your Own Language** - Apply these principles
- **Optimize Python Code** - Understand what's happening under the hood
- **Read Academic Papers** - You have the foundation
- **Explore Advanced Topics** - JIT compilation, GC algorithms, etc.

## 🔗 Additional Resources

### Books
- "Crafting Interpreters" by Robert Nystrom
- "Engineering a Compiler" by Cooper & Torczon
- "The Dragon Book" by Aho, Sethi, Ullman

### Online Resources
- [CPython Internals Book](https://realpython.com/products/cpython-internals-book/)
- [Python Developer's Guide](https://devguide.python.org/)
- [PEP Index](https://peps.python.org/)

### Videos
- [James Bennett - A Bit about Bytes](https://www.youtube.com/watch?v=0IEf-DcTLKc)
- [Allison Kaptur - Bytes in the Machine](https://www.youtube.com/watch?v=HVUTjQzESeo)

---

**Questions? Stuck on something?**
- Check the ADRs for design rationale
- Read the CPython comparison docs
- Study the checkpoint solutions
- Experiment with the debugger

**Happy Learning!** 🎓🐍
