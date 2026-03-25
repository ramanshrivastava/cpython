"""
Python Enum Design Guide — Key Patterns & SOLID Principles
==========================================================

Code snippets demonstrating clean, maintainable enum usage
aligned with SOLID design principles.
"""

from enum import Enum, IntEnum, StrEnum, Flag, auto, unique


# =============================================================================
# 1. SINGLE RESPONSIBILITY — Each enum represents one concept
# =============================================================================

# GOOD: Separate enums for separate concerns
class OrderStatus(Enum):
    PENDING = auto()
    CONFIRMED = auto()
    SHIPPED = auto()
    DELIVERED = auto()
    CANCELLED = auto()


class PaymentMethod(Enum):
    CREDIT_CARD = auto()
    DEBIT_CARD = auto()
    BANK_TRANSFER = auto()
    WALLET = auto()


# BAD: Mixing unrelated concepts into one enum
# class OrderStuff(Enum):
#     PENDING = 1
#     CREDIT_CARD = 2    # This is a payment method, not a status
#     SHIPPED = 3


# =============================================================================
# 2. OPEN/CLOSED — Extend behavior without modifying the enum
# =============================================================================

class HttpStatus(Enum):
    OK = 200
    NOT_FOUND = 404
    SERVER_ERROR = 500

    @property
    def is_success(self):
        return 200 <= self.value < 300

    @property
    def is_error(self):
        return self.value >= 400


# Add new behavior externally without modifying the enum
def status_to_log_level(status: HttpStatus) -> str:
    mapping = {
        HttpStatus.OK: "INFO",
        HttpStatus.NOT_FOUND: "WARNING",
        HttpStatus.SERVER_ERROR: "ERROR",
    }
    return mapping.get(status, "DEBUG")


# =============================================================================
# 3. LISKOV SUBSTITUTION — Use the right enum base class
# =============================================================================

# IntEnum members work anywhere an int is expected
class Priority(IntEnum):
    LOW = 1
    MEDIUM = 2
    HIGH = 3
    CRITICAL = 4


# Can be used in comparisons and arithmetic like a regular int
assert Priority.HIGH > Priority.LOW
assert Priority.MEDIUM + 1 == Priority.HIGH


# StrEnum members work anywhere a str is expected (Python 3.11+)
class Environment(StrEnum):
    DEV = auto()
    STAGING = auto()
    PRODUCTION = auto()


# Can be used directly as a string
assert Environment.DEV == "dev"


# =============================================================================
# 4. INTERFACE SEGREGATION — Enums with behavior via protocols
# =============================================================================

class Severity(Enum):
    INFO = "info"
    WARNING = "warning"
    ERROR = "error"
    CRITICAL = "critical"

    @property
    def should_alert(self) -> bool:
        return self in (Severity.ERROR, Severity.CRITICAL)

    @property
    def emoji(self) -> str:
        return {
            Severity.INFO: "ℹ️",
            Severity.WARNING: "⚠️",
            Severity.ERROR: "❌",
            Severity.CRITICAL: "🔥",
        }[self]


# Consumers only use what they need — no forced dependency on unused methods
def log_message(severity: Severity, msg: str) -> None:
    print(f"[{severity.value}] {msg}")


def alert_if_needed(severity: Severity, msg: str) -> None:
    if severity.should_alert:
        print(f"ALERT: {msg}")


# =============================================================================
# 5. DEPENDENCY INVERSION — Depend on enum abstractions, not raw values
# =============================================================================

# BAD: Hardcoded string checks scattered in code
# if role == "admin":
#     grant_access()

# GOOD: Centralized enum with behavior
class Role(Enum):
    VIEWER = "viewer"
    EDITOR = "editor"
    ADMIN = "admin"

    @property
    def can_edit(self) -> bool:
        return self in (Role.EDITOR, Role.ADMIN)

    @property
    def can_manage_users(self) -> bool:
        return self is Role.ADMIN


def check_access(role: Role) -> None:
    # Depends on the Role type, not on raw strings
    if role.can_edit:
        print("Edit access granted")


# =============================================================================
# 6. UNIQUENESS — Prevent accidental duplicate values
# =============================================================================

@unique
class ErrorCode(Enum):
    NOT_FOUND = 404
    UNAUTHORIZED = 401
    FORBIDDEN = 403
    # DUPLICATE = 404   # Raises ValueError at class creation time


# =============================================================================
# 7. FLAGS — Composable permissions using bitwise operations
# =============================================================================

class Permission(Flag):
    NONE = 0
    READ = auto()
    WRITE = auto()
    EXECUTE = auto()
    ALL = READ | WRITE | EXECUTE


# Combine and check permissions
user_perms = Permission.READ | Permission.WRITE
assert Permission.READ in user_perms
assert Permission.EXECUTE not in user_perms


# =============================================================================
# 8. PATTERN: Enum as a Strategy Selector
# =============================================================================

class SortOrder(Enum):
    ASC = "asc"
    DESC = "desc"

    def apply(self, items: list) -> list:
        return sorted(items, reverse=(self is SortOrder.DESC))


data = [3, 1, 2]
assert SortOrder.ASC.apply(data) == [1, 2, 3]
assert SortOrder.DESC.apply(data) == [3, 2, 1]


# =============================================================================
# 9. PATTERN: Enum for State Machines
# =============================================================================

class TaskState(Enum):
    TODO = "todo"
    IN_PROGRESS = "in_progress"
    REVIEW = "review"
    DONE = "done"

    @property
    def allowed_transitions(self) -> tuple:
        return {
            TaskState.TODO: (TaskState.IN_PROGRESS,),
            TaskState.IN_PROGRESS: (TaskState.REVIEW, TaskState.TODO),
            TaskState.REVIEW: (TaskState.DONE, TaskState.IN_PROGRESS),
            TaskState.DONE: (),
        }[self]

    def can_transition_to(self, new_state: "TaskState") -> bool:
        return new_state in self.allowed_transitions


assert TaskState.TODO.can_transition_to(TaskState.IN_PROGRESS)
assert not TaskState.DONE.can_transition_to(TaskState.TODO)


# =============================================================================
# 10. ANTI-PATTERNS TO AVOID
# =============================================================================

# AVOID: Using enum values for logic instead of identity
#   if status.value == 1:  ...       # Fragile — breaks if values change
#   if status is Status.PENDING: ... # Correct — intent is clear

# AVOID: Inheriting from Enum with additional state
#   Enums should be lightweight constants, not full-blown objects

# AVOID: Using plain strings/ints where an enum fits
#   color = "red"                    # Typo-prone, no autocompletion
#   color = Color.RED                # Safe, discoverable, type-checked
