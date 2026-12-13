"""Constants for WeatherRouter."""

from typing import Final
from pathlib import Path
import json

from homeassistant.const import Platform

DOMAIN: Final = "weather_router"
NAME: Final = "WeatherRouter"
# Single authoritative backend product version: HA integration manifest.json.
# Do not report the stable API contract identifier as the running product version.
DEV_BUILD_VERSION: Final = str(json.loads(
    (Path(__file__).with_name("manifest.json")).read_text(encoding="utf-8")
)["version"])
INTEGRATION_VERSION: Final = DEV_BUILD_VERSION
DEV_LOADER_REV: Final = "1.0-loader-333"  # Preserve the 333 loader generation from DEV 0.10.330 in FINAL

# Internal Lab/diagnostic API contract.
API_CONTRACT_VERSION: Final = 1

# Separate public Consumer API contract.
CONSUMER_CONTRACT_NAME: Final = "weather_router.consumer"
CONSUMER_CONTRACT_VERSION: Final = 1

CONF_LOG_GIT_TOKEN: Final = "log_git_token"
CONF_LOG_GIT_BRANCH: Final = "log_git_branch"
LOG_GIT_REPOSITORY: Final = "TheDaimos/weather-router-dev"
LOG_GIT_ROOT: Final = ".weather-router/logs"

CONF_REFERENCE_LOCATION: Final = "reference_location"
DEFAULT_REFERENCE_LOCATION: Final = "zone.home"

CONF_ROUTER_ENABLED: Final = "router_enabled"
CONF_SHOW_SIDEBAR_PANEL: Final = "show_sidebar_panel"
CONF_ENABLED_DOMAINS: Final = "enabled_domains"
CONF_ENABLED_PROVIDERS: Final = "enabled_providers"
CONF_CONSUMER_PROFILES: Final = "consumer_profiles"

ROUTER_DOMAINS: Final = {
    "weather": "Wetter",
    "pollen": "Pollen",
    "natural_hazards": "Naturgefahren",
    "civil_protection": "Bevölkerungsschutz",
    "security": "Öffentliche Sicherheit",
    "aviation": "Luftfahrtwarnungen",
    "space": "Sonne & Weltraum",
    "biological_hazards": "Biologische Gefahren & Wildtiere",
}

# Provider-neutral topic taxonomy below the coarse router domains. Topics are
# deliberately not new router domains: they describe what a provider/feed covers
# without multiplying global policy boundaries or breaking Consumer API V1.
ROUTER_TOPIC_GROUPS: Final = {
    "weather": {
        "name": "Wetter",
        "domain": "weather",
        "topics": {
            "precipitation": "Niederschlag",
            "wind": "Wind",
            "clouds": "Wolken",
            "snow_ice": "Schnee / Eis",
            "temperature": "Temperatur",
            "uv": "UV",
            "visibility_fog": "Sicht / Nebel",
            "humidity": "Luftfeuchte",
            "air_pressure": "Luftdruck",
            "dew_point": "Taupunkt",
            "weather_condition": "Wetterzustand",
            "weather_warning": "Wetterwarnungen",
            "satellite_imagery": "Satellitenbilder",
            "weather_model_data": "Wettermodelldaten",
            "lightning_observation": "Blitzbeobachtung",
        },
    },
    "convective_hazards": {
        "name": "Unwetter / Konvektive Gefahren",
        "domain": "natural_hazards",
        "topics": {
            "thunderstorm": "Gewitter",
            "tornado": "Tornado / Windhose",
            "hail": "Hagel",
            "severe_wind": "Starkwind / Downburst",
            "supercell": "Superzelle",
        },
    },
    "hydrology": {
        "name": "Hochwasser & Hydrologie",
        "domain": "natural_hazards",
        "topics": {
            "flood": "Hochwasser",
            "heavy_rain_flash_flood": "Starkregen / Sturzflut",
        },
    },
    "geophysical": {
        "name": "Geophysikalische Gefahren",
        "domain": "natural_hazards",
        "topics": {
            "tsunami": "Tsunami",
            "earthquake": "Erdbeben",
            "volcanism": "Vulkanismus",
            "seismic_activity": "Weitere seismische Aktivität",
        },
    },
    "general_hazards": {
        "name": "Weitere Naturgefahren",
        "domain": "natural_hazards",
        "topics": {
            "disaster_awareness": "Globale Gefahrenlage",
        },
    },
    "tropical_systems": {
        "name": "Tropische Systeme",
        "domain": "natural_hazards",
        "topics": {
            "tropical_systems": "Tropische Systeme",
        },
    },
    "pollen": {
        "name": "Pollen",
        "domain": "pollen",
        "topics": {
            "pollen": "Pollen",
        },
    },
    "space_weather": {
        "name": "Weltraum & Astronomie",
        "domain": "space",
        "topics": {
            "space_weather": "Weltraumwetter",
            "astronomy": "Astronomie",
            "earth_observation": "Erdbeobachtung aus dem All",
        },
    },
    "aviation": {
        "name": "Luftfahrt",
        "domain": "aviation",
        "topics": {
            "aviation": "Luftfahrt",
        },
    },
    "civil_protection": {
        "name": "Bevölkerungsschutz",
        "domain": "civil_protection",
        "topics": {
            "civil_protection": "Bevölkerungsschutz",
        },
    },
    "security": {
        "name": "Sicherheit",
        "domain": "security",
        "topics": {
            "security": "Sicherheit",
        },
    },
    "biological_hazards": {
        "name": "Biologische Gefahren",
        "domain": "biological_hazards",
        "topics": {
            "biological_hazards": "Biologische Gefahren",
        },
    },
}

