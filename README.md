# fastroute-bench

A benchmarking tool for comparing HTTP router performance across Python web frameworks.

## Overview

`fastroute-bench` measures and compares routing throughput, latency, and memory usage across popular Python web frameworks such as Flask, FastAPI, Django, Starlette, and Falcon.

## Installation

```bash
pip install fastroute-bench
```

Or install from source:

```bash
git clone https://github.com/yourname/fastroute-bench.git
cd fastroute-bench
pip install -e .
```

## Usage

Run the full benchmark suite:

```bash
fastroute-bench run
```

Benchmark a specific framework:

```bash
fastroute-bench run --framework fastapi --routes 100 --iterations 10000
```

Export results to JSON:

```bash
fastroute-bench run --output results.json
```

Example output:

```
Framework     Req/sec     Avg Latency   Memory
-----------   ---------   -----------   -------
fastapi       42,310      0.23ms        48 MB
starlette     45,890      0.21ms        41 MB
flask         18,540      0.54ms        35 MB
falcon        51,200      0.19ms        30 MB
```

## Requirements

- Python 3.9+
- `httpx`, `pytest-benchmark`, `click`

Dependencies are installed automatically via `pip`.

## Contributing

Pull requests are welcome. Please open an issue first to discuss any significant changes.

## License

This project is licensed under the [MIT License](LICENSE).