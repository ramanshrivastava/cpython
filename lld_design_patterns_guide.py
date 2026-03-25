"""
LLD Interview Patterns — Python Design Patterns & Code Snippets
================================================================

Key design patterns and code structures frequently tested in
Low-Level Design (LLD) interviews, with clean Python implementations.
"""

from __future__ import annotations
from abc import ABC, abstractmethod
from enum import Enum, auto
from typing import Callable
from collections import defaultdict
import threading
import time


# =============================================================================
# 1. SINGLETON — One instance only (DB connection, Config, Cache)
# =============================================================================
# Used in: Logger, Config Manager, Connection Pool, Cache

class Singleton:
    """Thread-safe singleton using double-checked locking."""
    _instance = None
    _lock = threading.Lock()

    def __new__(cls):
        if cls._instance is None:
            with cls._lock:
                if cls._instance is None:
                    cls._instance = super().__new__(cls)
        return cls._instance


class DatabaseConnection(Singleton):
    def __init__(self):
        if not hasattr(self, '_initialized'):
            self.connection = "db://localhost:5432"
            self._initialized = True


# Always the same instance
db1 = DatabaseConnection()
db2 = DatabaseConnection()
assert db1 is db2


# =============================================================================
# 2. FACTORY METHOD — Object creation without exposing logic
# =============================================================================
# Used in: Parking Lot (vehicles), Notification System, Payment Processing

class Notification(ABC):
    @abstractmethod
    def send(self, recipient: str, message: str) -> str: ...


class EmailNotification(Notification):
    def send(self, recipient: str, message: str) -> str:
        return f"Email to {recipient}: {message}"


class SMSNotification(Notification):
    def send(self, recipient: str, message: str) -> str:
        return f"SMS to {recipient}: {message}"


class PushNotification(Notification):
    def send(self, recipient: str, message: str) -> str:
        return f"Push to {recipient}: {message}"


class NotificationFactory:
    _creators: dict[str, type[Notification]] = {
        "email": EmailNotification,
        "sms": SMSNotification,
        "push": PushNotification,
    }

    @classmethod
    def create(cls, channel: str) -> Notification:
        creator = cls._creators.get(channel)
        if not creator:
            raise ValueError(f"Unknown channel: {channel}")
        return creator()

    @classmethod
    def register(cls, channel: str, creator: type[Notification]):
        """Open/Closed — extend without modifying existing code."""
        cls._creators[channel] = creator


notif = NotificationFactory.create("email")
assert notif.send("user@test.com", "Hello") == "Email to user@test.com: Hello"


# =============================================================================
# 3. STRATEGY PATTERN — Swap algorithms at runtime
# =============================================================================
# Used in: Pricing engines, Sorting, Route planning, Compression

class PricingStrategy(ABC):
    @abstractmethod
    def calculate(self, base_price: float) -> float: ...


class RegularPricing(PricingStrategy):
    def calculate(self, base_price: float) -> float:
        return base_price


class PremiumPricing(PricingStrategy):
    def calculate(self, base_price: float) -> float:
        return base_price * 0.8  # 20% discount


class SurgePricing(PricingStrategy):
    def __init__(self, multiplier: float = 2.0):
        self.multiplier = multiplier

    def calculate(self, base_price: float) -> float:
        return base_price * self.multiplier


class RideService:
    def __init__(self, pricing: PricingStrategy):
        self._pricing = pricing

    @property
    def pricing(self) -> PricingStrategy:
        return self._pricing

    @pricing.setter
    def pricing(self, strategy: PricingStrategy):
        self._pricing = strategy

    def get_fare(self, distance_km: float, rate: float = 2.0) -> float:
        base = distance_km * rate
        return self._pricing.calculate(base)


ride = RideService(RegularPricing())
assert ride.get_fare(10) == 20.0
ride.pricing = SurgePricing(1.5)
assert ride.get_fare(10) == 30.0


# =============================================================================
# 4. OBSERVER PATTERN — Publish/Subscribe, Event-driven
# =============================================================================
# Used in: Stock ticker, Notification system, Order tracking, Chat

class Event(Enum):
    ORDER_PLACED = auto()
    ORDER_SHIPPED = auto()
    ORDER_DELIVERED = auto()
    PRICE_CHANGED = auto()


