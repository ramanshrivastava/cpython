#!/usr/bin/env python3
"""
Python Object System Examples
Demonstrates the concepts from PYTHON_OBJECT_SYSTEM_EXPLAINED.md
"""

import sys
import gc


def section(title):
    """Print a section header"""
    print(f"\n{'=' * 60}")
    print(f"  {title}")
    print('=' * 60)


# ============================================================================
# 1. Everything is an Object
# ============================================================================
section("1. Everything is an Object")

print("Type of integer:", type(42))
print("Type of string:", type("hello"))
print("Type of function:", type(lambda x: x))
print("Type of class:", type(int))
print("Type of type:", type(type))
print("\nEven type is an object!")


# ============================================================================
# 2. The Type Hierarchy
# ============================================================================
section("2. The Type Hierarchy - Bootstrap")

print("type's type:", type(type))           # type
print("type's base:", type.__bases__)       # (object,)
print("\nobject's type:", type(object))     # type
print("object's base:", object.__bases__)   # ()  <- No base!

print("\nThe cycle:")
print("  type -> isinstance of -> type (itself!)")
print("  type -> inherits from -> object")
print("  object -> isinstance of -> type")


# ============================================================================
# 3. Object Memory Layout
# ============================================================================
section("3. Object Memory Layout")

x = 42
y = "hello"
z = [1, 2, 3]

print(f"Integer {x}:")
print(f"  id (memory address): {id(x):#x}")
print(f"  size (bytes): {sys.getsizeof(x)}")
print(f"  refcount: {sys.getrefcount(x) - 1}")  # -1 for the getrefcount call

print(f"\nString '{y}':")
print(f"  id: {id(y):#x}")
print(f"  size: {sys.getsizeof(y)} bytes")
print(f"  refcount: {sys.getrefcount(y) - 1}")

print(f"\nList {z}:")
print(f"  id: {id(z):#x}")
print(f"  size: {sys.getsizeof(z)} bytes")
print(f"  refcount: {sys.getrefcount(z) - 1}")


# ============================================================================
# 4. Reference Counting in Action
# ============================================================================
section("4. Reference Counting in Action")

class MyClass:
    pass

obj = MyClass()
print(f"Initial refcount: {sys.getrefcount(obj) - 1}")

# Create more references
ref1 = obj
print(f"After ref1 = obj: {sys.getrefcount(obj) - 1}")

ref2 = obj
print(f"After ref2 = obj: {sys.getrefcount(obj) - 1}")

# Delete references
del ref1
print(f"After del ref1: {sys.getrefcount(obj) - 1}")

del ref2
print(f"After del ref2: {sys.getrefcount(obj) - 1}")


# ============================================================================
# 5. Understanding __new__ and __init__
# ============================================================================
section("5. Object Creation: __new__ vs __init__")

class VerboseClass:
    """Shows the two-phase object creation"""

    def __new__(cls, *args, **kwargs):
        """Phase 1: Allocate memory (like _PyObject_New in C)"""
        print(f"  __new__ called: Allocating memory for {cls.__name__}")
        instance = super().__new__(cls)
        print(f"  __new__ created object at {id(instance):#x}")
        return instance

    def __init__(self, name):
        """Phase 2: Initialize object (like PyObject_Init in C)"""
        print(f"  __init__ called: Initializing object")
        self.name = name
        print(f"  __init__ set name='{self.name}'")

print("Creating VerboseClass('example'):")
obj = VerboseClass('example')
print(f"Final object: {obj} with name={obj.name}")


# ============================================================================
# 6. Singleton Pattern (Controlling __new__)
# ============================================================================
section("6. Singleton Pattern - Controlling Object Creation")

class Singleton:
    """Only one instance ever exists"""
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            print("  Creating first (and only) instance")
            cls._instance = super().__new__(cls)
        else:
            print("  Returning existing instance")
        return cls._instance

s1 = Singleton()
s2 = Singleton()
s3 = Singleton()

print(f"s1 is s2: {s1 is s2}")
print(f"s2 is s3: {s2 is s3}")
print(f"All point to: {id(s1):#x}")


# ============================================================================
# 7. Metaclasses - Controlling Class Creation
# ============================================================================
section("7. Metaclasses - The Type of Types")

class DebugMeta(type):
    """A metaclass that adds debugging to all its classes"""

    def __new__(mcs, name, bases, namespace):
        print(f"\n  Creating class '{name}' with metaclass {mcs.__name__}")
        print(f"  Base classes: {bases}")
        print(f"  Methods: {[k for k in namespace if not k.startswith('_')]}")

        # Add a class attribute
        namespace['created_by'] = 'DebugMeta'
        namespace['creation_count'] = getattr(mcs, '_count', 0)
        mcs._count = getattr(mcs, '_count', 0) + 1

        return super().__new__(mcs, name, bases, namespace)

class MyClass(metaclass=DebugMeta):
    def method1(self):
        pass

    def method2(self):
        pass

class MySubclass(MyClass):
    def method3(self):
        pass

print(f"\nMyClass.created_by: {MyClass.created_by}")
print(f"MyClass.creation_count: {MyClass.creation_count}")
print(f"MySubclass.creation_count: {MySubclass.creation_count}")


# ============================================================================
# 8. Memory Optimization with __slots__
# ============================================================================
section("8. Memory Optimization with __slots__")

class WithoutSlots:
    """Uses dict for attributes (flexible but memory-heavy)"""
    def __init__(self, x, y, z):
        self.x = x
        self.y = y
        self.z = z

