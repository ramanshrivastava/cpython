# Python's Object System: The Complete Picture

## The Chicken-and-Egg Problem

You asked the PERFECT question: "If everything is an object in Python, where does the first object come from?"

This is a classic **bootstrapping problem**. Here's how CPython solves it:

---

## 1. The Foundation: PyObject Structure

**Every Python object starts with this C structure** (`Include/object.h:127-149`):

```c
struct _object {
    union {
        uint32_t ob_refcnt;      // Reference count for garbage collection
        uint16_t ob_flags;       // Object flags
        uint16_t ob_overflow;    // Overflow bits
    };
    PyTypeObject *ob_type;       // Pointer to the object's type
};

typedef struct _object PyObject;
```

**Key insight**: An object is just:
1. **Reference counting metadata** (how many references point to it)
2. **A pointer to its type** (`ob_type`)

That's it! Everything else is defined by the **type**.

---

## 2. The Two Most Important Types

Look at `Objects/object.c:2440-2444`:

```c
static PyTypeObject* static_types[] = {
    // The two most important base types: must be initialized first
    // and deallocated last.
    &PyBaseObject_Type,    // The 'object' base class
    &PyType_Type,          // The 'type' metaclass

    // Then 70+ other types: list, dict, int, str, float, etc...
};
```

### `PyBaseObject_Type` - The "object" class

From `Objects/typeobject.c:8274-8303`:

```c
PyTypeObject PyBaseObject_Type = {
    PyVarObject_HEAD_INIT(&PyType_Type, 0)  // Its type is 'type'!
    "object",                                // tp_name
    sizeof(PyObject),                        // tp_basicsize
    0,                                       // tp_itemsize
    object_dealloc,                          // tp_dealloc
    // ... methods like __init__, __repr__, __str__, __hash__ ...
};
```

**This is the base of ALL Python objects!**

### `PyType_Type` - The "type" metaclass

From `Objects/typeobject.c:7010-7049`:

```c
PyTypeObject PyType_Type = {
    PyVarObject_HEAD_INIT(&PyType_Type, 0)  // Its type is ITSELF!
    "type",                                  // tp_name
    sizeof(PyHeapTypeObject),                // tp_basicsize
    sizeof(PyMemberDef),                     // tp_itemsize
    type_dealloc,                            // tp_dealloc
    // ... methods for creating and managing types ...
};
```

**Notice the magic**: `PyType_Type`'s type is **itself**! This is how the bootstrap works.

---

## 3. The Bootstrap Sequence

Here's what happens when you run `python`:

### Step 1: Static Initialization (Compile Time)

The C compiler creates these objects as **static data** in the binary:

```c
// PyType_Type is its own type
PyVarObject_HEAD_INIT(&PyType_Type, 0)
```

These aren't allocated on the heap - they're **compiled into the executable**!

### Step 2: Runtime Initialization

From `Python/pylifecycle.c`, here's the initialization flow:

```
Py_Initialize()
  └─> pyinit_core()
      └─> pycore_interp_init()
          ├─> pycore_init_types()                    [Line 911]
          │   └─> _PyTypes_InitTypes()               [Objects/object.c:2571]
          │       └─> For each type in static_types[]:
          │           └─> _PyStaticType_InitBuiltin()
          │               └─> type_ready()           [The magic happens here!]
          │                   ├─> Set up type dictionary
          │                   ├─> Establish base type inheritance
          │                   ├─> Build MRO (Method Resolution Order)
          │                   └─> Inherit methods from base types
          ├─> _PyLong_InitTypes()
          ├─> _PyUnicode_InitTypes()
          └─> _PyFloat_InitTypes()
```

**Critical sequence**:
1. `PyBaseObject_Type` (object) is initialized FIRST
2. `PyType_Type` (type) is initialized SECOND
3. Then all other 70+ builtin types can be initialized

---

## 4. What Happens When You Create an Object?

### In Python:
```python
class MyClass:
    pass

obj = MyClass()  # What happens here?
```

### In CPython (simplified):

**Step 1: Allocate Memory** (`Objects/object.c:551-559`)

```c
PyObject *_PyObject_New(PyTypeObject *tp)
{
    // Allocate memory based on the type's size
    PyObject *op = (PyObject *) PyObject_Malloc(_PyObject_SIZE(tp));
    if (op == NULL) {
        return PyErr_NoMemory();
    }
    // Initialize the object
    _PyObject_Init(op, tp);
    return op;
}
```

**Step 2: Initialize the Object** (`Include/internal/pycore_object.h:507-514`)

```c
static inline void _PyObject_Init(PyObject *op, PyTypeObject *typeobj)
{
    assert(op != NULL);
    Py_SET_TYPE(op, typeobj);           // Set ob_type pointer
    _Py_INCREF_TYPE(typeobj);           // Increment type's refcount
    _Py_NewReference(op);               // Set object's refcount to 1
}
```

**What just happened:**
1. Allocated a chunk of memory the size of `PyObject` + any extra data
2. Set the `ob_type` field to point to the type object
3. Set the `ob_refcnt` to 1 (one reference exists)

That's it! The object is "alive" in memory.

---

## 5. Memory Layout Example

```
Memory Address    Content
──────────────────────────────────────────────
0x1000           ┌─────────────────────┐
                 │  ob_refcnt = 1      │ ─┐
0x1008           ├─────────────────────┤  │ PyObject header
                 │  ob_type ───────────┼──┼─────> Points to PyLong_Type
0x1010           ├─────────────────────┤ ─┘
                 │  ob_digit[0] = 42   │ ─── Long-specific data
0x1018           └─────────────────────┘

This represents: x = 42
```

