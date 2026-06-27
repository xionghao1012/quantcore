from abc import ABC, abstractmethod
from datetime import date
import pandas as pd


class DataFeed(ABC):
    @abstractmethod
    def fetch(self, symbol: str, start: date, end: date) -> pd.DataFrame:
        pass

    @property
    @abstractmethod
    def name(self) -> str:
        pass