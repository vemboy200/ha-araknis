"""Diagnostics for the Araknis Networks integration."""

from __future__ import annotations

from dataclasses import asdict
from typing import Any

from homeassistant.components.diagnostics import async_redact_data
from homeassistant.const import CONF_PASSWORD, CONF_USERNAME
from homeassistant.core import HomeAssistant

from .coordinator import AraknisConfigEntry

TO_REDACT = {
    CONF_PASSWORD,
    CONF_USERNAME,
    "mac",
    "serial_number",
    "connected_mac",
    "unique_id",
    # A WAN's address and gateway are public IP addresses.
    "ip_address",
    "gateway",
}


async def async_get_config_entry_diagnostics(
    hass: HomeAssistant, entry: AraknisConfigEntry
) -> dict[str, Any]:
    """Return the entry's settings and what the device last reported."""
    coordinator = entry.runtime_data
    return async_redact_data(
        {
            "entry": entry.as_dict(),
            "info": asdict(coordinator.info),
            "data": asdict(coordinator.data),
        },
        TO_REDACT,
    )
