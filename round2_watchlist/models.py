from dataclasses import dataclass, field


@dataclass
class Alert:
    alert_id: int
    user_id: str
    ticker: str
    target_price: float
    direction: str
    triggered: bool = False


@dataclass
class UserWatchlist:
    user_id: str
    tickers: list[str] = field(default_factory=list)
