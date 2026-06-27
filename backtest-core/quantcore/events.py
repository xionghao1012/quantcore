from dataclasses import dataclass
from datetime import datetime
from enum import Enum

from typing import Optional


class EventType(str, Enum):
    BAR = "bar"
    SIGNAL = "signal"
    ORDER = "order"
    FILL = "fill"
    START = "start"
    STOP = "stop"


class SignalSide(str, Enum):
    BUY = "buy"
    SELL = "sell"
    CLOSE_LONG = "close_long"
    CLOSE_SHORT = "close_short"


class OrderSide(str, Enum):
    BUY = "buy"
    SELL = "sell"


class OrderType(str, Enum):
    MARKET = "market"
    LIMIT = "limit"


class OrderStatus(str, Enum):
    PENDING = "pending"
    SUBMITTED = "submitted"
    PARTIAL = "partial"
    FILLED = "filled"
    CANCELLED = "cancelled"
    REJECTED = "rejected"


@dataclass
class Event:
    time: datetime


@dataclass
class BarEvent(Event):
    symbol: str
    open: float
    high: float
    low: float
    close: float
    volume: int
    amount: float = 0.0
    event_type: EventType = EventType.BAR


@dataclass
class SignalEvent(Event):
    symbol: str
    side: SignalSide
    quantity: int
    price: float = 0.0
    order_type: OrderType = OrderType.MARKET
    event_type: EventType = EventType.SIGNAL


@dataclass
class OrderEvent(Event):
    symbol: str
    order_id: str
    side: OrderSide
    quantity: int
    filled_quantity: int
    price: float
    status: OrderStatus
    event_type: EventType = EventType.ORDER


@dataclass
class FillEvent(Event):
    symbol: str
    order_id: str
    side: OrderSide
    fill_price: float
    fill_quantity: int
    commission: float = 0.0
    event_type: EventType = EventType.FILL
