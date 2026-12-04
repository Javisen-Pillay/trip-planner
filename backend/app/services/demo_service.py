from collections import deque
from threading import Lock
from time import monotonic


class DemoRateLimiter:
    def __init__(
        self,
        hourly_limit: int = 5,
        daily_limit: int = 15,
    ):
        self.hourly_limit = hourly_limit
        self.daily_limit = daily_limit
        self.requests: deque[float] = deque()
        self.lock = Lock()
        self.running = False

    def acquire(self) -> bool:
        with self.lock:
            now = monotonic()

            while self.requests and now - self.requests[0] >= 86400:
                self.requests.popleft()

            hourly_requests = sum(now - timestamp < 3600 for timestamp in self.requests)

            if (
                self.running
                or hourly_requests >= self.hourly_limit
                or len(self.requests) >= self.daily_limit
            ):
                return False

            self.requests.append(now)
            self.running = True

            return True

    def release(self) -> None:
        with self.lock:
            self.running = False


demo_limiter = DemoRateLimiter()
