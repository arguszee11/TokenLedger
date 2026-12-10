from dataclasses import dataclass
from datetime import datetime


@dataclass(frozen=True)
class LogRecord:
    timestamp: datetime
    provider: str
    model: str
    feature: str
    input_tokens: int
    output_tokens: int
    latency_ms: int
    status: str
    def total_tokens(self) -> int:
        return self.input_tokens + self.output_tokens
