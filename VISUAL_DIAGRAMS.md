# Visual Diagrams: Python Object System

## Diagram 1: The Bootstrap Paradox - SOLVED!

```
The Chicken-and-Egg Problem:
═══════════════════════════════════════════════════════════════

Question: If everything is an object, and objects need types,
          and types are objects... where does it start?

Answer: Static compilation!

┌─────────────────────────────────────────────────────────────┐
│ COMPILE TIME (C compiler creates these in binary)           │
├─────────────────────────────────────────────────────────────┤
│                                                              │
│  PyType_Type:                PyBaseObject_Type:             │
│  ┌─────────────────┐         ┌─────────────────┐           │
│  │ ob_refcnt: ∞    │         │ ob_refcnt: ∞    │           │
│  ├─────────────────┤         ├─────────────────┤           │
│  │ ob_type: ───────┼─┐       │ ob_type: ───────┼───┐       │
│  ├─────────────────┤ │       ├─────────────────┤   │       │
│  │ tp_name:"type"  │ │       │ tp_name:"object"│   │       │
│  │ tp_base: ───────┼─┼──┐    │ tp_base: NULL   │   │       │
│  │ tp_new: ...     │ │  │    │ tp_new: ...     │   │       │
│  │ tp_init: ...    │ │  │    │ tp_init: ...    │   │       │
│  └─────────────────┘ │  │    └─────────────────┘   │       │
│         ▲            │  │                           │       │
│         └────────────┘  └───────────────────────────┘       │
│       type is its         type inherits from object         │
│       own type!                                              │
└─────────────────────────────────────────────────────────────┘
                              ↓
┌─────────────────────────────────────────────────────────────┐
│ RUNTIME (Python initialization)                             │
├─────────────────────────────────────────────────────────────┤
│                                                              │
│  Py_Initialize()                                            │
│    └─> pycore_init_types()                                 │
│         └─> type_ready(&PyType_Type)      ← Initialize!    │
│         └─> type_ready(&PyBaseObject_Type) ← Initialize!   │
│                                                              │
│  Now the type system is bootstrapped!                       │
│  All other types can be created...                          │
└─────────────────────────────────────────────────────────────┘
```

## Diagram 2: Memory Layout of a Python Object

```
Every Python Object in Memory:
═══════════════════════════════════════════════════════════════

Example: x = 42

┌──────────────────────────────────────────┐
│ Variable 'x' (just a pointer)            │
│ Points to address: 0x7f8e9c0012a0        │
└─────────────┬────────────────────────────┘
              │
              ▼
┌─────────────────────────────────────────────────┐
│ Memory at 0x7f8e9c0012a0                        │
├─────────────────────────────────────────────────┤
│                                                  │
│  PyObject Header (all objects have this):       │
│  ┌────────────────────────────────────────┐    │
│  │ Offset 0x00: ob_refcnt = 2             │    │ ← Reference count
│  │              (2 references exist)       │    │
│  ├────────────────────────────────────────┤    │
│  │ Offset 0x08: ob_type = 0x8a5f20        │    │ ← Pointer to PyLong_Type
│  │              (points to type object)    │    │
│  └────────────────────────────────────────┘    │
│                      │                          │
│  PyVarObject Extension:                         │
│  ┌────────────────────────────────────────┐    │
│  │ Offset 0x10: ob_size = 1               │    │ ← Number of 'digits'
│  └────────────────────────────────────────┘    │
│                                                  │
│  PyLongObject Data:                             │
│  ┌────────────────────────────────────────┐    │
│  │ Offset 0x18: ob_digit[0] = 42          │    │ ← The actual value!
│  └────────────────────────────────────────┘    │
│                                                  │
│  Total size: 28 bytes                           │
└─────────────────────────────────────────────────┘
              │
              │ ob_type points to...
              ▼
┌─────────────────────────────────────────────────┐
│ PyLong_Type (the 'int' type object)             │
├─────────────────────────────────────────────────┤
│  tp_name = "int"                                │
│  tp_basicsize = 28                              │
│  tp_itemsize = 4                                │
│  tp_repr = long_to_decimal_string               │
│  tp_hash = long_hash                            │
│  tp_add = long_add                              │
│  tp_str = long_to_decimal_string                │
│  ... (all the int methods)                      │
└─────────────────────────────────────────────────┘

Key Points:
  - Every object: refcount + type pointer + data
  - The type pointer determines behavior
  - Same structure for ALL Python objects!
```