class EventBus:
    """Simple pub/sub event system."""

    def __init__(self):
        self._subscribers: dict[Event, list[Callable]] = defaultdict(list)

    def subscribe(self, event: Event, callback: Callable):
        self._subscribers[event].append(callback)

    def unsubscribe(self, event: Event, callback: Callable):
        self._subscribers[event].remove(callback)

    def publish(self, event: Event, data: dict):
        for callback in self._subscribers[event]:
            callback(data)


# Usage
log = []
bus = EventBus()
bus.subscribe(Event.ORDER_PLACED, lambda d: log.append(f"Email: Order {d['id']}"))
bus.subscribe(Event.ORDER_PLACED, lambda d: log.append(f"SMS: Order {d['id']}"))
bus.publish(Event.ORDER_PLACED, {"id": "ORD-123"})
assert log == ["Email: Order ORD-123", "SMS: Order ORD-123"]


# =============================================================================
# 5. STATE PATTERN — Object changes behavior based on internal state
# =============================================================================
# Used in: Vending Machine, ATM, Elevator, Traffic Light, Document Workflow

class State(ABC):
    @abstractmethod
    def insert_coin(self, machine: VendingMachine) -> str: ...

    @abstractmethod
    def select_item(self, machine: VendingMachine) -> str: ...

    @abstractmethod
    def dispense(self, machine: VendingMachine) -> str: ...


class IdleState(State):
    def insert_coin(self, machine: VendingMachine) -> str:
        machine.state = HasCoinState()
        return "Coin accepted"

    def select_item(self, machine: VendingMachine) -> str:
        return "Insert coin first"

    def dispense(self, machine: VendingMachine) -> str:
        return "Insert coin first"


class HasCoinState(State):
    def insert_coin(self, machine: VendingMachine) -> str:
        return "Coin already inserted"

    def select_item(self, machine: VendingMachine) -> str:
        machine.state = DispensingState()
        return "Item selected"

    def dispense(self, machine: VendingMachine) -> str:
        return "Select item first"


class DispensingState(State):
    def insert_coin(self, machine: VendingMachine) -> str:
        return "Please wait, dispensing"

    def select_item(self, machine: VendingMachine) -> str:
        return "Please wait, dispensing"

    def dispense(self, machine: VendingMachine) -> str:
        machine.state = IdleState()
        return "Item dispensed"


class VendingMachine:
    def __init__(self):
        self.state: State = IdleState()

    def insert_coin(self) -> str:
        return self.state.insert_coin(self)

    def select_item(self) -> str:
        return self.state.select_item(self)

    def dispense(self) -> str:
        return self.state.dispense(self)


vm = VendingMachine()
assert vm.select_item() == "Insert coin first"
assert vm.insert_coin() == "Coin accepted"
assert vm.select_item() == "Item selected"
assert vm.dispense() == "Item dispensed"


# =============================================================================
# 6. DECORATOR PATTERN — Add behavior dynamically
# =============================================================================
# Used in: Pizza/Coffee order customization, Stream wrappers, Logging

class Coffee(ABC):
    @abstractmethod
    def cost(self) -> float: ...

    @abstractmethod
    def description(self) -> str: ...


class SimpleCoffee(Coffee):
    def cost(self) -> float:
        return 5.0

    def description(self) -> str:
        return "Simple coffee"


class CoffeeDecorator(Coffee, ABC):
    def __init__(self, coffee: Coffee):
        self._coffee = coffee


class MilkDecorator(CoffeeDecorator):
    def cost(self) -> float:
        return self._coffee.cost() + 1.5

    def description(self) -> str:
        return f"{self._coffee.description()}, milk"


class SugarDecorator(CoffeeDecorator):
    def cost(self) -> float:
        return self._coffee.cost() + 0.5

    def description(self) -> str:
        return f"{self._coffee.description()}, sugar"


class WhipDecorator(CoffeeDecorator):
    def cost(self) -> float:
        return self._coffee.cost() + 2.0

    def description(self) -> str:
        return f"{self._coffee.description()}, whip"


# Stack decorators
order: Coffee = SimpleCoffee()
order = MilkDecorator(order)
order = SugarDecorator(order)
assert order.description() == "Simple coffee, milk, sugar"
assert order.cost() == 7.0


# =============================================================================
# 7. BUILDER PATTERN — Step-by-step complex object construction
# =============================================================================
# Used in: Query builder, Meal builder, URL builder, Config builder

