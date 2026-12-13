from sortedcontainers import SortedDict

class TimeMap:

    def __init__(self):
        self.store = defaultdict(SortedDict)

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.store[key][timestamp] = value

    def get(self, key: str, timestamp: int) -> str:
        if key not in self.store:
            return ""
        
        timestampes = self.store[key]
        idx = timestampes.bisect_right(timestamp) - 1

        if idx >= 0:
            return timestampes[timestampes.iloc[idx]]
        
        return ""