## Diagram 3: Object Creation Flow

```
Creating an Object: x = MyClass(42)
═══════════════════════════════════════════════════════════════

Python Code:
  class MyClass:
      def __init__(self, value):
          self.value = value

  x = MyClass(42)

CPython Execution:
┌────────────────────────────────────────────────────────────┐
│ Step 1: Find the type object                               │
├────────────────────────────────────────────────────────────┤
│  PyTypeObject *type = /* MyClass's type object */;         │
│                                                             │
│  This was created when the class statement ran!            │
└────────────────────────────────────────────────────────────┘
                          ↓
┌────────────────────────────────────────────────────────────┐
│ Step 2: Call type->tp_new (the __new__ method)             │
├────────────────────────────────────────────────────────────┤
│  ┌──────────────────────────────────────┐                 │
│  │ PyObject *obj = type->tp_alloc(...)  │                 │
│  │   └─> Calls PyObject_Malloc()        │                 │
│  │       └─> Allocates heap memory      │                 │
│  └──────────────────────────────────────┘                 │
│                                                             │
│  Memory allocated:                                         │
│  ┌─────────────────────┐                                  │
│  │ ???  (uninitialized) │                                  │
│  │ ???  (uninitialized) │                                  │
│  │ ???  (uninitialized) │                                  │
│  └─────────────────────┘                                  │
└────────────────────────────────────────────────────────────┘
                          ↓
┌────────────────────────────────────────────────────────────┐
│ Step 3: Initialize PyObject header                         │
├────────────────────────────────────────────────────────────┤
│  ┌──────────────────────────────────────┐                 │
│  │ _PyObject_Init(obj, type)            │                 │
│  │   ├─> Py_SET_TYPE(obj, type)         │                 │
│  │   └─> obj->ob_refcnt = 1             │                 │
│  └──────────────────────────────────────┘                 │
│                                                             │
│  Memory now:                                               │
│  ┌─────────────────────┐                                  │
│  │ ob_refcnt = 1       │  ✓ Initialized                   │
│  ├─────────────────────┤                                  │
│  │ ob_type → MyClass   │  ✓ Initialized                   │
│  ├─────────────────────┤                                  │
│  │ ???  (uninitialized) │  ← Instance data                 │
│  └─────────────────────┘                                  │
└────────────────────────────────────────────────────────────┘
                          ↓
┌────────────────────────────────────────────────────────────┐
│ Step 4: Call type->tp_init (the __init__ method)           │
├────────────────────────────────────────────────────────────┤
│  ┌──────────────────────────────────────┐                 │
│  │ type->tp_init(obj, args, kwargs)     │                 │
│  │   └─> MyClass.__init__(obj, 42)      │                 │
│  │       └─> obj.value = 42              │                 │
│  └──────────────────────────────────────┘                 │
│                                                             │
│  Memory now:                                               │
│  ┌─────────────────────┐                                  │
│  │ ob_refcnt = 1       │  ✓                               │
│  ├─────────────────────┤                                  │
│  │ ob_type → MyClass   │  ✓                               │
│  ├─────────────────────┤                                  │
│  │ __dict__:           │  ✓                               │
│  │   {"value": 42}     │  ← Initialized!                  │
│  └─────────────────────┘                                  │
└────────────────────────────────────────────────────────────┘
                          ↓
┌────────────────────────────────────────────────────────────┐
│ Step 5: Return object and assign to variable              │
├────────────────────────────────────────────────────────────┤
│  x = obj  ← Variable 'x' now points to the object         │
│                                                             │
│  Object is LIVE in memory!                                 │
└────────────────────────────────────────────────────────────┘

Timeline:
  __new__  : Allocate memory (birth)
  _PyObject_Init: Set type & refcount (identity)
  __init__ : Initialize data (personality)
```