class QueryBuilder:
    """SQL-like query builder with fluent interface."""

    def __init__(self, table: str):
        self._table = table
        self._columns: list[str] = ["*"]
        self._conditions: list[str] = []
        self._order: str | None = None
        self._limit: int | None = None

    def select(self, *columns: str) -> QueryBuilder:
        self._columns = list(columns)
        return self

    def where(self, condition: str) -> QueryBuilder:
        self._conditions.append(condition)
        return self

    def order_by(self, column: str, desc: bool = False) -> QueryBuilder:
        self._order = f"{column} {'DESC' if desc else 'ASC'}"
        return self

    def limit(self, n: int) -> QueryBuilder:
        self._limit = n
        return self

    def build(self) -> str:
        query = f"SELECT {', '.join(self._columns)} FROM {self._table}"
        if self._conditions:
            query += " WHERE " + " AND ".join(self._conditions)
        if self._order:
            query += f" ORDER BY {self._order}"
        if self._limit:
            query += f" LIMIT {self._limit}"
        return query


query = (
    QueryBuilder("users")
    .select("name", "email")
    .where("age > 18")
    .where("active = true")
    .order_by("name")
    .limit(10)
    .build()
)
assert query == "SELECT name, email FROM users WHERE age > 18 AND active = true ORDER BY name ASC LIMIT 10"


# =============================================================================
# 8. CHAIN OF RESPONSIBILITY — Pass request along a chain of handlers
# =============================================================================
# Used in: Logging levels, Auth middleware, Expense approval, Request filtering

class Handler(ABC):
    def __init__(self):
        self._next: Handler | None = None

    def set_next(self, handler: Handler) -> Handler:
        self._next = handler
        return handler

    def handle(self, request: dict) -> str | None:
        result = self._process(request)
        if result is not None:
            return result
        if self._next:
            return self._next.handle(request)
        return None

    @abstractmethod
    def _process(self, request: dict) -> str | None: ...


class TeamLeadApprover(Handler):
    def _process(self, request: dict) -> str | None:
        if request["amount"] <= 1000:
            return f"TeamLead approved ${request['amount']}"
        return None


class ManagerApprover(Handler):
    def _process(self, request: dict) -> str | None:
        if request["amount"] <= 10000:
            return f"Manager approved ${request['amount']}"
        return None


class DirectorApprover(Handler):
    def _process(self, request: dict) -> str | None:
        if request["amount"] <= 100000:
            return f"Director approved ${request['amount']}"
        return None


# Build the chain
lead = TeamLeadApprover()
manager = ManagerApprover()
director = DirectorApprover()
lead.set_next(manager).set_next(director)

assert lead.handle({"amount": 500}) == "TeamLead approved $500"
assert lead.handle({"amount": 5000}) == "Manager approved $5000"
assert lead.handle({"amount": 50000}) == "Director approved $50000"
assert lead.handle({"amount": 500000}) is None  # Too high for anyone


# =============================================================================
# 9. ITERATOR PATTERN — Custom traversal over collections
# =============================================================================
# Used in: Pagination, Tree traversal, Playlist, File system