ROUTER_TOPICS: Final = {
    topic_id: {
        "name": topic_name,
        "group": group_id,
        "group_name": group["name"],
        "domain": group["domain"],
    }
    for group_id, group in ROUTER_TOPIC_GROUPS.items()
    for topic_id, topic_name in group["topics"].items()
}

# All registered standard providers are enabled on fresh 1.0.0 installations.
# Existing Config Entry options continue to take precedence and are not migrated.
# Scientific, licensing, coverage and OPERA service gates remain authoritative.
DEFAULT_ENABLED_PROVIDER_IDS: Final = (
    "open_meteo",
    "open_meteo_pollen",
    "rainviewer",
    "dwd",
    "nasa_gibs",
    "eumetview",
    "met_norway",
    "noaa_nws",
    "noaa_swpc",
    "nasa_iss",
    "nasa_moon",
    "met_norway_astronomy",
    "fmi",
    "smhi",
    "eccc_geomet",
    "jma",
    "ecmwf_open_data",
    "nhc_tropical_cyclones",
    "noaa_tsunami",
    "bmkg_tsunami",
    "bom_tsunami",
    "usgs_earthquakes",
    "smithsonian_volcanoes",
    "usgs_volcanoes",
    "gdacs",
    "glofas",
    "usgs_seismic_events",
    "bbk_mowas",
    "bbk_police",
    "aviation_weather",
    "nina_flood",
    "nina_katwarn",
    "nina_biwapp",
    "gbif_biodiversity",
    "fmi_lightning",
    "eumetsat_mtg_li",
    "noaa_goes_glm",
    "eccc_lightning",
    "opera",
)

DEFAULT_ENABLED_DOMAINS: Final = (
    "weather",
    "pollen",
    "natural_hazards",
    "space",
    "civil_protection",
    "security",
    "aviation",
    "biological_hazards",
)

# Initial discovery is deliberately restricted to Home Assistant people and zones.
# Arbitrary device_trackers are not listed automatically because many installations
# contain a large number of technical trackers. Explicit coordinate/profile support
# can be added later without changing this baseline contract.
LOCATION_DISCOVERY_DOMAINS: Final = ("person", "zone")
LOCATION_DOMAINS: Final = LOCATION_DISCOVERY_DOMAINS

CONF_GBIF_DOMAIN_CONSENT: Final = "gbif_domain_consent"

DEFAULT_OPTIONS: Final = {
    CONF_GBIF_DOMAIN_CONSENT: False,
    CONF_REFERENCE_LOCATION: DEFAULT_REFERENCE_LOCATION,
    CONF_ROUTER_ENABLED: True,
    CONF_SHOW_SIDEBAR_PANEL: True,
    CONF_ENABLED_DOMAINS: list(DEFAULT_ENABLED_DOMAINS),
    CONF_ENABLED_PROVIDERS: list(DEFAULT_ENABLED_PROVIDER_IDS),
    CONF_CONSUMER_PROFILES: {},
}

PLATFORMS: Final = (Platform.SELECT,)
