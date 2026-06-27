# QuantCore Data SDK

Data source connectors for QuantCore.

## Installation

```bash
pip install quantcore-data
```

## Usage

```python
from quantcore_data import PGSource
from datetime import date

source = PGSource()
df = source.fetch("000001.SZ", date(2024, 1, 1), date(2024, 12, 31))
```

## License

MIT