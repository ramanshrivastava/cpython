"""
Python Enum Design Guide — SOLID Principles & LLD Interview Patterns
=====================================================================

Code snippets demonstrating clean, maintainable enum usage
aligned with SOLID design principles and common Low-Level Design patterns.
"""

from __future__ import annotations
from enum import Enum, IntEnum, StrEnum, Flag, auto, unique
from typing import Callable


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


# =============================================================================
# LLD INTERVIEW PATTERNS — Common Design Scenarios Using Enums
# =============================================================================


# =============================================================================
# 11. FACTORY PATTERN — Enum as an object factory
# =============================================================================
# LLD: Parking Lot, Vending Machine, Notification System

class NotificationType(Enum):
    EMAIL = "email"
    SMS = "sms"
    PUSH = "push"

    def send(self, recipient: str, message: str) -> str:
        sender = {
            NotificationType.EMAIL: lambda r, m: f"Email to {r}: {m}",
            NotificationType.SMS: lambda r, m: f"SMS to {r}: {m}",
            NotificationType.PUSH: lambda r, m: f"Push to {r}: {m}",
        }[self]
        return sender(recipient, message)


# Usage in a Notification System LLD
assert NotificationType.EMAIL.send("user@test.com", "Hello") == \
    "Email to user@test.com: Hello"


# =============================================================================
# 12. PARKING LOT — Vehicle types with size-based slot matching
# =============================================================================

class VehicleType(Enum):
    MOTORCYCLE = 1
    CAR = 2
    BUS = 3

    @property
    def slots_needed(self) -> int:
        return {
            VehicleType.MOTORCYCLE: 1,
            VehicleType.CAR: 1,
            VehicleType.BUS: 3,
        }[self]

    @property
    def allowed_spot_types(self) -> tuple[SpotType, ...]:
        return {
            VehicleType.MOTORCYCLE: (SpotType.SMALL, SpotType.MEDIUM, SpotType.LARGE),
            VehicleType.CAR: (SpotType.MEDIUM, SpotType.LARGE),
            VehicleType.BUS: (SpotType.LARGE,),
        }[self]


class SpotType(Enum):
    SMALL = 1
    MEDIUM = 2
    LARGE = 3

    @property
    def hourly_rate(self) -> float:
        return {SpotType.SMALL: 10, SpotType.MEDIUM: 20, SpotType.LARGE: 30}[self]


# A car can fit in medium or large spots
assert SpotType.MEDIUM in VehicleType.CAR.allowed_spot_types
assert SpotType.SMALL not in VehicleType.CAR.allowed_spot_types


# =============================================================================
# 13. ELEVATOR SYSTEM — Direction and door state enums
# =============================================================================

class Direction(Enum):
    UP = 1
    DOWN = -1
    IDLE = 0

    @property
    def opposite(self) -> Direction:
        if self is Direction.UP:
            return Direction.DOWN
        if self is Direction.DOWN:
            return Direction.UP
        return Direction.IDLE

    def should_stop(self, current: int, target: int) -> bool:
        if self is Direction.UP:
            return target > current
        if self is Direction.DOWN:
            return target < current
        return True


class DoorState(Enum):
    OPEN = auto()
    CLOSED = auto()
    OPENING = auto()
    CLOSING = auto()

    @property
    def can_move(self) -> bool:
        return self is DoorState.CLOSED

    @property
    def next_states(self) -> tuple[DoorState, ...]:
        return {
            DoorState.OPEN: (DoorState.CLOSING,),
            DoorState.CLOSED: (DoorState.OPENING,),
            DoorState.OPENING: (DoorState.OPEN,),
            DoorState.CLOSING: (DoorState.CLOSED, DoorState.OPENING),
        }[self]


assert Direction.UP.opposite is Direction.DOWN
assert not DoorState.OPEN.can_move
assert DoorState.CLOSED.can_move


# =============================================================================
# 14. VENDING MACHINE — State machine with enum transitions
# =============================================================================