class PaginatedIterator:
    """Iterates over items page by page."""

    def __init__(self, items: list, page_size: int = 3):
        self._items = items
        self._page_size = page_size
        self._index = 0

    def __iter__(self):
        return self

    def __next__(self) -> list:
        if self._index >= len(self._items):
            raise StopIteration
        page = self._items[self._index:self._index + self._page_size]
        self._index += self._page_size
        return page

    @property
    def total_pages(self) -> int:
        return -(-len(self._items) // self._page_size)  # ceil division


data = list(range(1, 11))  # [1..10]
pages = list(PaginatedIterator(data, page_size=3))
assert pages == [[1, 2, 3], [4, 5, 6], [7, 8, 9], [10]]


# =============================================================================
# 10. COMPOSITION OVER INHERITANCE — Build with components
# =============================================================================
# Used in: Game entities, UI components, any system with mixed capabilities

class Engine:
    def __init__(self, horsepower: int):
        self.horsepower = horsepower

    def start(self) -> str:
        return f"Engine ({self.horsepower}hp) started"


class GPS:
    def navigate(self, destination: str) -> str:
        return f"Navigating to {destination}"


class MusicPlayer:
    def play(self, song: str) -> str:
        return f"Playing: {song}"


class Car:
    """Composed of reusable components, not deep inheritance."""

    def __init__(self, model: str, engine: Engine,
                 gps: GPS | None = None,
                 music: MusicPlayer | None = None):
        self.model = model
        self.engine = engine
        self.gps = gps
        self.music = music

    def start(self) -> str:
        return f"{self.model}: {self.engine.start()}"


basic_car = Car("Sedan", Engine(150))
luxury_car = Car("Luxury", Engine(300), GPS(), MusicPlayer())

assert basic_car.start() == "Sedan: Engine (150hp) started"
assert luxury_car.gps.navigate("Airport") == "Navigating to Airport"
assert luxury_car.music.play("Jazz") == "Playing: Jazz"
assert basic_car.gps is None  # No GPS in basic car


# =============================================================================
# 11. LRU CACHE — Bounded cache with eviction
# =============================================================================
# Used in: Cache design, Rate limiter, Recent history

from collections import OrderedDict


class LRUCache:
    def __init__(self, capacity: int):
        self._capacity = capacity
        self._cache: OrderedDict[str, any] = OrderedDict()

    def get(self, key: str) -> any:
        if key not in self._cache:
            return None
        self._cache.move_to_end(key)
        return self._cache[key]

    def put(self, key: str, value: any) -> None:
        if key in self._cache:
            self._cache.move_to_end(key)
        self._cache[key] = value
        if len(self._cache) > self._capacity:
            self._cache.popitem(last=False)  # evict LRU

    @property
    def size(self) -> int:
        return len(self._cache)


cache = LRUCache(3)
cache.put("a", 1)
cache.put("b", 2)
cache.put("c", 3)
cache.put("d", 4)  # evicts "a"
assert cache.get("a") is None
assert cache.get("b") == 2


# =============================================================================
# 12. RATE LIMITER — Token bucket / Sliding window
# =============================================================================
# Used in: API rate limiting, Throttling, DDoS protection

class TokenBucketRateLimiter:
    def __init__(self, capacity: int, refill_rate: float):
        self._capacity = capacity
        self._tokens = capacity
        self._refill_rate = refill_rate  # tokens per second
        self._last_refill = time.monotonic()

    def _refill(self):
        now = time.monotonic()
        elapsed = now - self._last_refill
        new_tokens = elapsed * self._refill_rate
        self._tokens = min(self._capacity, self._tokens + new_tokens)
        self._last_refill = now

    def allow_request(self) -> bool:
        self._refill()
        if self._tokens >= 1:
            self._tokens -= 1
            return True
        return False


class SlidingWindowCounter:
    def __init__(self, window_seconds: int, max_requests: int):
        self._window = window_seconds
        self._max = max_requests
        self._requests: list[float] = []

    def allow_request(self) -> bool:
        now = time.monotonic()
        cutoff = now - self._window
        self._requests = [t for t in self._requests if t > cutoff]
        if len(self._requests) < self._max:
            self._requests.append(now)
            return True
        return False


# =============================================================================
# 13. HASH MAP DESIGN — Core data structure
# =============================================================================
# Used in: HashMap design question, consistent hashing

class SimpleHashMap:
    """Basic hash map with separate chaining."""

    def __init__(self, capacity: int = 16):
        self._capacity = capacity
        self._size = 0
        self._buckets: list[list[tuple]] = [[] for _ in range(capacity)]

    def _hash(self, key: str) -> int:
        return hash(key) % self._capacity

    def put(self, key: str, value: any) -> None:
        idx = self._hash(key)
        bucket = self._buckets[idx]
        for i, (k, _) in enumerate(bucket):
            if k == key:
                bucket[i] = (key, value)
                return
        bucket.append((key, value))
        self._size += 1

    def get(self, key: str) -> any:
        idx = self._hash(key)
        for k, v in self._buckets[idx]:
            if k == key:
                return v
        return None

    def remove(self, key: str) -> bool:
        idx = self._hash(key)
        bucket = self._buckets[idx]
        for i, (k, _) in enumerate(bucket):
            if k == key:
                bucket.pop(i)
                self._size -= 1
                return True
        return False

    def __len__(self) -> int:
        return self._size


hm = SimpleHashMap()
hm.put("name", "Alice")
hm.put("age", 30)
assert hm.get("name") == "Alice"
assert len(hm) == 2
hm.remove("name")
assert hm.get("name") is None


# =============================================================================
# 14. PRODUCER-CONSUMER with BOUNDED QUEUE
# =============================================================================
# Used in: Message queue, Task scheduler, Thread pool

from collections import deque


class BoundedBlockingQueue:
    """Thread-safe bounded queue for producer-consumer pattern."""

    def __init__(self, capacity: int):
        self._capacity = capacity
        self._queue: deque = deque()
        self._lock = threading.Lock()
        self._not_empty = threading.Condition(self._lock)
        self._not_full = threading.Condition(self._lock)

    def enqueue(self, item: any) -> None:
        with self._not_full:
            while len(self._queue) >= self._capacity:
                self._not_full.wait()
            self._queue.append(item)
            self._not_empty.notify()

    def dequeue(self) -> any:
        with self._not_empty:
            while not self._queue:
                self._not_empty.wait()
            item = self._queue.popleft()
            self._not_full.notify()
            return item

    @property
    def size(self) -> int:
        with self._lock:
            return len(self._queue)


# =============================================================================
# 15. INTERFACE SEGREGATION — Small focused interfaces
# =============================================================================
# Used in: Any system where different clients need different capabilities

class Readable(ABC):
    @abstractmethod
    def read(self) -> str: ...


class Writable(ABC):
    @abstractmethod
    def write(self, data: str) -> None: ...


class Seekable(ABC):
    @abstractmethod
    def seek(self, position: int) -> None: ...


class ReadOnlyFile(Readable):
    def __init__(self, content: str):
        self._content = content

    def read(self) -> str:
        return self._content


class ReadWriteFile(Readable, Writable):
    def __init__(self):
        self._content = ""

    def read(self) -> str:
        return self._content

    def write(self, data: str) -> None:
        self._content += data


# Clients depend only on what they need
def print_content(source: Readable) -> str:
    return source.read()


rof = ReadOnlyFile("hello")
rwf = ReadWriteFile()
rwf.write("world")

assert print_content(rof) == "hello"
assert print_content(rwf) == "world"


# =============================================================================
# 16. LISKOV SUBSTITUTION PRINCIPLE — Subtypes must be substitutable
# =============================================================================

class Shape(ABC):
    @abstractmethod
    def area(self) -> float: ...

    @abstractmethod
    def perimeter(self) -> float: ...


class Rectangle(Shape):
    def __init__(self, width: float, height: float):
        self._width = width
        self._height = height

    def area(self) -> float:
        return self._width * self._height

    def perimeter(self) -> float:
        return 2 * (self._width + self._height)


class Circle(Shape):
    def __init__(self, radius: float):
        self._radius = radius

    def area(self) -> float:
        import math
        return math.pi * self._radius ** 2

    def perimeter(self) -> float:
        import math
        return 2 * math.pi * self._radius


# Any Shape works — Liskov holds
def total_area(shapes: list[Shape]) -> float:
    return sum(s.area() for s in shapes)


shapes: list[Shape] = [Rectangle(3, 4), Circle(5)]
assert total_area([Rectangle(3, 4)]) == 12.0


# =============================================================================
# QUICK REFERENCE: Pattern → LLD Problem Mapping
# =============================================================================
#
# | Pattern               | Common LLD Problems                              |
# |-----------------------|--------------------------------------------------|
# | Singleton             | Logger, Config, DB Pool, Cache Manager           |
# | Factory               | Parking Lot, Notifications, Payment Processing   |
# | Strategy              | Pricing, Routing, Compression, Sorting           |
# | Observer              | Stock Ticker, Chat, Order Tracking, Alerts       |
# | State Machine         | Vending Machine, ATM, Elevator, Traffic Light    |
# | Decorator             | Pizza/Coffee Shop, Stream Processing, Logging    |
# | Builder               | Query Builder, Meal Builder, Config, URL Builder |
# | Chain of Resp.        | Expense Approval, Auth, Logging, Middleware      |
# | Iterator              | Pagination, Playlist, File System Traversal      |
# | Composition           | Game Entities, Vehicle Config, UI Components     |
# | LRU Cache             | Cache Design, Browser History, Recent Items      |
# | Rate Limiter          | API Throttling, Login Attempts, DDoS Protection  |
# | HashMap               | Key-Value Store, Caching, Indexing               |
# | Producer-Consumer     | Message Queue, Task Scheduler, Thread Pool       |
# | Interface Segregation | File I/O, Permissions, Multi-role Systems        |
# | Liskov Substitution   | Shape hierarchy, Payment types, Vehicle types    |
#
# INTERVIEW TIPS:
# 1. Start with enums for fixed sets (states, types, roles)
# 2. Use Strategy when behavior varies by type
# 3. Use State when behavior varies by current state
# 4. Use Observer for "when X happens, notify Y"
# 5. Use Factory to decouple creation from usage
# 6. Use Builder for objects with many optional fields
# 7. Use Decorator for stackable optional features
# 8. Prefer composition over inheritance for flexibility
# 9. Keep interfaces small and focused
# 10. Every class should have ONE reason to change
