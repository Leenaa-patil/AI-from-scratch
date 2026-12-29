# Simple Cache

A small in-memory cache in Python, built as a learning project.

## Features
- LRU eviction
- TTL expiry
- Thread locking
- Hit/miss stats

## Usage
```python
from cache import Cache

cache = Cache(max_size=100, default_ttl=60)
cache.set("user:1", "Asha")
print(cache.get("user:1"))
```

## Run tests
```bash
pip install pytest
pytest
```

## Limitations
- Works within a single process only
- `ttl=None` uses the default TTL
- `stats()["size"]` may include expired items
- Thread safety is not covered by tests