class VendingState(Enum):
    IDLE = "idle"
    COIN_INSERTED = "coin_inserted"
    ITEM_SELECTED = "item_selected"
    DISPENSING = "dispensing"

    @property
    def transitions(self) -> dict[str, VendingState]:
        return {
            VendingState.IDLE: {
                "insert_coin": VendingState.COIN_INSERTED,
            },
            VendingState.COIN_INSERTED: {
                "select_item": VendingState.ITEM_SELECTED,
                "cancel": VendingState.IDLE,
            },
            VendingState.ITEM_SELECTED: {
                "dispense": VendingState.DISPENSING,
                "cancel": VendingState.IDLE,
            },
            VendingState.DISPENSING: {
                "complete": VendingState.IDLE,
            },
        }[self]

    def on_event(self, event: str) -> VendingState:
        next_state = self.transitions.get(event)
        if next_state is None:
            raise ValueError(f"Invalid event '{event}' for state {self.name}")
        return next_state


# Simulate vending machine flow
state = VendingState.IDLE
state = state.on_event("insert_coin")
assert state is VendingState.COIN_INSERTED
state = state.on_event("select_item")
assert state is VendingState.ITEM_SELECTED
state = state.on_event("dispense")
assert state is VendingState.DISPENSING
state = state.on_event("complete")
assert state is VendingState.IDLE


# =============================================================================
# 15. CHESS / BOARD GAMES — Piece types with movement rules
# =============================================================================

class PieceType(Enum):
    PAWN = "pawn"
    ROOK = "rook"
    KNIGHT = "knight"
    BISHOP = "bishop"
    QUEEN = "queen"
    KING = "king"

    @property
    def value_points(self) -> int:
        return {
            PieceType.PAWN: 1, PieceType.KNIGHT: 3, PieceType.BISHOP: 3,
            PieceType.ROOK: 5, PieceType.QUEEN: 9, PieceType.KING: 0,
        }[self]

    @property
    def move_directions(self) -> list[tuple[int, int]]:
        """Returns (row_delta, col_delta) pairs for movement."""
        straight = [(0, 1), (0, -1), (1, 0), (-1, 0)]
        diagonal = [(1, 1), (1, -1), (-1, 1), (-1, -1)]
        return {
            PieceType.ROOK: straight,
            PieceType.BISHOP: diagonal,
            PieceType.QUEEN: straight + diagonal,
            PieceType.KING: straight + diagonal,
            PieceType.KNIGHT: [
                (2, 1), (2, -1), (-2, 1), (-2, -1),
                (1, 2), (1, -2), (-1, 2), (-1, -2),
            ],
            PieceType.PAWN: [(1, 0)],
        }[self]

    @property
    def is_sliding(self) -> bool:
        """Sliding pieces move multiple squares in a direction."""
        return self in (PieceType.ROOK, PieceType.BISHOP, PieceType.QUEEN)


class Color(Enum):
    WHITE = "white"
    BLACK = "black"

    @property
    def opponent(self) -> Color:
        return Color.BLACK if self is Color.WHITE else Color.WHITE

    @property
    def pawn_direction(self) -> int:
        return 1 if self is Color.WHITE else -1


assert Color.WHITE.opponent is Color.BLACK
assert PieceType.QUEEN.is_sliding
assert not PieceType.KNIGHT.is_sliding


# =============================================================================
# 16. DECK OF CARDS — Suit and Rank enums
# =============================================================================

class Suit(Enum):
    HEARTS = "hearts"
    DIAMONDS = "diamonds"
    CLUBS = "clubs"
    SPADES = "spades"

    @property
    def color(self) -> str:
        return "red" if self in (Suit.HEARTS, Suit.DIAMONDS) else "black"


class Rank(Enum):
    TWO = 2
    THREE = 3
    FOUR = 4
    FIVE = 5
    SIX = 6
    SEVEN = 7
    EIGHT = 8
    NINE = 9
    TEN = 10
    JACK = 11
    QUEEN = 12
    KING = 13
    ACE = 14

    @property
    def is_face_card(self) -> bool:
        return self.value >= 11

    def beats(self, other: Rank) -> bool:
        return self.value > other.value


# Build a full deck using enum iteration
deck = [(rank, suit) for suit in Suit for rank in Rank]
assert len(deck) == 52
assert Rank.ACE.beats(Rank.KING)
assert Suit.HEARTS.color == "red"


# =============================================================================
# 17. RIDE-SHARING / CAB BOOKING — Ride and driver states
# =============================================================================

