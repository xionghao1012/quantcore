from dataclasses import dataclass, field
from typing import Dict, List
from .events import BarEvent, SignalEvent, OrderEvent, FillEvent


@dataclass
class Context:
    bar: BarEvent
    positions: Dict[str, int] = field(default_factory=dict)
    cash: float = 0.0
    total_value: float = 0.0


class BaseStrategy:
    name: str = "BaseStrategy"

    def on_init(self):
        pass

    def on_start(self):
        pass

    def on_bar(self, context: Context) -> List[SignalEvent]:
        return []

    def on_order(self, order: OrderEvent):
        pass

    def on_trade(self, fill: FillEvent):
        pass

    def on_stop(self):
        pass