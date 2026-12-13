# R10/R11 – vor Implementierung erfasster Änderungssatz

Christian Köhler – ursprünglicher Schöpfer, Projektgründer und Auftraggeber.

Basis: `37ef07a5c99e742703a971ec06468731000eb81d`, ausschließlich
`feature/dwd-baseline-repair`. Neuer Checkpoint `C:/Git/Recovery/WR-DWD-BASELINE-01/R10-R11-prechange-37ef07a`:
Bundle, ZIP und LFS tatsächlich wiederhergestellt; 524 Quelldateien, 183
Runtimekomponenten, 38 LFS-Payloads; Tree `72745e248216bc3d3d7654e7dce79eaf858379fe`.

## Bekannte Abrufpfade

- Consumer V1: `consumer_api.py`, `_runtime_state`, `_candidate_enabled`,
  `websocket_consumer_resolve`, `_resolve_candidate` → `_normalize_raster` →
  GBIF `async_get_map_layer` → `_async_taxon_match` (einziger HTTP-GET im GBIF-Provider).
  Globale Eignung vor Profilfilter; Profil darf keine globale Freigabe ergänzen.
- Consumer V2: Rastermosaik ist ein eigenständiger Niederschlagsvertrag; keine
  biologische GBIF-Fähigkeit in dessen unterstützten Produkten. Feld-/Synoptik-/
  Wind-/Temperaturendpunkte ebenfalls ohne GBIF-Produkt. Generische interne
  Provideraufrufe werden zusätzlich an der GBIF-Providergrenze geschützt.
- Admin: `websocket_api.py`, administrativ geschützter `biological_taxon_layer`
  → `_provider_policy` → `async_get_taxon_layer` → derselbe Taxon-Match.
- Diagnostik: generischer Admin-Providerdiagnosepfad → GBIF `async_diagnostics`
  → derselbe Taxon-Match. Direkter Match-/Map-/Taxon-/Diagnoseaufruf daher zentral sperrbar.
- Extensions: Registry lädt Instanzen; `extensions.py` stellt Routingzustand und
  Routingänderungsbenachrichtigung bereit, enthält keinen eigenen GBIF-HTTP-Pfad.
  Aufrufe der originalen Providerklasse unterliegen deren neuer Schranke.
  Unbekannte private Extensions oder eigene HTTP-Implementierungen nicht überprüfbar.
- Cache/Refresh: GBIF hat keine HTTP-Ergebnis-/Kachelcache- oder periodische
  Refreshimplementierung; `_catalog` ist ausschließlich lokaler Taxonkatalogcache.
  UI-/Consumer-Caches ersetzen die erneute globale Eligibility nicht. Bereits
  früher ausgegebene öffentliche GBIF-Kachel-URLs sind extern nicht widerrufbar;
  nach Widerruf keine neuen autorisierten Deskriptoren/Matchrequests erzeugen.

## Unmittelbar erforderliche Runtimeänderungen

1. `const.py`: additiver boolescher Schlüssel `gbif_domain_consent`, Default false;
   keine Änderungen allgemeiner Aktivierungslisten.
2. `__init__.py`: strikte Validierung, atomare Optionspersistenz, administrativer
   Routingzustand und Setter; fehlend bleibt unbestätigt, keine Zustimmungsmigration.
3. `consumer_api.py`: Schlüssel im Runtimezustand, nur GBIF zusätzlich ungeeignet
   bei fehlender Zustimmung, bestehender Grund `provider_disabled`.
4. `websocket_api.py`: nur Admin-Routingzustand/-Update und GBIF-Policy ergänzen;
   bestehende Adminprüfung erhalten, kein öffentlicher Consumervertrag erweitert.
5. `providers/gbif_biodiversity.py`: zentrale Freigabe vor HTTP und nach Await vor
   Herausgabe eines Deskriptors; keine Änderung von Quelle, Datenformat oder Katalog.
6. `frontend/weather-router-lab-routing.js`: eine verständlich erklärte,
   administrativ gespeicherte und widerrufbare GBIF-Zustimmungscheckbox.
7. Neue `gbif_consent.py`: GBIF-spezifische Prüfung der bestehenden globalen
   Aktivierungsbedingungen und strikter ausdrücklicher Zustimmung; keine globale Schranke.

R11 betrifft ausschließlich `scripts/verify_m2_structure.py`: historische 38
vollständige Modul-/Klassenidentitäten plus genau `opera/OperaProvider`; kein
Runtimeinventar ändern, sonstige Strukturprüfungen erhalten.

## Tests, Gate und Dokumentation

Drei historische GBIF-Tests trennen allgemeines Registrydefault und tatsächliche
Abrufberechtigung durch neue funktionale Consent-Gegenproben. Vorige 115
Prüfidentitäten erhalten; betroffene Gate-/Scope-/Fall-B-Gegenproben mit exakt
genehmigten Ausnahmen fortschreiben. Alte eingefrorene Inventare/Ausnahmelisten
unverändert, neue einzeln verankerte Zielblobs und Scopegegenproben hinzufügen.
GBIF-Tests, Admin-UI-/Persistenzprüfungen und R11-Negativfälle additiv ergänzen.
Weitere sichtbar werdende Strukturfehler nur dokumentieren, nicht pauschal reparieren.

Keine HA-Installation, keine reale Netzwerkprobe, keine irreversible Migration.
Rückfall erfordert Codecheckpoint plus getrennte private Config-Entry-Sicherung;
die additive Option darf bestehen bleiben, alte allgemeine Entscheidungen erhalten.