class RideStatus(Enum):
    REQUESTED = "requested"
    DRIVER_ASSIGNED = "driver_assigned"
    EN_ROUTE = "en_route"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"
    CANCELLED = "cancelled"

    @property
    def is_active(self) -> bool:
        return self in (
            RideStatus.REQUESTED, RideStatus.DRIVER_ASSIGNED,
            RideStatus.EN_ROUTE, RideStatus.IN_PROGRESS,
        )

    @property
    def is_cancellable(self) -> bool:
        return self in (RideStatus.REQUESTED, RideStatus.DRIVER_ASSIGNED)

    @property
    def next_states(self) -> tuple[RideStatus, ...]:
        return {
            RideStatus.REQUESTED: (RideStatus.DRIVER_ASSIGNED, RideStatus.CANCELLED),
            RideStatus.DRIVER_ASSIGNED: (RideStatus.EN_ROUTE, RideStatus.CANCELLED),
            RideStatus.EN_ROUTE: (RideStatus.IN_PROGRESS,),
            RideStatus.IN_PROGRESS: (RideStatus.COMPLETED,),
            RideStatus.COMPLETED: (),
            RideStatus.CANCELLED: (),
        }[self]


class RideType(Enum):
    ECONOMY = "economy"
    PREMIUM = "premium"
    POOL = "pool"
    XL = "xl"

    @property
    def base_fare(self) -> float:
        return {
            RideType.ECONOMY: 5.0, RideType.PREMIUM: 10.0,
            RideType.POOL: 3.0, RideType.XL: 8.0,
        }[self]

    @property
    def per_km_rate(self) -> float:
        return {
            RideType.ECONOMY: 1.5, RideType.PREMIUM: 3.0,
            RideType.POOL: 1.0, RideType.XL: 2.5,
        }[self]

    def calculate_fare(self, distance_km: float) -> float:
        return self.base_fare + (self.per_km_rate * distance_km)


assert RideStatus.REQUESTED.is_cancellable
assert not RideStatus.IN_PROGRESS.is_cancellable
assert RideType.ECONOMY.calculate_fare(10) == 20.0


# =============================================================================
# 18. FOOD DELIVERY / RESTAURANT — Order lifecycle
# =============================================================================

class FoodOrderState(Enum):
    PLACED = "placed"
    ACCEPTED = "accepted"
    PREPARING = "preparing"
    READY = "ready"
    PICKED_UP = "picked_up"
    DELIVERED = "delivered"
    CANCELLED = "cancelled"

    @property
    def is_terminal(self) -> bool:
        return self in (FoodOrderState.DELIVERED, FoodOrderState.CANCELLED)

    @property
    def visible_to_customer(self) -> str:
        return {
            FoodOrderState.PLACED: "Order received",
            FoodOrderState.ACCEPTED: "Restaurant confirmed",
            FoodOrderState.PREPARING: "Being prepared",
            FoodOrderState.READY: "Ready for pickup",
            FoodOrderState.PICKED_UP: "On the way",
            FoodOrderState.DELIVERED: "Delivered",
            FoodOrderState.CANCELLED: "Cancelled",
        }[self]


assert FoodOrderState.PREPARING.visible_to_customer == "Being prepared"
assert FoodOrderState.DELIVERED.is_terminal


# =============================================================================
# 19. HOTEL BOOKING — Room types with pricing
# =============================================================================

class RoomType(Enum):
    SINGLE = "single"
    DOUBLE = "double"
    SUITE = "suite"
    PENTHOUSE = "penthouse"

    @property
    def max_occupancy(self) -> int:
        return {
            RoomType.SINGLE: 1, RoomType.DOUBLE: 2,
            RoomType.SUITE: 4, RoomType.PENTHOUSE: 6,
        }[self]

    @property
    def base_price(self) -> float:
        return {
            RoomType.SINGLE: 100, RoomType.DOUBLE: 150,
            RoomType.SUITE: 300, RoomType.PENTHOUSE: 800,
        }[self]

    def fits(self, guests: int) -> bool:
        return guests <= self.max_occupancy


class BookingStatus(Enum):
    PENDING = auto()
    CONFIRMED = auto()
    CHECKED_IN = auto()
    CHECKED_OUT = auto()
    CANCELLED = auto()
    NO_SHOW = auto()

    @property
    def is_refundable(self) -> bool:
        return self in (BookingStatus.PENDING, BookingStatus.CONFIRMED)


