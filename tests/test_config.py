"""Tests for BenchmarkConfig."""

import pytest

from fastroute_bench.config import BenchmarkConfig, DEFAULT_CONFIG


class TestBenchmarkConfigDefaults:
    def test_default_requests_per_route(self):
        assert DEFAULT_CONFIG.requests_per_route == 10_000

    def test_default_warmup_requests(self):
        assert DEFAULT_CONFIG.warmup_requests == 500

    def test_default_concurrency(self):
        assert DEFAULT_CONFIG.concurrency == 1

    def test_default_output_format(self):
        assert DEFAULT_CONFIG.output_format == "table"

    def test_default_routes_not_empty(self):
        assert len(DEFAULT_CONFIG.routes) > 0

    def test_default_routes_include_root(self):
        assert "/" in DEFAULT_CONFIG.routes

    def test_default_frameworks_empty(self):
        assert DEFAULT_CONFIG.frameworks == []

    def test_default_output_file_none(self):
        assert DEFAULT_CONFIG.output_file is None


class TestBenchmarkConfigValidation:
    def test_valid_config_passes(self):
        config = BenchmarkConfig()
        config.validate()  # should not raise

    def test_invalid_requests_per_route(self):
        config = BenchmarkConfig(requests_per_route=0)
        with pytest.raises(ValueError, match="requests_per_route"):
            config.validate()

    def test_negative_warmup_requests(self):
        config = BenchmarkConfig(warmup_requests=-1)
        with pytest.raises(ValueError, match="warmup_requests"):
            config.validate()

    def test_zero_concurrency(self):
        config = BenchmarkConfig(concurrency=0)
        with pytest.raises(ValueError, match="concurrency"):
            config.validate()

    def test_invalid_output_format(self):
        config = BenchmarkConfig(output_format="xml")
        with pytest.raises(ValueError, match="output_format"):
            config.validate()

    def test_zero_request_timeout(self):
        config = BenchmarkConfig(request_timeout=0.0)
        with pytest.raises(ValueError, match="request_timeout"):
            config.validate()

    def test_valid_output_formats(self):
        for fmt in ("table", "json", "csv"):
            config = BenchmarkConfig(output_format=fmt)
            config.validate()  # should not raise


class TestBenchmarkConfigCustomization:
    def test_custom_routes(self):
        routes = ["/health", "/api/v1/items"]
        config = BenchmarkConfig(routes=routes)
        assert config.routes == routes

    def test_custom_frameworks(self):
        config = BenchmarkConfig(frameworks=["flask", "fastapi"])
        assert "flask" in config.frameworks
        assert "fastapi" in config.frameworks

    def test_instances_have_independent_routes(self):
        c1 = BenchmarkConfig()
        c2 = BenchmarkConfig()
        c1.routes.append("/extra")
        assert "/extra" not in c2.routes
