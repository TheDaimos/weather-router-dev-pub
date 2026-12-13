"""GBIF-specific explicit domain consent; Christian Köhler, project founder."""
from __future__ import annotations

from typing import Any

from .const import (
    CONF_ENABLED_DOMAINS,
    CONF_ENABLED_PROVIDERS,
    CONF_GBIF_DOMAIN_CONSENT,
    CONF_ROUTER_ENABLED,
    DOMAIN,
)


def gbif_options_allow(options: dict[str, Any]) -> bool:
    """Require all global conditions; lists/defaults never imply consent."""
    domains = options.get(CONF_ENABLED_DOMAINS)
    providers = options.get(CONF_ENABLED_PROVIDERS)
    return (
        options.get(CONF_ROUTER_ENABLED) is True
        and options.get(CONF_GBIF_DOMAIN_CONSENT) is True
        and isinstance(domains, (list, tuple, set, frozenset))
        and "biological_hazards" in domains
        and isinstance(providers, (list, tuple, set, frozenset))
        and "gbif_biodiversity" in providers
    )


def require_gbif_access(hass: Any) -> None:
    """Fail closed immediately before a GBIF request, including direct callers.

    Consumer-profile restrictions remain at the requesting consumer boundary.
    A direct provider call has no profile; it cannot bypass these global options.
    """
    entries = hass.config_entries.async_entries(DOMAIN)
    if not entries or not gbif_options_allow(entries[0].options):
        raise PermissionError("GBIF benötigt aktive Router-/Fachbereichs-/Providerfreigaben und ausdrückliche GBIF-Zustimmung")
