class LRUCache:

    def __init__(self, capacity: int):
        self.seen = dict()
        self.capacity = capacity
        

    def get(self, key: int) -> int:
        if key not in self.seen:
            return -1
        value = self.seen[key]
        if value != -1:
            del self.seen[key]
            self.seen[key] = value
        return value
        

    def put(self, key: int, value: int) -> None:
        if key in self.seen:
            del self.seen[key]
        self.seen[key] = value
        if len(self.seen)>self.capacity:
            del self.seen[next(iter(self.seen.keys()))]
        
