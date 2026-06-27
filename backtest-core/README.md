# QuantCore

Open source quantitative trading backtesting engine.

## Installation

```bash
pip install quantcore
```

## Quick Start

```python
from quantcore import BaseStrategy, Context, SignalEvent, SignalSide, OrderType

class MyStrategy(BaseStrategy):
    def on_bar(self, ctx: Context) -> list:
        if ctx.bar.close > ctx.bar.open:
            return [SignalEvent(
                symbol=ctx.bar.symbol,
                side=SignalSide.BUY,
                quantity=100,
                order_type=OrderType.MARKET,
            )]
        return []
```

## License

MIT