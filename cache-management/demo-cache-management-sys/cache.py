import time
import threading
from collections import OrderedDict

class Cache:
    '''threadsafe in memory cache with lru eviction and ttl expiry
    '''

    def __init__(self, max_size=100, default_ttl=60):
      if max_size<1:
         raise ValueError ("max_size must be at least 1")
      self.max_size= max_size
      self.default_ttl= default_ttl
      self._data= OrderedDict()
      self._lock= threading.RLock()
      self.hits=self.misses=0

    def set(self, key, value, ttl=None):
       ttl= self.default_ttl if ttl is None else ttl
       expires_at= None if ttl is None else time.monotonic()+ ttl
       with self._lock:
          self._data[key]= (value, expires_at)
          self._data.move_to_end(key)
          if len(self._data)>self.max_size:
             self._purge_expired()
          while len(self._data)>self.max_size:
             self._data.popitem(last=False)

    def get(self, key, default= None):
       with self._lock:
          item= self._data.get(key) 
          if item is not None:
             value, expires_at= item
             if expires_at is None or time.monotonic()< expires_at:
                self._data.move_to_end(key)
                self.hits +=1
                return value
             del self._data[key]
          self.misses +=1
          return default   
        

    def delete(self, key):
       with self._lock:
          return self._data.pop(key, None) is not None

    def clear(self):
       with self._lock:
          self._data.clear()

    def stats(self):
        with self._lock:
            total = self.hits + self.misses
            return {"size": len(self._data), "hits": self.hits,
                    "misses": self.misses,
                    "hit_rate": self.hits / total if total else 0.0}

    def _purge_expired(self):
        now = time.monotonic()
        expired = [k for k, (_, exp) in self._data.items()
                   if exp is not None and exp <= now]
        for k in expired:
            del self._data[k]


if __name__ == "__main__":
    cache = Cache(max_size=2, default_ttl=1)
    cache.set("a", 1)
    cache.set("b", 2)
    cache.get("a")                  # "a" is now the most recently used
    cache.set("c", 3)               # so "b" gets evicted
    print(cache.get("a"), cache.get("b"), cache.get("c"))  # 1 None 3
    time.sleep(1.1)
    print(cache.get("a"))           # None (expired)
    print(cache.stats())