class WithSlots:
    """Uses fixed slots (memory-efficient)"""
    __slots__ = ('x', 'y', 'z')

    def __init__(self, x, y, z):
        self.x = x
        self.y = y
        self.z = z

obj1 = WithoutSlots(1, 2, 3)
obj2 = WithSlots(1, 2, 3)

print(f"Without __slots__: {sys.getsizeof(obj1)} bytes")
print(f"With __slots__:    {sys.getsizeof(obj2)} bytes")
print(f"Savings: {sys.getsizeof(obj1) - sys.getsizeof(obj2)} bytes per object")

print(f"\nWithout __slots__ has __dict__: {hasattr(obj1, '__dict__')}")
print(f"With __slots__ has __dict__:    {hasattr(obj2, '__dict__')}")


# ============================================================================
# 9. Inheritance Chain
# ============================================================================
section("9. Method Resolution Order (MRO)")

class A:
    def method(self):
        return "A"

class B(A):
    def method(self):
        return "B"

class C(A):
    def method(self):
        return "C"

class D(B, C):
    """Diamond inheritance"""
    pass

print("Inheritance hierarchy:")
print("     A")
print("    / \\")
print("   B   C")
print("    \\ /")
print("     D")

print(f"\nD's MRO: {[cls.__name__ for cls in D.__mro__]}")
print(f"D().method() returns: {D().method()}")
print("\nMRO ensures B.method() is called (leftmost depth-first, then parent)")


# ============================================================================
# 10. Type Inspection
# ============================================================================
section("10. Type Inspection and Introspection")

class InspectMe:
    class_var = "I'm a class variable"

    def __init__(self):
        self.instance_var = "I'm an instance variable"

    def method(self):
        pass

obj = InspectMe()

print("Type information:")
print(f"  type(obj): {type(obj)}")
print(f"  type(obj).__name__: {type(obj).__name__}")
print(f"  type(obj).__bases__: {type(obj).__bases__}")

print("\nObject information:")
print(f"  id(obj): {id(obj):#x}")
print(f"  sys.getsizeof(obj): {sys.getsizeof(obj)} bytes")

print("\nAttributes:")
print(f"  Instance __dict__: {obj.__dict__}")
print(f"  Class __dict__ keys: {list(InspectMe.__dict__.keys())}")

print("\nChecking types:")
print(f"  isinstance(obj, InspectMe): {isinstance(obj, InspectMe)}")
print(f"  isinstance(obj, object): {isinstance(obj, object)}")
print(f"  issubclass(InspectMe, object): {issubclass(InspectMe, object)}")


# ============================================================================
# 11. Descriptors (How Properties Work)
# ============================================================================
section("11. Descriptors - How Attributes Really Work")

class Descriptor:
    """A descriptor controls attribute access"""

    def __init__(self, name):
        self.name = name

    def __get__(self, obj, objtype=None):
        print(f"  Getting {self.name}")
        return obj.__dict__.get(f'_{self.name}', None)

    def __set__(self, obj, value):
        print(f"  Setting {self.name} = {value}")
        obj.__dict__[f'_{self.name}'] = value

    def __delete__(self, obj):
        print(f"  Deleting {self.name}")
        del obj.__dict__[f'_{self.name}']

class MyClassWithDescriptor:
    x = Descriptor('x')

    def __init__(self, x):
        self.x = x  # Calls Descriptor.__set__

print("Creating object with x=42:")
obj = MyClassWithDescriptor(42)

print("\nAccessing obj.x:")
value = obj.x  # Calls Descriptor.__get__

print(f"Value: {value}")


# ============================================================================
# 12. The Power of type()
# ============================================================================
section("12. Dynamic Type Creation with type()")

# Method 1: Using class statement
class NormalClass:
    class_var = 100

    def method(self):
        return "normal"

# Method 2: Using type() - EXACTLY equivalent!
DynamicClass = type(
    'DynamicClass',           # Name
    (object,),                # Bases
    {                         # Namespace
        'class_var': 100,
        'method': lambda self: "dynamic"
    }
)

print("NormalClass type:", type(NormalClass))
print("DynamicClass type:", type(DynamicClass))

print("\nBoth are classes created the same way internally!")
print(f"NormalClass.class_var: {NormalClass.class_var}")
print(f"DynamicClass.class_var: {DynamicClass.class_var}")


# ============================================================================
# Summary
# ============================================================================
section("Summary: Key Insights")

print("""
1. EVERYTHING is a PyObject in memory (refcount + type pointer)

2. The Bootstrap:
   - PyType_Type (type) is its own type
   - PyBaseObject_Type (object) is the base of everything
   - These are statically compiled, then initialized at startup

3. Object Creation (2 phases):
   - __new__: Allocate memory (C: _PyObject_New)
   - __init__: Initialize data (C: PyObject_Init)

4. Memory Structure:
   - All objects: PyObject header (16 bytes) + type-specific data
   - Reference counted for garbage collection
   - Type pointer enables dynamic dispatch

5. Advanced Features:
   - Metaclasses: Control class creation
   - Descriptors: Control attribute access
   - __slots__: Optimize memory
   - MRO: Linearize multiple inheritance

6. Everything you write in Python ultimately becomes:
   - PyObject_New() / _PyObject_New() calls
   - Setting ob_type pointers
   - Manipulating reference counts
   - Following type->tp_* function pointers

The elegance: Simple C structures + careful bootstrapping =
             Complete object-oriented programming system!
""")

print(f"\nTotal objects tracked by GC: {len(gc.get_objects())}")
