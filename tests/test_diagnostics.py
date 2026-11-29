"""Tests for the Araknis Networks diagnostics."""

from __future__ import annotations

from homeassistant.components.diagnostics import REDACTED
from homeassistant.core import HomeAssistant
from pytest_homeassistant.common import MockConfigEntry
from pytest_homeassistant.components.diagnostics import get_diagnostics_for_config_entry
from pytest_homeassistant.typing import ClientSessionGenerator

from .conftest import HOST


async def test_switch_diagnostics(
    hass: HomeAssistant,
    hass_client: ClientSessionGenerator,
    init_integration: MockConfigEntry,
) -> None:
    """Test a switch's diagnostics hide the login and identifiers."""
    result = await get_diagnostics_for_config_entry(hass, hass_client, init_integration)
    entry = result["entry"]
    assert entry["data"]["host"] == HOST
    assert entry["data"]["username"] == REDACTED
    assert entry["data"]["password"] == REDACTED
    assert entry["unique_id"] == REDACTED
    assert result["info"]["mac"] == REDACTED
    assert result["info"]["serial_number"] == REDACTED
    assert result["info"]["model"] == "AN-210-SW-24-POE"
    assert result["data"]["mac"] == REDACTED
    assert result["data"]["cloud_connected"] is True
    port = result["data"]["ports"]["6"]
    assert port["link_up"] is True
    assert port["connected_mac"] in (None, REDACTED)


async def test_router_diagnostics(
    hass: HomeAssistant,
    hass_client: ClientSessionGenerator,
    init_router: MockConfigEntry,
) -> None:
    """Test a router's diagnostics hide its WAN addresses."""
    result = await get_diagnostics_for_config_entry(hass, hass_client, init_router)
    assert result["info"]["serial_number"] == REDACTED
    assert result["data"]["dhcp_pool_size"] > 0
    for wan in result["data"]["wans"].values():
        assert wan["ip_address"] in (None, REDACTED)
        assert wan["gateway"] in (None, REDACTED)


async def test_web_smart_diagnostics(
    hass: HomeAssistant,
    hass_client: ClientSessionGenerator,
    init_web_smart: MockConfigEntry,
) -> None:
    """Test a web-smart switch's diagnostics."""
    result = await get_diagnostics_for_config_entry(hass, hass_client, init_web_smart)
    assert result["info"]["mac"] == REDACTED
    assert "uptime" in result["data"]
