# DWD-Kern – Schnittstellenpapier, Phase 2a.1

**Christian Köhler – Auftraggeber, ursprünglicher Schöpfer und Projektgründer.**

Stand: 12.12.2026 · Entwurf zur Freigabe · ausschließlich `feature/dwd-core`.
Dieses Papier implementiert und genehmigt keine Vertragsänderung. Maßgeblich sind
[Auftrag, Teil A](CODEX-AUFTRAG-DWD.md) und [Status](STATUS.md).
Phase 2a.2 beginnt erst nach Christians Okay; 2b benötigt zusätzlich die
ausdrückliche Vertragsfreigabe. Kein Tag, Release, PR oder Merge ist Teil dieser Phase.

## 1. Quellenstand und Entscheidungsrang

Alle Codebelege beziehen sich auf die folgenden unveränderlichen Stände. Bei
Widerspruch wird die implementierte Runtime beschrieben; Abweichungen zur
Dokumentation werden gemeldet und hier nicht still korrigiert.

| Kürzel | Repository / geprüfter Commit | Gelesene Quellen |
|---|---|---|
| WR | `TheDaimos/weather-router-dev-pub` @ `7bce350e6a4f3d69eaf9e271eaa7305346600503` | README; `docs/CONSUMER_API_V1.md`, insbesondere §§5/7/8/9/11/13; sämtliche JSON-Verträge und README unter `contracts/consumer_v1/`; `custom_components/weather_router/consumer_api.py`, `consumer_capability_map.json`, `consumer_event_time_policy.py`, `consumer_event_time_policies.v1.json`; `providers/dwd.py`, `providers/hazard_common.py` relativ zum selben Komponentenordner. |
| GR | `TheDaimos/gewitterradar`, `deploy/dev` @ `5798b534dd35f69fc0ba2bf7d8a0d5f0df6b4897` | `custom_components/gewitterradar/frontend/modules/weather/consumer-client.js`, `weather/layer-menu.js`, `map/strikes-warnings.js`. Nur gelesen. |
| WSP | `TheDaimos/EcoWitt_WS90_WeatherStation_Pub`, `review/v3.8-dwd-konzept` @ `1e2a2600949aa698a09d5c29f200cbfd71b52533` | `docs/dwd/KONZEPT-V3.8.md`, `ENTSCHEIDUNGEN-V3.8.md`, `LIVE-CHECK-2026-12-12.json`, `PRUEFBERICHT-PHASE1.md`. Entscheidungen gehen älteren Konzeptvorschlägen vor. |

