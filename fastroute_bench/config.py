"""Benchmark configuration and settings."""

from dataclasses import dataclass, field
from typing import List, Optional


@dataclass
class BenchmarkConfig:
    """Configuration for a single benchmark run."""

    # Number of requests to send per route
    requests_per_route: int = 10_000

    # Number of warmup requests before measuring
    warmup_requests: int = 500

    # Concurrency level (number of concurrent clients)
    concurrency: int = 1

    # Frameworks to include in the benchmark (empty = all)
    frameworks: List[str] = field(default_factory=list)

    # Route patterns to benchmark
    routes: List[str] = field(
        default_factory=lambda: [
            "/",
            "/users",
            "/users/{id}",
            "/users/{id}/posts",
            "/users/{id}/posts/{post_id}",
            "/static/files/{path:path}",
        ]
    )

    # Output format: 'table', 'json', 'csv'
    output_format: str = "table"

    # Optional output file path
    output_file: Optional[str] = None

    # Host for test server
    host: str = "127.0.0.1"

    # Base port (each framework gets host:base_port+index)
    base_port: int = 8700

    # Timeout per request in seconds
    request_timeout: float = 5.0

    def validate(self) -> None:
        """Validate configuration values."""
        if self.requests_per_route < 1:
            raise ValueError("requests_per_route must be >= 1")
        if self.warmup_requests < 0:
            raise ValueError("warmup_requests must be >= 0")
        if self.concurrency < 1:
            raise ValueError("concurrency must be >= 1")
        if self.output_format not in ("table", "json", "csv"):
            raise ValueError("output_format must be one of: table, json, csv")
        if self.request_timeout <= 0:
            raise ValueError("request_timeout must be > 0")


DEFAULT_CONFIG = BenchmarkConfig()
