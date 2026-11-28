"""Service for managing ticker watchlists and price alerts."""
from .models import Alert, UserWatchlist


class WatchlistService:
    def __init__(self):
        self.watchlists: dict[str, UserWatchlist] = {}
        self.alerts: dict[int, Alert] = {}
        self._next_alert_id = 1

    def add_ticker(self, user_id: str, ticker: str) -> bool:
        """Add a ticker. Return True if added, False if already present."""
        watchlist = self.watchlists.setdefault(user_id, UserWatchlist(user_id))
        watchlist.tickers.append(ticker)
        return True

    def remove_ticker(self, user_id: str, ticker: str) -> bool:
        watchlist = self.watchlists.get(user_id)
        if watchlist is None or ticker not in watchlist.tickers:
            return False
        watchlist.tickers.remove(ticker)
        return True

    def get_tickers(self, user_id: str) -> list[str]:
        watchlist = self.watchlists.get(user_id)
        return list(watchlist.tickers) if watchlist else []

    def create_alert(self, user_id: str, ticker: str, target_price: float,
                     direction: str) -> Alert:
        alert = Alert(self._next_alert_id, user_id, ticker, target_price, direction)
        self.alerts[self._next_alert_id] = alert
        self._next_alert_id += 1
        return alert

    def evaluate_alerts(self, ticker: str, current_price: float) -> list[Alert]:
        """Return alerts newly triggered by this price update."""
        newly_triggered = []
        for alert in self.alerts.values():
            if alert.ticker == ticker and not alert.triggered:
                if alert.direction == "above" and current_price > alert.target_price:
                    alert.triggered = True
                    newly_triggered.append(alert)
        return newly_triggered

    def delete_alert(self, user_id: str, alert_id: int) -> bool:
        alert = self.alerts.get(alert_id)
        if alert is None:
            return False
        del self.alerts[alert_id]
        return True
