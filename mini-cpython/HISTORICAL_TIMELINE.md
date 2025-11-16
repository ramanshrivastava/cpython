# Historical Timeline: Mini-CPython ↔ Python Evolution

> **How our implementation maps to 30+ years of Python history**

## 📅 Overview

This document connects each commit in mini-cpython to the historical development of Python, helping you understand **when** and **why** features were added to the language.

## 🗺️ Timeline Visualization

```
1991 ─────── 1997 ──── 2000 ───── 2005 ──── 2008 ──── 2016 ──── 2020 ──── 2025
│            │         │          │         │         │         │         │
Python 0.9   1.5       2.0        2.5       3.0       3.6       3.9       3.13
│            │         │          │         │         │         │         │
Tokenizer    Bytecode  GC,        AST      Py3K      Wordcode  PEG       JIT
             VM        Unicode    design   redesign  format    parser    compiler
```

## 📊 Commit-to-History Mapping

### Phase 1: Tokenizer (1991-2001)

| Commit | Feature | Python Version | Year | Historical Context | Key People | PEP/Commit |
|--------|---------|----------------|------|-------------------|------------|------------|
| **1.1** | Basic integer & operator tokens | Python 0.9.0 | Feb 1991 | Guido's first implementation, influenced by ABC language | Guido van Rossum | [First commit](https://github.com/python/cpython/commit/85a5fbbdfea617f6cc8fae82c9e8c1e2d6e5f9b0) |
| **1.2** | String literals & identifiers | Python 0.9.1 | Apr 1991 | Added escape sequences, string prefixes | Guido van Rossum | Early tokenizer evolution |
| **1.3** | Indentation-based syntax | Python 0.9.0 | Feb 1991 | Revolutionary design from ABC language (1980s) | ABC team → Guido | [ABC influence](https://homepages.cwi.nl/~steven/abc/) |
| **1.4** | Comments & error recovery | Python 1.5.2 | 1999 | Better error messages, line/column tracking | Guido, community | Improved diagnostics |

**Historical Notes:**
- **1991**: Guido releases Python 0.9.0 on alt.sources newsgroup
- **ABC Influence**: Indentation syntax came from ABC language at CWI
- **Design Philosophy**: "There should be one obvious way to do it"

**CPython References:**
- Original tokenizer: Simple C implementation (~500 lines)
- Modern tokenizer: `/home/user/cpython/Parser/lexer/lexer.c` (~2000 lines)
- Evolution: Added Unicode, F-strings, better error recovery

---

### Phase 2: Parser (1991-2020)

| Commit | Feature | Python Version | Year | Historical Context | Key People | PEP/Commit |
|--------|---------|----------------|------|-------------------|------------|------------|
| **2.1** | AST node definitions | Python 2.5 | Sep 2006 | AST replaced old parse tree | Martin v. Löwis, Jeremy Hylton | [PEP 339](https://peps.python.org/pep-0339/) |
| **2.2** | Expression parser (precedence) | Python 1.0 | Jan 1994 | Pratt parsing for operator precedence | Guido (based on Pratt 1973) | [Pratt paper](http://www.oilshell.org/blog/2016/11/01.html) |
| **2.3** | Statement parser | Python 0.9.0 | Feb 1991 | Simple statement grammar | Guido van Rossum | Original design |
| **2.4** | Control flow (if/while/for) | Python 0.9.0 | Feb 1991 | Indentation-based blocks | Guido (ABC influence) | Initial release |
| **2.5** | Function definitions | Python 0.9.0 | Feb 1991 | First-class functions | Guido (Lisp influence) | Functional programming roots |

**Historical Notes:**
- **Before 2005**: Used parse tree → bytecode directly
- **PEP 339 (2005)**: Introduced AST as intermediate representation
  - **Rationale**: Easier optimization, better error messages, tool support
  - **Impact**: Allowed PyPy, ast module, better IDE support
- **Python 3.9 (2020)**: Switched from LL(1) to PEG parser
  - **Why**: More flexible grammar, better error messages
  - **Our choice**: Stick with recursive descent (simpler to learn)

**CPython References:**
- Old parser: `Parser/parser.c` (LL(1), pre-3.9)
- Modern parser: `Parser/pegen.c` (PEG, 3.9+)
- AST: `Python/ast.c` (since 2.5)

---

### Phase 3: Compiler (1994-2016)

| Commit | Feature | Python Version | Year | Historical Context | Key People | PEP/Commit |
|--------|---------|----------------|------|-------------------|------------|------------|
| **3.1** | Symbol table & scope analysis | Python 2.1 | Apr 2001 | Nested scopes introduced | Jeremy Hylton | [PEP 227](https://peps.python.org/pep-0227/) |
| **3.2** | Bytecode instruction set | Python 3.6 | Dec 2016 | Wordcode format (16-bit) | Demur Rumed, Serhiy Storchaka | [PEP 509](https://peps.python.org/pep-0509/) |
| **3.3** | Expression compilation | Python 1.5 | Dec 1997 | Stack-based bytecode | Guido, Jeremy Hylton | VM redesign |
| **3.4** | Control flow & jumps | Python 1.5 | Dec 1997 | CFG-based compilation | Guido | Code generation rewrite |

**Historical Notes:**
- **Python 1.5 (1997)**: Major compiler rewrite
  - Stack-based bytecode VM
  - Separate compilation step
  - Foundation for modern Python
- **PEP 227 (2001)**: Nested scopes
  - Required symbol table analysis
  - Enabled closures
  - Fixed lambda scoping issues
- **PEP 509 (2016)**: Wordcode format
  - Changed from 1-3 bytes/instruction to 2 bytes (word)
  - **Before**: `LOAD_FAST 5` = `0x7C 0x05` (2 bytes)
  - **After**: `LOAD_FAST 5` = `0x7C00 0x0500` (4 bytes but aligned)
  - **Benefit**: Simpler dispatch, better cache performance

**CPython References:**
- Symbol table: `Python/symtable.c` (~7000 lines)
- Compiler: `Python/compile.c` (~6000 lines)
- Bytecode: `Include/opcode.h` (instruction definitions)

---

### Phase 4: Virtual Machine (1994-2022)

| Commit | Feature | Python Version | Year | Historical Context | Key People | PEP/Commit |
|--------|---------|----------------|------|-------------------|------------|------------|
| **4.1** | Stack machine & arithmetic | Python 1.0 | Jan 1994 | Stack-based VM design | Guido van Rossum | Original VM |
| **4.2** | Variables & namespaces | Python 1.5 | Dec 1997 | Dict-based namespaces | Guido | Namespace design |
| **4.3** | Control flow execution | Python 2.3 | Jul 2003 | Computed goto dispatch | Skip Montanaro | [GCC extension](https://gcc.gnu.org/onlinedocs/gcc/Labels-as-Values.html) |
| **4.4** | Function calls & frames | Python 1.5 | Dec 1997 | Frame object design | Guido, Jeremy Hylton | Call stack implementation |

**Historical Notes:**
- **Stack vs Register**: Why Python chose stack-based
  - **Stack-based**: Simple, portable, small bytecode
  - **Register-based**: Faster (e.g., Lua), but more complex
  - Python prioritized simplicity and portability
- **Computed Goto (2003)**: 15-20% speedup
  - Uses GCC extension (labels as values)
  - Replaced switch statement
  - Controversial: Non-standard C
- **Python 3.11 (2022)**: Adaptive interpreter
  - Specialized instructions for hot paths
  - ~25% faster on average
  - We skip this (too complex for learning)

**CPython References:**
- VM core: `Python/ceval.c` (~5000 lines)
- Frame object: `Objects/frameobject.c`
- Eval loop: `ceval.c:1500-4000` (main interpreter loop)

---

### Phase 5: Object System (1991-2001)

| Commit | Feature | Python Version | Year | Historical Context | Key People | PEP/Commit |
|--------|---------|----------------|------|-------------------|------------|------------|
| **5.1** | Base object & type system | Python 2.2 | Dec 2001 | Type/class unification | Guido van Rossum | [PEP 252](https://peps.python.org/pep-0252/), [PEP 253](https://peps.python.org/pep-0253/) |
| **5.2** | Integer & string objects | Python 3.0 | Dec 2008 | Int/long unification, Unicode strings | Guido, community | [PEP 237](https://peps.python.org/pep-0237/), [PEP 3100](https://peps.python.org/pep-3100/) |
| **5.3** | List & dict objects | Python 1.0 | Jan 1994 | Core data structures | Guido van Rossum | Original implementation |

**Historical Notes:**
- **Python 2.2 (2001)**: Biggest change in Python's history
  - **Before**: Types (int, str) ≠ Classes (user-defined)
  - **After**: Everything is an object, types are classes
  - **Impact**: Enabled inheritance from built-in types
  - **New-style classes**: `class C(object):` vs old `class C:`
- **Python 3.0 (2008)**: Major cleanups
  - `int`/`long` unification (no more `L` suffix)
  - All strings are Unicode
  - `dict.keys()` returns views, not lists
- **Dict implementation**: Open addressing with random probing
  - Initially: Simple chaining (~1991)
  - Python 3.3: Compact dict (Raymond Hettinger)
  - Python 3.6: Insertion-ordered dict
  - Python 3.7: Ordered dict guaranteed by spec

**CPython References:**
- Object base: `Objects/object.c`
- Type system: `Objects/typeobject.c` (~8000 lines!)
- Integers: `Objects/longobject.c` (arbitrary precision)
- Strings: `Objects/unicodeobject.c` (~15000 lines)
- Dicts: `Objects/dictobject.c` (~5000 lines)

---

### Phase 6: Runtime (1991-2000)

| Commit | Feature | Python Version | Year | Historical Context | Key People | PEP/Commit |
|--------|---------|----------------|------|-------------------|------------|------------|
| **6.1** | Memory management (ref counting) | Python 0.9.0 | Feb 1991 | Reference counting GC | Guido van Rossum | Original design |
| **6.2** | REPL implementation | Python 0.9.0 | Feb 1991 | Interactive mode | Guido (ABC influence) | Interactive shell |
| **6.3** | Error handling & traceback | Python 1.5 | Dec 1997 | Exception objects | Guido, Barry Warsaw | Modern exception design |

**Historical Notes:**
- **Reference Counting (1991)**: Simple but has limitations
  - **Pro**: Immediate cleanup, deterministic
  - **Con**: Can't handle cycles (`a → b → a`)
- **Cycle GC (Python 2.0, 2000)**: Generational GC added
  - Finds and breaks reference cycles
  - Based on mark-and-sweep
  - Optional: Can be disabled
  - [PEP 255](https://peps.python.org/pep-0255/)
- **REPL Design**: Influenced by ABC and Lisp
  - Read-Eval-Print-Loop
  - Multi-line statement handling
  - History and completion (readline)
- **Exceptions**: Exception classes (not strings!)
  - **Old Python**: `raise "error"` (string exceptions)
  - **Modern**: `raise ValueError("error")` (class instances)

**CPython References:**
- Memory: `Objects/obmalloc.c` (memory allocator)
- GC: `Modules/gcmodule.c` (cycle detector)
- REPL: `Python/pythonrun.c`
- Exceptions: `Python/errors.c`

---

## 🎓 Key Milestones in Python History

### Python 0.9.0 (Feb 1991)
**The Genesis**
- Released to alt.sources newsgroup
- 200+ posts, initial community feedback
- Features: classes, functions, exceptions, modules
- Influenced by: ABC, Modula-3, C
- **Our commits**: 1.1, 1.3, 2.3, 2.4, 2.5, 5.3, 6.1, 6.2

### Python 1.0 (Jan 1994)
**First Official Release**
- Lambda, map, filter, reduce (functional programming)
- **Our commits**: 2.2

### Python 1.5 (Dec 1997)
**Major Rewrite**
- New compiler and VM
- Stack-based bytecode
- Re-engineered for speed
- **Our commits**: 3.3, 3.4, 4.1, 4.4

### Python 2.0 (Oct 2000)
**Community-Driven Development**
- Garbage collection (cycle detection)
- List comprehensions
- Unicode support
- **Influence**: Open development model

### Python 2.1 (Apr 2001)
**Nested Scopes**
- [PEP 227](https://peps.python.org/pep-0227/) - Statically nested scopes
- Closures work correctly
- **Our commits**: 3.1

### Python 2.2 (Dec 2001)
**Type/Class Unification**
- [PEP 252](https://peps.python.org/pep-0252/), [PEP 253](https://peps.python.org/pep-0253/)
- New-style classes
- Descriptors, properties
- **Our commits**: 5.1

### Python 2.5 (Sep 2006)
**AST Introduction**
- [PEP 339](https://peps.python.org/pep-0339/) - Design of the Compiler AST
- Better optimization potential
- Enabled tools (ast module)
- **Our commits**: 2.1

### Python 3.0 (Dec 2008)
**Breaking Changes for a Better Future**
- Unicode by default
- Print function, not statement
- Int/long unification
- **Our commits**: 5.2

### Python 3.6 (Dec 2016)
**Performance Improvements**
- [PEP 509](https://peps.python.org/pep-0509/) - Wordcode format
- F-strings
- Ordered dicts (implementation detail)
- **Our commits**: 3.2

### Python 3.9 (Oct 2020)
**PEG Parser**
- [PEP 617](https://peps.python.org/pep-0617/) - New PEG parser
- Replaces LL(1) parser
- More flexible grammar

### Python 3.11 (Oct 2022)
**Faster CPython**
- Adaptive interpreter
- Specialized instructions
- 10-60% faster
- **Note**: We don't implement this (too complex)

### Python 3.13 (Oct 2024)
**JIT Compiler (Experimental)**
- [PEP 744](https://peps.python.org/pep-0744/) - JIT compilation
- Experimental tier-2 optimizer
- **Note**: Beyond our scope

---

## 🔍 Why These Dates Matter for Learning

Understanding **when** features were added helps you understand **why**:

1. **Early Design (1991-1994)**: Core philosophy
   - Simplicity over performance
   - Readability counts
   - Batteries included

2. **Growth Period (1994-2000)**: Adding features
   - Community requests
   - Real-world usage
   - Performance improvements

3. **Maturity (2000-2008)**: Fixing design issues
   - Type/class unification
   - Unicode everywhere
   - Better scoping

4. **Modern Era (2008-present)**: Optimization & tooling
   - Performance focus
   - Better error messages
   - Type hints, async

## 📚 Further Reading

### Python History
- [History of Python (Guido's blog)](http://python-history.blogspot.com/)
- [The Making of Python (IEEE)](https://ieeexplore.ieee.org/document/5582068)
- [Python Success Stories](https://www.python.org/about/success/)

### Key PEPs
- [PEP 0](https://peps.python.org/pep-0000/) - Index of all PEPs
- [PEP 1](https://peps.python.org/pep-0001/) - PEP purpose and guidelines
- [PEP 20](https://peps.python.org/pep-0020/) - The Zen of Python

### Influential People
- **Guido van Rossum**: Creator, BDFL (1991-2018)
- **Jeremy Hylton**: Compiler expert
- **Tim Peters**: Timsort, Zen of Python
- **Raymond Hettinger**: Data structures, itertools
- **Larry Hastings**: Argument clinic
- **Brett Cannon**: Import system, dev guide
- **Łukasz Langa**: CPython release manager

---

**Use this timeline to understand the evolution of Python and contextualize your learning journey!**

_Last updated: 2025-01-16_
