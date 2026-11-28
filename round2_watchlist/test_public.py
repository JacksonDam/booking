from round2_watchlist.service import WatchlistService


def test_add_and_list_ticker():
    service = WatchlistService()
    assert service.add_ticker("u1", "AAPL") is True
    assert service.get_tickers("u1") == ["AAPL"]


def test_remove_ticker():
    service = WatchlistService()
    service.add_ticker("u1", "MSFT")
    assert service.remove_ticker("u1", "MSFT") is True
    assert service.get_tickers("u1") == []


def test_alert_ids_are_distinct():
    service = WatchlistService()
    first = service.create_alert("u1", "AAPL", 200, "above")
    second = service.create_alert("u1", "MSFT", 400, "above")
    assert first.alert_id != second.alert_id