Öffentliche Code-Einstiege: [WR](https://github.com/TheDaimos/weather-router-dev-pub/tree/7bce350e6a4f3d69eaf9e271eaa7305346600503),
[GR-Client](https://github.com/TheDaimos/gewitterradar/blob/5798b534dd35f69fc0ba2bf7d8a0d5f0df6b4897/custom_components/gewitterradar/frontend/modules/weather/consumer-client.js),
[WSP-Entscheidungen](https://github.com/TheDaimos/EcoWitt_WS90_WeatherStation_Pub/blob/1e2a2600949aa698a09d5c29f200cbfd71b52533/docs/dwd/ENTSCHEIDUNGEN-V3.8.md).

Der private WR-Checkout war nur lesend verfügbar. Sein lokal vorhandener
`origin/deploy/dev` @ `2b38696a5569c642a397d6bc2b6fed4102d768e2` enthält denselben
DWD-Providerblob `753a369fdab9b84bcef1f9b6e44c14c125e6c037` wie WR. Das ist ein
Blobvergleich, keine Behauptung über den aktuellen privaten Remote-HEAD.
`Project-Log-And-Export` wurde nicht geöffnet, sein Zugriff nicht getestet;
kein privater Export war für diese Dokumentationsphase erforderlich oder beauftragt.
Keine privaten Quelltexte oder Diagnosen werden übernommen.

## 2. Abfragefälle aus GewitterRadar

Belegpfade in dieser Tabelle sind relativ zu GRs
`custom_components/gewitterradar/frontend/modules/`. Ein generischer Client ist
kein Beleg für eine bereits fertige fachliche Warnungsoberfläche.

| Fall | Gebiet / Zeit | Beleg und Einordnung |
|---|---|---|
| G01: amtliche Wetterwarnungen als Feed abfragen | Aktueller Kartenausschnitt als `bbox`, ersatzweise Kartenmittelpunkt als `point`, zuletzt `global`; `latest` | **Implementiert:** `weather/consumer-client.js:1260–1299`, Diagnoseknopf „Kartendaten“: `getBounds()`, `getCenter()`, `wanted` mit `weather.warning.official`, Auswahl anhand `spatial_contexts`, Resolve, Ereignisanzahl/Quelle/Alter. Das ist eine Diagnoseanzeige, keine vollständige Darstellung der Originalwarnung. |
| G02: ausdrücklich gewählten Punkt oder globalen Kontext senden | `point` ohne Radius, `bbox` einschließlich Datumsgrenze, `global` ohne zusätzliche Felder | **Generische Clientfähigkeit:** `validateWeatherContext()` und `createWeatherRouterClient().resolve()` (`weather/consumer-client.js:33–38,97–113`). Keine implizite HA-Position; G01 priorisiert das Rechteck. |
| G03: Warnarten/Schwere filtern | Derselbe räumliche Kontext, `latest` | **Generische Clientfähigkeit:** `resolve(...,{eventFilter})` leitet `event_filter` unverändert weiter (Zeile 107). Ein konkret eingeschalteter Nebel-/Winterwarnfilter ist damit nicht belegt. |
| G04: Ereignisse in einem begrenzten Zeitfenster prüfen | Expliziter Kontext, UTC-Fenster, laufende Ereignisse optional, Seiten | **Generische Clientfähigkeit:** `resolveEventWindow()` (Zeilen 112–164), nur nach Katalogfreigabe; kein Nachweis eines DWD-Archivs oder einer eingebauten Warnzeitleiste. |
| G05: Warnfähigkeiten im Ebenenmenü finden | Katalog, kein eigener DWD-Abruf | **Implementiert als Katalog-/Navigationsweg:** `weather/layer-menu.js`, `MAP_RESOURCE_TYPES`, `isWeatherLayerCapability()`, `resourceSummary()`, `family==="warning"`, `data-weather-layer-action="focus"`. Die Zulassung von `hazard_feed` belegt noch keinen vollständigen Warnpolygon-/Textrenderer. |
| G06: Nebel; Frost; Schnee; Glätte/Glatteis/Blitzeis; Gewitter gezielt darstellen | Punkt/Umkreis, Ausschnitt; aktuell und Warnbeginn/-ende | **Neu gewünscht als fachlicher DWD-Ausbau.** G01–G03 bieten Transport, aber keine im geprüften GR-Pfad belegte getrennte Winterwarnungs-UI. Gewitterwarnung bleibt von beobachteten Blitzereignissen getrennt. |
| G07: Straßenverhältnisse/Fahrbahntemperatur | Straßenprognosepunkte im Gebiet, konkreter Vorhersagezeitpunkt/Zeitleiste | **Neu gewünscht:** SWSMOS; kein entsprechender DWD-Consumerfall im geprüften GR-Code. |
| G08: Messwerte 5 cm über Grund, Erdbodentemperatur, Schneehöhe | Je Parameter passende Stationen; Messzeit/Bezugstag | **Neu gewünscht:** CDC; weder Kartenausschnitt noch nächster Punkt macht eine fremde Messstelle zur lokalen Messung. |
| G09: Landkreis, Warnregion, frei gezeichneter Bereich, Bundesland, Deutschland | Benannte Fläche; aktuell oder Prognoseziel | **Neu gewünscht als semantische Gebietsabfrage.** Ein Kartenrechteck ist kein Landkreis; `global` ist keine garantierte Deutschlandgrenze. |

`map/strikes-warnings.js` verarbeitet dagegen Blitzortung-Treffer, Entfernungen und
Warnanimationen. Diese lokale Blitzwarnmechanik wird nicht als amtliche DWD-Warnung
umgedeutet. Discovery → kompatibel → bereit → Katalog → konkretes Resolve bleibt
der Weg; GR erhält keine DWD-URLs, Auswahlregeln oder direkten Python-Imports.

## 3. Bestehender WeatherRouter-Vertrag und tatsächliche Grenzen

### 3.1 Warnungen heute

`consumer_capability_map.json`: `dwd/official_weather_warnings` →
`weather.warning.official`, Strategie `aggregate`, Ressource `hazard_feed`.
Andere freigegebene amtliche Quellen dürfen hinzukommen; der Consumer bestellt
keinen bestimmten Provider. Routing, Profil, Freigaben, Coverage und Fallback
bleiben ausschließlich bei WeatherRouter.

| Frage | Heute darstellbar/filterbar | Grenze |
|---|---|---|
| Nebel | `hazard_types=["fog"]` | Nur tatsächlich gelieferte amtliche Meldungen, keine Sichtweitenmessung. |
| Frost/Kälte | `hazard_types=["cold"]` | Keine garantierte Unterscheidung Bodenfrost/Luftfrost/strenger Frost im öffentlichen Typ. |
| Schnee/Glätte/Glatteis | `hazard_types=["snow_ice"]` | Gemeinsamer Typ; kein eigener Filter `black_ice` oder `flash_freeze`. Originaltext enthält die amtliche Aussage. |
| Gewitter/Blitzgefahr | u. a. `severe_thunderstorm`, `lightning`, `hail` nach tatsächlichem Katalog | Das derzeitige Textmapping kann „GEWITTER“ unter `severe_thunderstorm` einordnen; der Name beweist keine lokal gemessene Stärke. Beobachtete Blitze sind andere Capabilities. |
| Warnstufe | `unknown/minor/moderate/severe/extreme` | Filterwerte dynamisch aus `event_filter_options` beziehen, keine eigene Stufenumrechnung erfinden. |
| Punkt/Rechteck | CAP-Ereignispolygone mit Aussparungen | Fehlende Geometrie wird beim DWD-Punkt-/BBoxfilter ausgeschlossen. Rand außen zählt innen, Lochrand ausgeschlossen gemäß bestehender Punktprüfung. |
| `global` | DWD liefert regionalen Deutschland-Statusbestand innerhalb der Aggregation | Keine weltweite Warnabdeckung und kein formales Staatsgebietsfilter. |

Belege: `providers/dwd.py` Funktionen `_parse_dwd_cap_alert()`,
`_parse_dwd_cap_zip()`, `_filter_dwd_cap_events()`,
`DwdProvider.async_get_hazard_feed()`; `providers/hazard_common.py`
`normalize_hazard_type()`, `point_in_geometry()`,
`geometry_intersects_bbox_strict()`; `consumer_api.py`
`_event_filter()`, `_filter_hazard_payload()`, `_normalize_hazard_feed()`,
`_resolve_aggregate_hazard()`; [Gefahrenkatalog](../../contracts/consumer_v1/hazard-event-types.v1.json).

Ein leerer Feed darf erfolgreich sein. Bei DWD-Punkt/BBox ohne Treffer bleibt
`coverage_status=unknown`; `zero_matches_mean` bedeutet
`no_active_matching_warning_not_outside_coverage`. Ein Treffer belegt
Ereignisrelevanz (`context_match`), keine vollständige Zuständigkeitskarte.
Transporterfolg, Trefferzahl, geometrische Zuordnung, Zuständigkeitsabdeckung
und vollständiger Datenbestand sind getrennte Aussagen.

### 3.2 Zeit: Dokumentationsabweichung bereits im Ausgangsstand

`docs/CONSUMER_API_V1.md` §9 und `resolve.request.schema.json` beschreiben nur
`latest`. Die Runtime unterstützt zusätzlich **bereits**
`events_intersecting_window`: `consumer_api.py:_time_context()`,
`_capability_catalog_row()` und `consumer_event_time_policies.v1.json` erlauben
`weather.warning.official` als `official_warning`. GR prüft diese Werbung vorab.

Aktuelle Grenzen dieser Policy: höchstens 31 Tage Fenster, Ende höchstens fünf
Minuten in der Zukunft, 200 Ergebnisse je Seite, fünf Seiten, maximal 1.000
gescannte Ereignisse; Feedalter standardmäßig 3.600 s, anfragbar 60–14.400 s;
laufende Ereignisse ohne Ende nur mit belegter Aktualisierung, Grenze 21.600 s.
Diese Filterung eines vorhandenen Feeds liefert **kein historisches DWD-Archiv**.
Beim bestehenden DWD-Ergebnis ist insbesondere keine belastbare
`feed_updated_at` zugesichert; Abrufzeit darf sie nicht ersetzen.

`at` und `range` sowie beliebige zukünftige Modellzeitpunkte sind damit weiterhin
kein freigegebener allgemeiner Resolve-Vertrag. Warnbeginn/-ende in einer Meldung
sind unabhängig vom Request-Zeitmodus. Keine Schema-/Dokumentkorrektur in dieser
Phase; als separaten Abstimmungspunkt V04 behandeln.

### 3.3 Originaltreue und Extraktionsgrenze

Der bestehende Parser verwendet `_child_text(...).strip()`, verwirft CAP-Cancel
und nicht-Actual, übernimmt nicht sämtliche Referenzen/EventCodes/Höhenfelder.
Der Consumer-Normalizer erstellt nochmals ein selektives Ereignisobjekt.
Die bisherige Attribution `Deutscher Wetterdienst (DWD)` allein ist kein Nachweis
aller produktbezogenen Rechtevermerke. Das neue Kernmodell braucht deshalb einen
unveränderten Originalbereich **zusätzlich** zur kompatiblen Projektion.
Nicht behaupten, dass V1 heute alle unten vorgeschlagenen Felder durchreicht.

Phase 2a.2 erhält den bestehenden Provider unverändert. Vergleichstests prüfen
seine bisherige Ereignisprojektion; Verbesserungen wie strengere Vollständigkeit,
Originaltext oder DWD-Codezuordnung werden als zusätzliche interne Metadaten und
bewusste Abweichungen geprüft. Eine geänderte öffentliche Gefahrenklassifikation
oder ein Providerwechsel auf den Kern erfolgt erst nach gesonderter Freigabe.

## 4. Vertragsvorschläge – nicht freigegeben, nicht implementiert

Alle V-Nummern brauchen das Breaking-Change-Gate: konkrete Schema-/Semantikdiffs,
Auswirkungsprüfung, unveränderte Altconsumer-Tests plus neue Fixtures,
Christians ausdrückliche Annahme und dokumentierte Migration. Ein permissives
`additionalProperties` ist keine Freigabe neuer öffentlicher Semantik.
`docs/ENTSCHEIDUNGEN.md`, im WSP-Entscheidungstext genannt, existiert im geprüften
WR-Ausgangsstand nicht; dort wird in dieser Phase keine Entscheidung erfunden.

| ID / Vorschlag | GewitterRadar | Aurora | Migration / Abnahme |
|---|---|---|---|
| V01: zusätzliche Kontexte `polygon` und `administrative_area` (Entwurfsnamen); letzterer mit explizitem Schema/ID, Grenzdatenquelle und Revision. Landkreis/Bundesland/Warnzellen nicht gleichsetzen. | Gebietsauswahl erst bei Katalogunterstützung; bisherige Punkt-/BBoxrequests bleiben unverändert. Keine BBox als exakte Verwaltungsgrenze ausgeben. | Keine neue Pflicht; unbekannte Kontexte nicht senden. Aurora-Code wurde nicht auditiert, Auswirkungen sind konservative Annahmen. | Bestehende `point/bbox/global` unverändert; neue Arten nur nach Negotiation. Verifizierte Grenzgeometrie hostseitig in internen Bereich auflösen; kein Lookup allein anhand Namen. |
| V02: `weather.road.surface_temperature.forecast`, `weather.road.surface_condition.forecast` für SWSMOS; `weather.station.near_ground_temperature`, `weather.station.soil_temperature`, `weather.station.snow_depth`; `weather.forecast.point` für MOSMIX. Namensvorschläge, nicht heutige IDs. | Neuer Value-/Reihenrenderer mit Messstelle, Höhe/Tiefe, Modelllauf/Zielzeit/Einheit nötig; keine Umdeutung in Warnfeed. | Additive, standardmäßig ungenutzte Katalogeinträge; mögliche generische Menüs/Filter vor Freigabe im echten Aurora-Client prüfen. | Exakte Value-/Reihenschemas, Quellen-/Zeit-/Coverage-Semantik und Katalogfamilien vor 2b abstimmen. Bei fehlender Capability kontrolliert nicht verfügbar. Kein existierendes Raster als Zahlenersatz nutzen. |
| V03: optionale `winter_semantics` mit `kind` etwa `snow/frost/ice_slipperiness/freezing_rain`, `source_code`, `match_basis`; keine neue bestätigte „Blitzeis“-Beobachtung. | Präzisere Kategorien nur bei belegtem DWD-Code; `snow_ice` bzw. `cold` bleiben Altprojektion. Keine UI-Heuristik aus Luft-/Bodenwerten. | Grobe Typen erhalten; additive Details ignorierbar. Tatsächlicher Parser-/Filtertest vor Freigabe offen. | DWD-Codeverzeichnis vollständig prüfen; 22/82/84/85 aus WSP-Quellen sind Beispiele, kein vollständiges Mapping. Neue Eventfilter ebenfalls separat genehmigen. Keine Umbenennung bestehender Hazard-IDs. |
| V04: Original-CAP-/Lizenz-/Höhenmetadaten und Zeit-Schema-Parität präzisieren; Modellzielzeiten separat entwerfen. | Originalzugang, sichere Textausgabe, vollständige Attribution; Ereignisfenster nur wie tatsächlich beworben. Modellzeitleiste erst nach eigenem Schema. | Bestehende `latest`-Requests und bekannte Felder erhalten; neue Felder ignorierbar, keine strengere Altvalidierung ohne Migration. | Runtime/Schemadifferenz aus §3.2 beheben nur nach Freigabe. Originalblock nicht in bestehende Textfelder hineinmischen. Historische Vollständigkeit und Zukunft nicht aus Eventfenster ableiten. |

`weather.station.air_temperature` und `.precipitation` bleiben mögliche spätere
Ergänzungen, keine verdeckte Ausweitung von V02. BUFR-basierte
`weather.road.surface_observation` bleibt gesperrt bis Decoder-, Qualitäts- und
Herkunftsgate. Aurora wurde nicht geändert und hier nicht als kompatibel getestet.

## 5. Kern-API als interner Entwurf

Bestätigter Ordner: `custom_components/weather_router/dwd_core/`.
Nur relative Imports innerhalb dieses Ordners und Python-Standardbibliothek;
keine HA-, Provider- oder Consumer-Modulimports. Eine spätere Kopie in WSP muss
ohne WR-Paket funktionieren. Dieser Abschnitt beschreibt Typen, keinen Python-Code.

### 5.1 Funktionen und Fetcher

```python
# Vorgeschlagene Signaturen, noch keine implementierte Bibliothek.
def network_targets(products: frozenset[Product]) -> tuple[NetworkTarget, ...]: ...
def plan_requests(products: frozenset[Product], *,
                  stations: tuple[StationRef, ...], limits: Limits) -> tuple[FetchRequest, ...]: ...
async def fetch_product(request: FetchRequest, *, fetcher: Fetcher,
                        validators: Validators | None, limits: Limits) -> FetchResult: ...
def decode_cap(payload: bytes, *, limits: Limits) -> WarningSnapshot: ...
def decode_swsmos(payload: bytes, *, limits: Limits) -> ModelSnapshot: ...
def decode_cdc(payload: bytes, *, product: CdcProduct,
               limits: Limits) -> ObservationSnapshot: ...
def decode_mosmix(payload: bytes, *, limits: Limits) -> ModelSnapshot: ...
def decode_station_catalog(payload: bytes, *, product: Product,
                           limits: Limits) -> tuple[Station, ...]: ...
def select_stations(catalog: tuple[Station, ...], *, area: Area,
                    quantity: Quantity, policy: StationPolicy) -> StationSelection: ...
def filter_snapshot(snapshot: Snapshot, *, area: Area,
                    selection: Selection, now: datetime) -> CoreResult: ...
def project_legacy_warnings(result: CoreResult) -> dict[str, object]: ...

class Fetcher(Protocol):
    async def fetch(self, request: FetchRequest, *,
                    validators: Validators | None,
                    limits: FetchLimits) -> FetchResult: ...
```

`Product` ist eine geschlossene Kennung für CAP-Status-DE, SWSMOS, dessen Katalog,
CDC-Produktgruppen, MOSMIX und dessen Katalog. `FetchRequest` enthält Produkt,
HTTPS-URL aus festem Quellverzeichnis und erlaubte Header, keine beliebige Consumer-URL.
`StationRef` enthält Produktnamespace und öffentliche Stations-ID als String.
Keine Koordinaten oder Benutzerkennung in ausgehenden URLs. Der Punkt wird lokal
gefiltert; CDC-Stationswahl kann aus der angeforderten ID indirekt eine Region
erkennen lassen und wird deshalb ebenfalls vom Opt-in umfasst.

`FetchLimits`: `max_body_bytes`, `timeout_seconds`, `max_redirects`.
Der Host-Fetcher begrenzt den gelesenen Stream bereits **vor** `response.read()`;
Content-Length allein genügt nicht. `FetchResult` enthält Status 200 oder 304,
Body (nur bei 200), erfolgreiche Prüfzeit `checked_at`, Abrufzeit `fetched_at`
bei neuem Body, ETag/Last-Modified und optional `retry_after_seconds`.
304 erfordert einen vorhandenen passenden Host-Snapshot, sonst erneuter Abruf ohne
Validator; kein Decode eines leeren Bodys. Validatoren sind kein Datenzeitstempel.
Eine Operation führt genau einen begrenzten Versuch durch, kein interner Retry.
Nur freigegebene HTTPS-Hosts/Redirects, Zertifikatsprüfung an, keine Credentials.
`asyncio.CancelledError` wird durchgereicht; der Kern schließt keine Host-Session.

Alle Decode-/Filterfunktionen sind deterministisch, mutieren Eingaben nicht und
verwenden keine Systemuhr. `fetch_product` ist die ausdrücklich seiteneffektbehaftete
I/O-Grenze. Dekompression/XML/CSV läuft hostseitig im Executor mit Arbeitsbudgets;
ein asyncio-Timeout beendet keinen unbegrenzt laufenden Parserthread.
Kein Timer, globaler Cache, Poller, HA-Objekt oder Import-Side-Effect im Kern.

### 5.2 Fehler und Ergebnisstatus

`DwdCoreError(code, product, retryable)` ist die Basis ohne private Payload im Text.
Vorgeschlagene Unterklassen: `InvalidAreaError`, `UnsupportedProductError`,
`FetchError` (DNS/TLS/Netz/HTTP), `FetchTimeoutError`, `RateLimitedError`
(Retry-After), `ProductMissingError`, `PayloadTooLargeError`,
`DecodeError`, `IncompleteSnapshotError`, `LimitExceededError`.
HTTP 429/5xx sind wiederholbar nach Hostpolicy, 404 ein Produktfehler,
ungültige Kontexte nicht wiederholbar. Keine Exception wird als leere Warnliste
ausgegeben; kein Netzfehler wird als „außerhalb Abdeckung“ interpretiert.

Ein vollständig lesbarer Bestand kann `ready` mit null passenden Warnungen liefern.
Einzelne fehlende Messwerte erzeugen `partial` mit Qualitätsgründen. Beschädigtes
CAP/fehlende Archivmitglieder verhindern dagegen die Übernahme als vollständiger
neuer Status: Fehler plus letzter guter Hoststand, keine falsche Entwarnung.
Deterministische Filterberichte dürfen unzuordenbare Ereignisse zählen; sie
bestätigen keine Warnfreiheit. Stale und disabled sind Hostbewertungen.

### 5.3 Gebietsobjekt und Auswahl

`Area` trägt `kind`, undurchsichtige `reference` und `revision`, WGS84/GeoJSON
`[lon,lat]`, optionale Höhe in Metern. Strikt validieren: bool/NaN/Inf sind keine
Koordinaten; null fehlt, numerische Null ist gültig; Süd ≤ Nord, Datumsgrenze
bei West > Ost. Höhendatum muss bekannt sein oder bleibt ungeklärt.

| Interne Art | Felder / Bedeutung |
|---|---|
| `point` | latitude, longitude; optional `station_search_radius_m` für Stationssuche, Vorschlag 50.000 m; Warnungen gelten exakt am Punkt, nicht im Stationssuchkreis. |
| `bbox` | west, south, east, north; Auswahl über Schnittmenge, Aussparungen beachten. |
| `polygon` | Polygon/MultiPolygon mit Löchern, Grenzrevision; frei gezeichnet oder hostseitig aufgelöst. Nicht als neue V1-Art veröffentlichen. |
| `administrative_area` | namespace, ID, Grenzquelle/-revision und verifizierte Geometrie oder explizit belegte Warnzellenmenge. Landkreis/Bundesland/Warnregion sind unterschiedliche Namespaces. Fehlende Zuordnung → `area_unresolved`. |
| `country` | Code `DE`, geprüfte Grenzgeometrie oder deklarierter bundesweiter Produktumfang. Ereignisfeed-Umfang belegt keine vollständige Stationsversorgung des Landes. |
| `global` | Bestehender Provideraufruf ohne lokalen Filter; Ergebnis behält regionalen Produktumfang. Kein Synonym für weltweite Coverage. |

Stationsauswahl je Parameter/Netz, nicht eine gemeinsame ID für CDC/MOSMIX/SWSMOS.
Innerhalb einer Fläche nur tatsächlich zugehörige Stationen; am Punkt Suche mit
klarer Entfernung/Höhe und stabiler Distanz-/ID-Sortierung. Keine automatische
Radiusausweitung; kein Treffer → `no_suitable_station`. Vorschlag maximal drei
Kandidaten je Punkt/Größe. Fehlwerte/inaktive Stationen und tatsächliche Lieferung
prüfen, keine wissenschaftliche Repräsentativität aus Distanz allein versprechen.
Warnzellenlisten ohne aktuelle Grenzbelege reichen nicht für Punktzuordnung.

`Selection`: Größen, optional Hazard-/Severityfilter nach vorhandenem Katalog,
explizites Zeitfenster oder Modellzielzeit, Limit und Sortierung. Das ist eine
**interne** Filterbeschreibung, keine Freigabe von `at/range` im Consumervertrag.
Warnintervall: Beginn aus belegtem onset/effective, Ende expires; fehlende Werte
bleiben unbekannt, abgelaufene Warnungen nicht aktuell. Originalzeiten erhalten.

### 5.4 Ergebnisobjekte, Zeit und Einheiten

`CoreResult` trägt `schema_version` (interner Entwurf 1), `source_class`
(`warning/observation/model`), `product_id`, `area_ref/revision`, `status`,
`items`, `coverage`, `completeness`, `diagnostics` (nur Zähler/Codes) und
`fetched_at/checked_at`. Kein öffentliches V1-Response-Envelope im Kern.
Der spätere WR-Adapter projiziert auf den echten Vertrag, WSP auf sein Modell.
Ältere WSP-Entwürfe mit `forecast/derived` werden hier nicht als WR-Klassen eingeführt:
Vorhersage ist `model`, WSP-Ableitungen bleiben außerhalb des Kerns.

Jedes Element führt `id`, `source_class`, `product_id`, passende Datenzeit,
`provenance` und `quality`; keine Datenzeit aus Abrufzeit erfinden.
`provenance`: Bereitsteller, produktbezogene secret-freie Quell-URL, Lizenz-URL,
`attribution[]` mit Text, Rolle, Copyright und Bearbeitungshinweis.
UTC als aware datetime intern, ISO 8601 mit `Z` bei Serialisierung;
lokale Zeitzone/DST nur im Host anzeigen. Tagesdatum mit dokumentiertem
Quellzeitbezug zusätzlich erhalten, nicht als heutiger Livewert ausgeben.

| Art | Pflichtinhalt und Semantik |
|---|---|
| `warning` | Stabile ID inkl. Produktstrategie/CAP-Identifier; heutiger `hazard_type`, severity, urgency, certainty, sent/effective/onset/expires, Geometrie mit Löchern, Warnzellen. `original` hält unverändert event/headline/description/instruction, Sprache, Status/msgType/Referenzen/EventCodes/Parameter, Rechte und Höhenangaben samt Rohzeiten. XML-Dekodierung ohne Texttrimmen, Umschreiben oder Rekonstruktion; Rohbytes optional hostseitig. Altprojektion kann bisheriges Trimmen separat reproduzieren. Höhe/ceiling in Fuß erhalten und Umrechnung in m kennzeichnen; fehlende Höhe → ungeklärte Höhenrelevanz. |
| `observation` | `station` mit Namespace/ID/Name/Position/Höhe, Entfernung zum Abfragepunkt falls vorhanden; `quantity`, `value` Zahl oder null, `unit`, `observed_at` oder belegtes Intervall/Bezugstag; Sensorhöhe über Grund und Messtiefe unter Grund getrennt; QN/Quellflags, vorläufig/missing und Missing-Grund. IDs einschließlich führender Nullen erhalten. |
| `model` | Prognosepunkt/Produkt, Lauf-ID/`issued_at`, `valid_at`, Intervall/Statistik je Größe, Zahl oder null, Einheit, Quellparameter und Qualität. `issued_at` ist keine Messzeit; keine neue Lauf-ID für alte Werte. SWSMOS `RC` als dokumentierter kategorialer Code mit Definition, keine erfundene Wahrscheinlichkeit; Straße/Brücke und Inaktivstatus im Stationskontext. |

Kanonische Größen: Temperatur `°C` (MOSMIX Kelvin minus 273,15, Bearbeitung
ausweisen), Schneehöhe `cm`, Höhe/Tiefe/Entfernung `m`, Niederschlagsintervallhöhe
`mm` Wasseräquivalent. RC ist dimensionsloser Kategoriencode. Quellwert/-einheit
und Umrechnung bleiben nachvollziehbar. `-999`, `-`, `---`, leere/fehlende Felder
werden produktbezogen null, nie Nullmessung; 0 bleibt 0. Fehlende Spalten,
abweichende Reihenlängen und unbekannte Codes nicht still interpolieren.
10-Minuten-/Stunden-/Tageswerte unterscheiden; Erdboden/Schnee können regulär
vom Vortag stammen. Nur disjunkte vollständige Niederschlagsintervalle gleicher
Station/Quelle summieren; keine stündliche Addition überlappender 6-h-Fenster,
kein Schneewasseräquivalent als Schneehöhe und kein Eingriff in lokale Zähler.

`coverage` trennt `product_scope`, `authority_status`
(`unknown/regional_declared/event_match_proven/outside_proven`),
`spatial_match` (`matched/no_match/unresolved`) und `evidence` mit Quelle/Revision.
`completeness` enthält vollständiger Download/Parserbestand, verarbeitete/fehlende
Mitglieder, ausgewählte/liefernde Stationen, `truncated` und Fortsetzungsbedarf.
Das sind interne Entwurfsfelder; bestehendes `coverage_status` wird ausschließlich
im Legacy-Adapter wie bisher abgebildet. Leere/abgeschnittene Listen beweisen
keine landesweite Vollständigkeit.

Unveränderte Daten: **Quelle: Deutscher Wetterdienst**. Abgeleitete/umgerechnete
Daten: **Datenbasis: Deutscher Wetterdienst, eigene Bearbeitung**, konkrete
Bearbeitung nennen. CC BY 4.0 und mitgelieferte Drittvermerke wie GeoBasis/BKG
beibehalten. Amtliche Originaltexte nicht übersetzen, kürzen oder durch eigene
Modalwörter ändern. BUFR später zusätzlich **Datenquelle: BMVBS und
Straßenbauverwaltungen der Länder.** Kein DWD-Logo und keine Fremdbilder.
Rechtsbefund aus den WSP-Belegen übernommen, kein erneuter Rechts-/Livecheck
in dieser Phase; vor öffentlicher Auslieferung erneut prüfen.

### 5.5 Grenzen: vorgeschlagen, vor Implementierung zu bestätigen

MiB = 1.048.576 Bytes. Produktgrößen aus WSP sind einzelne Recherchebeispiele,
keine zugesicherte Maximalgröße. Überschreitung ist ein Fehler/Teilstatus mit
letztem guten Stand, nie ein still gekürzter vollständiger Snapshot.

| Budget | Entwurf / Abgrenzung |
|---|---|
| CAP | 16 MiB übertragen, **25 MiB entpackt**, maximal 5.000 Mitglieder wie bestehender Provider; je Mitglied höchstens 4 MiB. Das ältere WSP-Konzept schlug 64 MiB entpackt vor; zunächst keine stillschweigende Lockerung der WR-Grenze. |
| CDC je Stationsdatei | 8 MiB übertragen / 32 MiB entpackt; höchstens 200.000 Zeilen je Datei. |
| SWSMOS national | 16 MiB komprimiert / 128 MiB entpackt; höchstens 1.000.000 Zeilen und 5.000 Punkte. Recherche: rund 2,3/26,3 MB, 310.119 Zeilen. |
| MOSMIX national | Vorläufig 64 MiB komprimiert / 512 MiB entpackt; 10.000 Punkte, 500 Zielzeiten, 128 Parameter. Streaming, keine volle Objektmatrix im RAM. **Unvalidierter Vorschlag:** MOSMIX_S überschritt das alte 30-MB-Recherchelimit; vollständiger bundesweiter Decode fehlt. |
| Stationskatalog | 8 MiB übertragen / 32 MiB entpackt, 50.000 Einträge. |
| HTTP | 20 s je Request, höchstens zwei Redirects auf erlaubte HTTPS-Hosts; Host begrenzt einen Produktzyklus auf 120 s und maximal zwei gleichzeitige Transfers. Kein Retry im Kern. |
| Arbeits-/Ergebnisbudget | Parseauftrag maximal 60 s kooperativ geprüft, 512 MiB zusätzlicher Arbeitsraum als zu messendes Ziel; je Abfrage höchstens 10.000 normalisierte Elemente, Punktfall höchstens drei Stationskandidaten je Größe. Umfangreicher Bedarf wird explizit paginiert oder abgelehnt, nicht als vollständig ausgegeben. |
| Geometrie | 200.000 Stützpunkte je Abfragegebiet, maximal 1.000 Ringe; ungültig/zu groß → Eingabefehler, keine heimliche BBox-Näherung. |

ZIP/BZIP2 begrenzt streamen, CRC und tatsächliche entpackte Bytes prüfen;
keine Pfadextraktion, externen XML-Entitäten/DTD oder unbeschränkte Rekursion.
Fehlerhaftes CAP-Mitglied gegenüber Legacy separat melden, atomare Übernahme
sperren. Parserlaufzeit/Arbeitsspeicher sind zu messen, keine erfüllten SLA.
Die öffentliche V1-Ausgabe hat weiter ihre bestehenden Limits (DWD standardmäßig
250, maximal 1.000 Events; Ereignisfenster §3.2); interne Budgets erweitern sie nicht.

## 6. Host-Verantwortung und WSP-Punktfall

WeatherRouter besitzt die einzige Providerentscheidung. WSP nutzt den kopierten
Kern eigenständig, ohne WR-Laufzeitabhängigkeit. Pro Host/Product genau ein
Abrufbesitzer: bundesweite CAP-/SWSMOS-/MOSMIX-Pakete einmal laden und danach für
alle Gebiete lokal filtern; CDC nur für ausgewählte Stationen. Eine zweite Karte
startet keinen zweiten Poller. Keine größere DWD-Last allein durch Kartenzoomen.

Der Beschluss zu nationalem MOSMIX ersetzt den älteren Vorschlag kleiner
MOSMIX_L-Einzelpunktdownloads. Welche Sammelvariante die benötigten Parameter
enthält und mit den Budgets tatsächlich funktioniert, bleibt vor 2a.3 zu prüfen.
Kein stiller Rückfall auf Einzelpunktabrufe, falls das Sammelprodukt zu groß ist.

| Hostaufgabe | Vorschlag / verbindliche Grenze |
|---|---|
| Takt/Freshness | CAP Prüfung 60 s; CDC aktuell 10 min; Boden/KL bedingte Prüfung 6 h; SWSMOS stündlich, MOSMIX Prüfung 30 min; Katalog täglich. Startwerte aus WSP, keine DWD-SLA. WR stimmt sie mit Kontaktbudgets ab. |
| Cache | Host-Singleflight nach Produkt/Strategie/Sprache/Station/Run/Parserrevision, atomare neue Snapshots; Validatoren, LRU und Gesamtbytebudget hostseitig. Räumliche Projektion zusätzlich mit Gebietsrevision. |
| Alter | Mess-/Ausgabe-/Ziel-/Abruf-/Prüfzeit getrennt. CAP erfolgreicher 304 hält Prüfung frisch, nicht Text neu; >5 min Verzögerung, >15 min keine aktuelle Entwarnung als WSP-Startvorschlag. CDC aktuell >60 min alt, Boden/KL >48 h ab Datenende; SWSMOS Lauf >2 h alt/>3 h keine neuen Ableitungen, MOSMIX >8 h/>12 h. Alles noch fachlich abzunehmen. |
| Fehler/Lifecycle | Backoff/Retry-After, Abbruch alter Requests, Executor, unload/reload, letzte gute Daten ausdrücklich alt; keine alte aufgehobene Warnung mit neuem Snapshot mischen. Geteilte HA-Session nicht schließen. |
| Freigaben | Ohne Opt-in keine DWD-Requests. WR respektiert Router/Domain/Provider/Profile; WSP einmaliges Admin-Pop-up (Adminregel bisher Annahme) mit drei Schaltern: amtliche Warnungen, Straßenverhältnisse, Stationsdaten. Wahl installationsweit änderbar. MOSMIX-Zuordnung zu diesen Schaltern ist offen. Quelle aus beendet Tasks/Ableitungen, Kachel aus ist reine Darstellung. |
| Netzziele | Kern meldet Daten: `opendata.dwd.de:443`, HTTPS, Produktzweck, erforderlich nur für aktiviertes Produkt. `www.dwd.de:443` für benötigte Kataloge nur bedingt erforderlich; reine Quellen-/Lizenzlinks lösen keinen Hintergrundabruf aus. `maps.dwd.de`/`brz-maps.dwd.de` bleiben vorhandene WR-WMS-Ziele, werden nicht Kern-Pflicht. Struktur kompatibel zu `network_targets`: purpose/scheme/host/port/target_type/required/capabilities/note, ohne Import von `NetworkTargetInfo`. |

WSP baut intern `Area.point` aus validierten HA-Serverkoordinaten, optionaler Höhe
und Standortrevision. Keine Person, keine Ersatzstadt, kein `zone.home` als stiller
Fallback. Warnungen prüfen exakt den Punkt; Suchradius nur für Stations-/Prognosewahl.
Die HA-Zeitzone gehört zur Darstellung, nicht zur Stationsidentität. Eine neue
Standortrevision verwirft verspätete Ergebnisse der alten Revision. Keine
Koordinaten in öffentliche Logs/Recorder/Fixtures. Spätere Kernübernahme erst von
einem ausdrücklich freigegebenen öffentlichen **Tag plus Commit** mit Herkunft in
README/CHANGELOG; dieser Auftrag erzeugt keinen Tag.

## 7. Teststrategie und spätere Abnahme

### 7.1 Deterministisch ohne Netz

1. Import des isoliert kopierten Kernordners ohne HA/WR; keine Timer, Netzaufrufe
   oder globalen mutable Caches. Fake-Fetcher mit begrenztem Stream/Clock.
2. Synthetische CAP-Fälle für Nebel, Frost/strengen Frost, Schnee, Glätte,
   Glatteis und Gewitter; DE-Auswahl, Actual/Test/Exercise, Alert/Update/Cancel,
   Referenzen, Vorabinformation, abgelaufene/zukünftige Meldung, fehlende Zeiten.
   Vergleich derselben Fixtures gegen bestehende Providerprojektion; keine
   alten Prüfungen ändern. Originaltext einschließlich Whitespace und Rechte
   separat prüfen; keine Umklassifikation als beiläufige Extraktion.
3. Punkt außen/innen/Rand/Lochrand, MultiPolygon/Inseln, BBox-Schnitt, Datumsgrenze,
   administrative Revision/fehlende Zuordnung, Höhen in Fuß, fehlende Geometrie.
   Nulltreffer mit Coverage unknown; kein Stillsetzen auf „warnfrei“ bei Fehler.
4. CDC: führende Nullen/verschiedene Netze, QN, -999/0/fehlende Spalte, Messhöhe
   versus Tiefe, Vortag und UTC/DST, Reihenlücken/Stationswechsel, keine erfundenen
   Regen- oder Schneesummen. Auswahl ohne Radiusausweitung.
5. MOSMIX/SWSMOS: IssueTime/valid_at, Kelvinumrechnung, Namespace, Fehlwerte und
   Reihenlängen; CSV nach Header einschließlich Lat/Lon, Katalog mit Dezimalkomma/
   cp1252/CRCRLF. RC trocken bei negativer TS ergibt keine bestätigte Glätte.
6. Lokaler Fake-HTTP/Fetcher: 200/304 ohne/mit Cache, 404/429/5xx, Retry-After,
   DNS/TLS/Timeout/Cancel, Redirectverstoß, beschädigtes XML/ZIP/CRC, Bomben und
   Byte-/Zeilen-/Geometriegrenzen. Kein Teilbestand als neuer voller Warnstatus.
7. Hosttests später: Opt-in aus = null Requests/Timer; mehrere Karten/Abfragen =
   ein Transfer, unload/reload ohne Leck, Revision gegen verspätete Antworten,
   deny-only Profile, kein direkter DWD-Fallback eines gesperrten Consumers.
   GR/Aurora echte Altrequests nach Vertragsfreigabe; WSP kopiertes Paket separat.

Öffentliche Fixtures ausschließlich künstlich oder ausdrücklich geprüfte öffentliche
DWD-Beispiele ohne privaten Standortbezug, samt Quelle/Lizenz/Hash. Keine privaten
CAP-Ausschnitte oder Stationswahl aus HA exportieren. Keine aktuellen Warnereignisse
als Voraussetzung für grüne Tests. BUFR nur Struktur-/Ablehnungstest bis eigenem Gate.

### 7.2 Optionaler Live-Smoke und Nachweise

Separater, ausdrücklich aktivierter Lauf mit festem Byte-/Zeit-/Kontaktbudget;
keine Voraussetzung der Offline-CI. Öffentlicher produktweiter Smoke ohne
Benutzerstandort protokolliert nur Produkt/UTC/HTTP/Bytes/Hash/Decoderstatus.
Keine Behauptung kontinuierlicher Abdeckung aus einem Abruf. Echte Ortsabfragen
und Diagnosen ausschließlich nach Christians Bestätigung in
`TheDaimos/Project-Log-And-Export`, `exports/weather-router/…`, Exportstandard V1;
keine Rohkoordinaten/Tokens im öffentlichen Repository.

In **dieser** Phase wurden keine DWD-Liveabrufe, Kern-Parser-/Browser-/HA- oder
Gerätetests durchgeführt. Die 70 Analyseprüfungen im WSP-Liveprotokoll sind frühere
Recherchebelege, keine neuen Tests dieses Kerns. Ausgeführte Dokumentationsprüfung
und unveränderte Routingtests stehen im [Prüfbericht](PRUEFBERICHT-2a.1.md).
Kein installierbares ZIP oder UI-Demo: Es gibt ausschließlich ein Papier, keine
neue Runtime. Spätere Produktlieferung braucht eigene ausgeführte QA/Artefakte.

## 8. Offene Fragen an Christian

1. **Freigabe 2a.2:** Ist der Kernordner und die Trennung aus Legacy-Projektion,
   unverändertem CAP-Originalbereich und strenger atomarer Übernahme so akzeptiert?
   Bestehender Provider und Consumervertrag bleiben in 2a.2 unverändert.
2. **Gebiete:** V01 mit geprüften Grenzrevisionen als späteren Vertragsentwurf
   weiterverfolgen? Ohne Grenzquelle zunächst nur vorhandene Punkt-/BBox-/globale
   Pfade; kein Landkreisersatz durch Rechteck und keine erfundene Coverage.
3. **Winterwarnungen:** V03 als additive Präzisierung unter Erhalt `snow_ice/cold`
   ausarbeiten, oder zunächst ausschließlich Originaltext plus grobe Typen?
   Eigene Glatteis-/Blitzeisableitungen bleiben fachlich gesperrt.
4. **MOSMIX und Ressourcen:** Welches nationale Sammelprodukt soll vor 2a.3
   vollständig hinsichtlich Parameter/Größe geprüft werden? Sind die vorläufigen
   Budgets aus §5.5 sowie 50-km-Suche/maximal drei Punktkandidaten akzeptabel?
5. **MOSMIX-Opt-in:** Welcher der drei beschlossenen WSP-Schalter steuert MOSMIX,
   oder soll dessen Zustimmung separat behandelt werden? Bis zur Entscheidung
   keine automatische Aktivierung aufgrund eines anderen Schalters.
6. **Vertragsgate 2b:** V02/V04 einschließlich Runtime-/Schema-Zeitabweichung und
   Original-/Lizenzdurchreichung separat freigeben lassen? Vor Umsetzung müssen
   Aurora- und GR-Altconsumer tatsächlich geprüft und die Entscheidung im WR-Repo
   dokumentiert werden. Dieses Papier erteilt keine Freigabe.

**STOPP 2a.1:** Nach Dokumentationsprüfung und Commit/Push ausschließlich auf
`feature/dwd-core` warten auf Christian. Kein Beginn von 2a.2/2a.3/2b/2c/2d.
