/*
 * Example C Extension: Creating Python Objects from C
 *
 * This demonstrates EXACTLY what happens when you create objects in Python,
 * but done directly in C using the CPython API.
 *
 * Compile with:
 *   gcc -shared -fPIC -I/usr/include/python3.x \
 *       c_extension_example.c -o example.so
 */

#include <Python.h>
#include "structmember.h"  // For PyMemberDef

/*
 * 1. DEFINE A CUSTOM TYPE
 *
 * This is what Python's "class" statement creates internally.
 * Every Python object needs:
 *   - PyObject_HEAD (refcount + type pointer)
 *   - Custom data fields
 */
typedef struct {
    PyObject_HEAD          /* Expands to:
                            *   Py_ssize_t ob_refcnt;
                            *   PyTypeObject *ob_type;
                            */
    PyObject *name;        /* Our custom field: a string */
    int value;             /* Our custom field: an integer */
} CustomObject;


/*
 * 2. DEALLOCATION
 *
 * When refcount reaches 0, this is called.
 * Must decrement references to owned objects.
 */
static void
CustomObject_dealloc(CustomObject *self)
{
    Py_XDECREF(self->name);  // Decrement name's refcount
    Py_TYPE(self)->tp_free((PyObject *)self);  // Free memory
}


/*
 * 3. OBJECT CREATION (__new__)
 *
 * This is Python's __new__ method.
 * Allocates memory for the object.
 */
static PyObject *
CustomObject_new(PyTypeObject *type, PyObject *args, PyObject *kwds)
{
    CustomObject *self;

    // Allocate memory: equivalent to _PyObject_New()
    self = (CustomObject *)type->tp_alloc(type, 0);

    if (self != NULL) {
        // Initialize fields to safe defaults
        self->name = PyUnicode_FromString("");
        if (self->name == NULL) {
            Py_DECREF(self);
            return NULL;
        }
        self->value = 0;
    }

    return (PyObject *)self;
}


/*
 * 4. OBJECT INITIALIZATION (__init__)
 *
 * This is Python's __init__ method.
 * Initializes the object's data.
 */
static int
CustomObject_init(CustomObject *self, PyObject *args, PyObject *kwds)
{
    static char *kwlist[] = {"name", "value", NULL};
    PyObject *name = NULL;
    int value = 0;

    // Parse arguments: equivalent to function signature
    if (!PyArg_ParseTupleAndKeywords(args, kwds, "|Oi", kwlist,
                                     &name, &value))
        return -1;

    if (name) {
        PyObject *tmp = self->name;
        Py_INCREF(name);
        self->name = name;
        Py_XDECREF(tmp);
    }

    self->value = value;
    return 0;
}


/*
 * 5. METHODS
 *
 * These become the object's methods in Python.
 */
static PyObject *
CustomObject_get_info(CustomObject *self, PyObject *Py_UNUSED(ignored))
{
    return PyUnicode_FromFormat("CustomObject(name='%U', value=%d)",
                                self->name, self->value);
}


static PyObject *
CustomObject_double_value(CustomObject *self, PyObject *Py_UNUSED(ignored))
{
    self->value *= 2;
    Py_RETURN_NONE;
}


/*
 * 6. METHOD TABLE
 *
 * Lists all methods available on this type.
 */
static PyMethodDef CustomObject_methods[] = {
    {"get_info", (PyCFunction)CustomObject_get_info, METH_NOARGS,
     "Return object information"},
    {"double_value", (PyCFunction)CustomObject_double_value, METH_NOARGS,
     "Double the value"},
    {NULL}  /* Sentinel */
};


/*
 * 7. MEMBER TABLE
 *
 * Direct access to C struct members from Python.
 */
static PyMemberDef CustomObject_members[] = {
    {"name", T_OBJECT_EX, offsetof(CustomObject, name), 0,
     "object name"},
    {"value", T_INT, offsetof(CustomObject, value), 0,
     "object value"},
    {NULL}  /* Sentinel */
};


/*
 * 8. TYPE OBJECT - THE HEART OF THE OBJECT SYSTEM
 *
 * This is the PyTypeObject that defines everything about our custom type.
 * Compare this to PyBaseObject_Type and PyType_Type in Objects/typeobject.c!
 */
static PyTypeObject CustomType = {
    PyVarObject_HEAD_INIT(NULL, 0)
    .tp_name = "example.CustomObject",
    .tp_doc = "Custom objects demonstrating CPython object creation",
    .tp_basicsize = sizeof(CustomObject),
    .tp_itemsize = 0,
    .tp_flags = Py_TPFLAGS_DEFAULT | Py_TPFLAGS_BASETYPE,
    .tp_new = CustomObject_new,
    .tp_init = (initproc)CustomObject_init,
    .tp_dealloc = (destructor)CustomObject_dealloc,
    .tp_members = CustomObject_members,
    .tp_methods = CustomObject_methods,
};


/*
 * 9. MODULE DEFINITION
 *
 * The module that will contain our custom type.
 */
static PyModuleDef examplemodule = {
    PyModuleDef_HEAD_INIT,
    .m_name = "example",
    .m_doc = "Example module showing CPython object creation",
    .m_size = -1,
};


/*
 * 10. MODULE INITIALIZATION
 *
 * Called when "import example" happens in Python.
 * This is where type_ready() is called!
 */
PyMODINIT_FUNC
PyInit_example(void)
{
    PyObject *m;

    // Finalize the type: equivalent to type_ready() in Objects/typeobject.c
    if (PyType_Ready(&CustomType) < 0)
        return NULL;

    // Create the module
    m = PyModule_Create(&examplemodule);
    if (m == NULL)
        return NULL;

    // Add the type to the module
    Py_INCREF(&CustomType);
    if (PyModule_AddObject(m, "CustomObject", (PyObject *)&CustomType) < 0) {
        Py_DECREF(&CustomType);
        Py_DECREF(m);
        return NULL;
    }

    return m;
}


/*
 * WHAT HAPPENS WHEN YOU DO: obj = CustomObject("test", 42)
 *
 * 1. Python calls CustomType.tp_new:
 *    - Allocates sizeof(CustomObject) bytes
 *    - Returns pointer to memory
 *
 * 2. Python calls CustomType.tp_init:
 *    - Parses arguments ("test", 42)
 *    - Sets self->name = "test"
 *    - Sets self->value = 42
 *
 * 3. Object now exists in memory:
 *    ┌─────────────────────┐
 *    │ ob_refcnt = 1       │
 *    ├─────────────────────┤
 *    │ ob_type = &CustomType│
 *    ├─────────────────────┤
 *    │ name = "test"       │
 *    ├─────────────────────┤
 *    │ value = 42          │
 *    └─────────────────────┘
 *
 * 4. When you call obj.get_info():
 *    - Python looks up "get_info" in CustomType.tp_methods
 *    - Calls CustomObject_get_info(obj, NULL)
 *    - Returns formatted string
 *
 * 5. When refcount reaches 0:
 *    - Python calls CustomType.tp_dealloc
 *    - CustomObject_dealloc decrements self->name refcount
 *    - Frees memory with tp_free
 *
 * This is EXACTLY what happens for int, str, list, dict, and every
 * Python object - they all follow this same pattern!
 */
