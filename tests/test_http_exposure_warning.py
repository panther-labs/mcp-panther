import logging

import pytest

from mcp_panther.server import is_loopback_host, warn_if_http_exposed


@pytest.mark.parametrize(
    "host", ["127.0.0.1", "127.0.0.2", "localhost", "LOCALHOST", "::1", "[::1]"]
)
def test_loopback_hosts(host):
    assert is_loopback_host(host)


@pytest.mark.parametrize(
    "host", ["0.0.0.0", "::", "10.0.0.5", "192.168.1.10", "example.internal"]
)
def test_non_loopback_hosts(host):
    assert not is_loopback_host(host)


def test_warns_on_non_loopback_bind(caplog):
    with caplog.at_level(logging.WARNING, logger="mcp-panther"):
        warn_if_http_exposed("0.0.0.0")
    assert len(caplog.records) == 1
    message = caplog.records[0].getMessage()
    assert "does not authenticate clients" in message
    assert "127.0.0.1:8000:8000" in message


def test_silent_on_loopback_bind(caplog):
    with caplog.at_level(logging.WARNING, logger="mcp-panther"):
        warn_if_http_exposed("127.0.0.1")
    assert caplog.records == []