**Every Python object has this structure:**
- First 16 bytes: `PyObject` header (refcount + type pointer)
- Remaining bytes: Type-specific data (for `int`, it's the digits)

---

## 6. Why is it Called an "Object"?

The term "object" in Python refers to the **object-oriented programming** concept:
- Everything has **identity** (memory address)
- Everything has **type** (class)
- Everything has **value** (data)

In Python: `id(obj)`, `type(obj)`, and the object's data.

The name `PyBaseObject_Type` represents the base `object` class in Python.

---

## 7. How to Leverage This in Your Python Code

### Understanding Type Relationships

```python
# Everything is an object
>>> type(42)
<class 'int'>

>>> type(int)
<class 'type'>

>>> type(type)
<class 'type'>  # type is its own type!

# The object base
>>> int.__bases__
(<class 'object'>,)

>>> object.__bases__
()  # object has no base!

>>> type.__bases__
(<class 'object'>,)  # type inherits from object
```

### Custom Metaclasses (Advanced)

```python
class Meta(type):
    """Custom metaclass - controls class creation"""
    def __new__(mcs, name, bases, namespace):
        print(f"Creating class: {name}")
        # Add custom behavior to all classes using this metaclass
        namespace['created_by'] = 'Meta'
        return super().__new__(mcs, name, bases, namespace)

class MyClass(metaclass=Meta):
    pass

# Output: Creating class: MyClass

>>> MyClass.created_by
'Meta'
```

### Understanding `__new__` vs `__init__`

```python
class Singleton:
    _instance = None

    def __new__(cls):
        """Controls object CREATION (like _PyObject_New)"""
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    def __init__(self):
        """Controls object INITIALIZATION (like PyObject_Init)"""
        print("Initializing")

s1 = Singleton()  # Creates and initializes
s2 = Singleton()  # Returns same instance, initializes again

>>> s1 is s2
True
```

### Introspection

```python
import sys

# See the actual reference count
>>> x = 42
>>> sys.getrefcount(x)  # Usually higher due to integer caching
4297

# See object size (including PyObject header)
>>> sys.getsizeof(42)
28  # 16 bytes header + 12 bytes for digit storage

# See object identity (memory address)
>>> id(x)
140234567890123

# Inspect the type
>>> x.__class__
<class 'int'>

>>> x.__class__.__bases__
(<class 'object'>,)
```

### Custom Types with `__slots__` (Memory Optimization)

```python
# Without __slots__ (uses dictionary for attributes)
class WithoutSlots:
    def __init__(self, x, y):
        self.x = x
        self.y = y

# With __slots__ (uses fixed array, like C struct)
class WithSlots:
    __slots__ = ('x', 'y')  # Pre-allocate space
    def __init__(self, x, y):
        self.x = x
        self.y = y

import sys
>>> sys.getsizeof(WithoutSlots(1, 2))
48  # PyObject + dict pointer + dict overhead

>>> sys.getsizeof(WithSlots(1, 2))
32  # PyObject + 2 pointers (x, y)
```

---

## 8. The Complete Picture

```
┌─────────────────────────────────────────────────────┐
│  CPython Interpreter Starts                         │
└─────────────────────────────────────────────────────┘
                      ↓
┌─────────────────────────────────────────────────────┐
│  Static types compiled in binary:                   │
│  - PyType_Type (type is its own type)              │
│  - PyBaseObject_Type (base of everything)          │
└─────────────────────────────────────────────────────┘
                      ↓
┌─────────────────────────────────────────────────────┐
│  type_ready() initializes type system:              │
│  - Builds inheritance chains                        │
│  - Sets up method resolution order (MRO)           │
│  - Creates type dictionaries                        │
└─────────────────────────────────────────────────────┘
                      ↓
┌─────────────────────────────────────────────────────┐
│  Initialize 70+ builtin types:                      │
│  int, str, list, dict, tuple, etc.                 │
└─────────────────────────────────────────────────────┘
                      ↓
┌─────────────────────────────────────────────────────┐
│  Python interpreter ready!                          │
│  When you create objects:                           │
│  1. _PyObject_New() allocates memory               │
│  2. _PyObject_Init() sets type + refcount          │
│  3. Type's __init__() initializes data             │
└─────────────────────────────────────────────────────┘
```

---

## Key Takeaways

1. **Everything is an object** = Everything has a `PyObject` header (refcount + type pointer)

2. **The first objects** = Statically compiled into the CPython binary, initialized at startup

3. **Type and object** = The two fundamental types that bootstrap everything else

4. **Object creation** = Allocate memory → Set type pointer → Set refcount → Initialize data

5. **Leverage it** by:
   - Using metaclasses to control class creation
   - Understanding `__new__` for object creation
   - Using `__slots__` for memory efficiency
   - Introspecting with `type()`, `id()`, `sys.getsizeof()`

---

## Quick Reference: Key Source Files

| File | Purpose |
|------|---------|
| `Include/object.h:127` | `PyObject` structure definition |
| `Objects/typeobject.c:8274` | `PyBaseObject_Type` (object) |
| `Objects/typeobject.c:7010` | `PyType_Type` (type) |
| `Objects/object.c:551` | `_PyObject_New()` - create objects |
| `Include/internal/pycore_object.h:507` | `_PyObject_Init()` - initialize objects |
| `Python/pylifecycle.c:911` | `pycore_init_types()` - bootstrap |
| `Objects/object.c:2440` | `static_types[]` - all 70+ builtin types |

---

The beauty of Python's design: **A few simple C structures** + **clever bootstrapping** = **A complete, elegant object system!**