assert RoomType.DOUBLE.fits(2)
assert not RoomType.SINGLE.fits(3)
assert BookingStatus.PENDING.is_refundable


# =============================================================================
# 20. PAYMENT SYSTEM — Transaction states and payment types
# =============================================================================

class TransactionState(Enum):
    INITIATED = "initiated"
    PROCESSING = "processing"
    SUCCESS = "success"
    FAILED = "failed"
    REFUNDED = "refunded"

    @property
    def is_final(self) -> bool:
        return self in (TransactionState.SUCCESS, TransactionState.FAILED,
                        TransactionState.REFUNDED)

    @property
    def can_refund(self) -> bool:
        return self is TransactionState.SUCCESS

    @property
    def next_states(self) -> tuple[TransactionState, ...]:
        return {
            TransactionState.INITIATED: (TransactionState.PROCESSING,),
            TransactionState.PROCESSING: (TransactionState.SUCCESS,
                                          TransactionState.FAILED),
            TransactionState.SUCCESS: (TransactionState.REFUNDED,),
            TransactionState.FAILED: (TransactionState.INITIATED,),  # retry
            TransactionState.REFUNDED: (),
        }[self]


assert TransactionState.SUCCESS.can_refund
assert not TransactionState.FAILED.can_refund


# =============================================================================
# 21. DESIGN PATTERN: Command Pattern with Enum
# =============================================================================

class TextCommand(Enum):
    UPPER = "upper"
    LOWER = "lower"
    TITLE = "title"
    STRIP = "strip"
    REVERSE = "reverse"

    def execute(self, text: str) -> str:
        operations: dict[TextCommand, Callable[[str], str]] = {
            TextCommand.UPPER: str.upper,
            TextCommand.LOWER: str.lower,
            TextCommand.TITLE: str.title,
            TextCommand.STRIP: str.strip,
            TextCommand.REVERSE: lambda s: s[::-1],
        }
        return operations[self](text)


# Chain commands like a pipeline
text = "  hello world  "
for cmd in [TextCommand.STRIP, TextCommand.TITLE]:
    text = cmd.execute(text)
assert text == "Hello World"


# =============================================================================
# 22. DESIGN PATTERN: Enum with Validation
# =============================================================================

class Currency(Enum):
    USD = ("USD", "$", 2)
    EUR = ("EUR", "E", 2)    # using E instead of symbol for ASCII safety
    JPY = ("JPY", "Y", 0)
    BTC = ("BTC", "B", 8)

    def __init__(self, code: str, symbol: str, decimals: int):
        self.code = code
        self.symbol = symbol
        self.decimals = decimals

    def format_amount(self, amount: float) -> str:
        formatted = f"{amount:.{self.decimals}f}"
        return f"{self.symbol}{formatted}"

    def validate_amount(self, amount: float) -> bool:
        if amount < 0:
            return False
        factor = 10 ** self.decimals
        return round(amount * factor) == amount * factor


assert Currency.USD.format_amount(42.5) == "$42.50"
assert Currency.JPY.format_amount(1000) == "Y1000"
assert Currency.USD.validate_amount(10.99)


# =============================================================================
# QUICK REFERENCE: When to use which enum pattern in LLD
# =============================================================================
#
# | LLD Problem          | Enum Pattern                    | Example Above  |
# |----------------------|---------------------------------|----------------|
# | Parking Lot          | Type + slot matching            | #12            |
# | Elevator System      | Direction + state machine       | #13            |
# | Vending Machine      | State machine + transitions     | #14            |
# | Chess / Board Games  | Piece types + movement rules    | #15            |
# | Card Games           | Suit/Rank iteration             | #16            |
# | Cab Booking          | Status lifecycle + pricing      | #17            |
# | Food Delivery        | Order lifecycle + display text  | #18            |
# | Hotel Booking        | Room types + validation         | #19            |
# | Payment System       | Transaction state machine       | #20            |
# | Text Editor          | Command pattern                 | #21            |
# | Multi-currency       | Rich enum with __init__         | #22            |
#
# KEY INTERVIEW TIPS:
# - Use enums for ANY fixed set of values (types, states, directions)
# - Add behavior TO the enum instead of writing if/elif chains elsewhere
# - Use state machines (transitions dict) for lifecycle management
# - Combine enums with properties for derived data (rates, rules, display)
# - Iterate over enums to build collections (deck of cards, all room types)