## Diagram 4: Type System Hierarchy

```
Python Type Hierarchy:
═══════════════════════════════════════════════════════════════

Everything inherits from 'object', everything is instance of 'type':

                    ┌─────────────────┐
                    │  type           │ ← The metaclass
                    │  (PyType_Type)  │ ← type's type is itself!
                    └────────┬────────┘
                             │ isinstance
                   ┌─────────┴─────────────┬───────────────┐
                   │                       │               │
            ┌──────▼──────┐        ┌──────▼──────┐  ┌────▼─────┐
            │  object     │        │    int      │  │   str    │
            │(PyBaseObj)  │◄───────┤ (PyLong)    │  │(PyUnicode│
            └─────────────┘inherit └─────────────┘  └──────────┘
                   ▲
                   │ inherit
       ┌───────────┼───────────┬───────────┐
       │           │           │           │
  ┌────▼────┐ ┌───▼────┐ ┌────▼────┐ ┌───▼────┐
  │  list   │ │  dict  │ │  tuple  │ │  ...   │
  │(PyList) │ │(PyDict)│ │(PyTuple)│ │        │
  └─────────┘ └────────┘ └─────────┘ └────────┘

Relationships:
  ─────────► : "is instance of" (ob_type points to)
  ◄────────  : "inherits from" (tp_base points to)

Every object:
  ├─ isinstance of → some type
  └─ inherits from → object (eventually)

Every type:
  ├─ isinstance of → type
  └─ inherits from → object

Special case - type:
  ├─ isinstance of → type (itself!)
  └─ inherits from → object
```

## Diagram 5: Reference Counting

```
Reference Counting in Action:
═══════════════════════════════════════════════════════════════

Step 1: Create object
  x = [1, 2, 3]

  Memory:
  ┌──────────────────┐
  │ ob_refcnt = 1    │ ← One reference (x)
  ├──────────────────┤
  │ ob_type → list   │
  ├──────────────────┤
  │ items: [1, 2, 3] │
  └──────────────────┘
         ▲
         │
     x ──┘

Step 2: Create another reference
  y = x

  Memory:
  ┌──────────────────┐
  │ ob_refcnt = 2    │ ← Two references (x, y)
  ├──────────────────┤
  │ ob_type → list   │
  ├──────────────────┤
  │ items: [1, 2, 3] │
  └──────────────────┘
         ▲
      ┌──┴──┐
      │     │
    x─┘     └─y

Step 3: Add to container
  z = {'data': x}

  Memory:
  ┌──────────────────┐
  │ ob_refcnt = 3    │ ← Three references (x, y, z['data'])
  ├──────────────────┤
  │ ob_type → list   │
  ├──────────────────┤
  │ items: [1, 2, 3] │
  └──────────────────┘
         ▲
      ┌──┼──┐
      │  │  │
    x─┘  │  └─y
         │
    z['data']

Step 4: Delete a reference
  del x

  Memory:
  ┌──────────────────┐
  │ ob_refcnt = 2    │ ← Two references (y, z['data'])
  ├──────────────────┤
  │ ob_type → list   │
  ├──────────────────┤
  │ items: [1, 2, 3] │
  └──────────────────┘
         ▲
         ├──┐
         │  │
         │  └─y
         │
    z['data']

Step 5: Delete all references
  del y
  del z

  Memory:
  ┌──────────────────┐
  │ ob_refcnt = 0    │ ← Zero references! DEALLOCATE!
  ├──────────────────┤
  │ ob_type → list   │
  ├──────────────────┤  CPython calls:
  │ items: [1, 2, 3] │  list_dealloc(obj)
  └──────────────────┘    └─> Frees memory
       (deleted)
```

## Diagram 6: Method Resolution Order (MRO)

