import pytest

import cache as cache_module
from cache import Cache


@pytest.fixture
def clock(monkeypatch):
    """Fake clock so expiry tests don't need to sleep."""
    now = [1000.0]
    monkeypatch.setattr(cache_module.time, "monotonic", lambda: now[0])
    return now


def test_set_and_get():
    c = Cache()
    c.set("a", 1)
    assert c.get("a") == 1


def test_missing_key_returns_default():
    c = Cache()
    assert c.get("x") is None
    assert c.get("x", "fallback") == "fallback"


def test_lru_eviction():
    c = Cache(max_size=2)
    c.set("a", 1)
    c.set("b", 2)
    c.get("a")
    c.set("c", 3)
    assert (c.get("a"), c.get("b"), c.get("c")) == (1, None, 3)


def test_overwrite_does_not_evict():
    c = Cache(max_size=2)
    c.set("a", 1)
    c.set("b", 2)
    c.set("a", 10)
    assert (c.get("a"), c.get("b")) == (10, 2)


def test_ttl_expiry(clock):
    c = Cache(default_ttl=60)
    c.set("a", 1)
    c.set("b", 2, ttl=10)
    clock[0] += 11
    assert (c.get("a"), c.get("b")) == (1, None)
    clock[0] += 50
    assert c.get("a") is None


def test_expired_items_purged_before_live_ones(clock):
    c = Cache(max_size=2)
    c.set("live", 1, ttl=100)
    c.set("old", 2, ttl=5)
    clock[0] += 6
    c.set("new", 3)
    assert (c.get("live"), c.get("new")) == (1, 3)


def test_delete_and_clear():
    c = Cache()
    c.set("a", 1)
    assert c.delete("a") is True
    assert c.delete("a") is False
    c.set("b", 2)
    c.clear()
    assert c.get("b") is None


def test_stats():
    c = Cache()
    c.set("a", 1)
    c.get("a")
    c.get("x")
    assert c.stats() == {"size": 1, "hits": 1, "misses": 1, "hit_rate": 0.5}


def test_invalid_size():
    with pytest.raises(ValueError):
        Cache(max_size=0)