```
Method Resolution Order (MRO):
═══════════════════════════════════════════════════════════════

The Diamond Problem:

        A
       / \
      B   C
       \ /
        D

Code:
  class A:
      def method(self): return "A"

  class B(A):
      def method(self): return "B"

  class C(A):
      def method(self): return "C"

  class D(B, C):
      pass

Question: D().method() returns what?

Answer: "B" (leftmost depth-first, then parent)

MRO Calculation:
┌─────────────────────────────────────────┐
│ D.__mro__ = (D, B, C, A, object)       │
│                                         │
│ Linearization (C3 algorithm):          │
│   1. Start with D                      │
│   2. Add B (first parent)              │
│   3. Add C (second parent)             │
│   4. Add A (B and C's parent)          │
│   5. Add object (base of everything)   │
└─────────────────────────────────────────┘

Method Lookup:
  D().method()
    └─> Search D.__dict__ for "method" → Not found
        └─> Search B.__dict__ for "method" → FOUND! Return "B"
            └─> (C, A, object not searched)

Visualization:
  D().method() call:

  Search order: D → B → C → A → object
                    ↑
                  Found!
                  Return B.method()
```

## Diagram 7: Complete Object System Map

```
CPython Object System - Complete Map:
═══════════════════════════════════════════════════════════════

SOURCE FILES:
┌────────────────────────────────────────────────────────────┐
│ Include/object.h              → PyObject definition        │
│ Include/cpython/object.h      → PyTypeObject definition    │
│ Objects/object.c              → Object creation/init       │
│ Objects/typeobject.c          → Type system impl           │
│ Python/pylifecycle.c          → Interpreter startup        │
│ Objects/obmalloc.c            → Memory allocator           │
└────────────────────────────────────────────────────────────┘
                          ↓
FUNDAMENTAL STRUCTURES:
┌────────────────────────────────────────────────────────────┐
│ PyObject:                 PyTypeObject:                    │
│ ┌──────────────────┐      ┌─────────────────────────────┐ │
│ │ ob_refcnt        │      │ PyVarObject_HEAD            │ │
│ │ ob_type ────────────────┤ tp_name: "typename"         │ │
│ └──────────────────┘      │ tp_basicsize: N bytes       │ │
│                           │ tp_new: allocation func     │ │
│                           │ tp_init: init func          │ │
│                           │ tp_dealloc: cleanup func    │ │
│                           │ tp_methods: method table    │ │
│                           │ tp_members: member table    │ │
│                           │ ... (50+ more fields)       │ │
│                           └─────────────────────────────┘ │
└────────────────────────────────────────────────────────────┘
                          ↓
BOOTSTRAP SEQUENCE:
┌────────────────────────────────────────────────────────────┐
│ 1. C Compiler: Creates static PyType_Type & PyBaseObject   │
│ 2. Py_Initialize(): Starts Python                          │
│ 3. pycore_init_types(): Bootstraps type system            │
│ 4. type_ready(): Initializes each type                     │
│ 5. All types ready: Python can create objects!             │
└────────────────────────────────────────────────────────────┘
                          ↓
OBJECT LIFECYCLE:
┌────────────────────────────────────────────────────────────┐
│ Birth:    _PyObject_New() allocates memory                 │
│ Identity: _PyObject_Init() sets type & refcount           │
│ Life:     Reference counting tracks usage                  │
│ Death:    Refcount = 0 → tp_dealloc() frees memory        │
└────────────────────────────────────────────────────────────┘
                          ↓
PYTHON LEVEL:
┌────────────────────────────────────────────────────────────┐
│ class MyClass:           ← Creates PyTypeObject            │
│     def __init__(self):  ← Sets tp_init                    │
│         pass                                                │
│                                                             │
│ obj = MyClass()          ← Calls tp_new then tp_init       │
│ del obj                  ← Decrements refcount             │
└────────────────────────────────────────────────────────────┘

EVERYTHING CONNECTS:
  Python code → C API → Memory allocation → PyObject → Type system
                                                  ↓
                                    Back to Python objects!
```

---

## Summary: The Beauty of Python's Design

**A few simple concepts:**
1. Everything is a `PyObject` (refcount + type pointer)
2. Types are objects (`PyTypeObject`)
3. Types define behavior (method tables)
4. Bootstrap via static compilation
5. Reference counting manages memory

**Creates a powerful system:**
- Dynamic typing
- Introspection
- Metaclasses
- Multiple inheritance
- Garbage collection
- Everything is an object!

**All from ~200 lines of core C structures!**
