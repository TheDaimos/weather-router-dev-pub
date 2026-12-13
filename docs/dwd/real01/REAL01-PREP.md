# WR-DWD-REAL-01-PREP – Installationsvorbereitung

Christian Köhler – ursprünglicher Schöpfer, Projektgründer und Auftraggeber.

Status: **Vorbereitung, keine Installations-/Versions-/Veröffentlichungsfreigabe.**
Ausschließlich `TheDaimos/weather-router-dev-pub@feature/dwd-baseline-repair`.
R12 wird nicht erneut repariert oder fachlich neu bewertet.

## Dauerhaft geschützte technische Referenzen

- Grüner Code: `a93d1a821b1de86083355b8a6b41eed006b4685f`.
- Abgenommene Übergabe: `227b75346fecf446374574b91877926888674f54`.
- Beide vollständigen Git-Identitäten bleiben über Historie, geprüftes R12-Bundle,
  neuen Prechange-Checkpoint und vollständiges Betreiberpaket erhalten. Keine neuen
  Release-Tags, kein Umschreiben bestehender Referenzen. [Identitäten](PROTECTED-REFERENCES.json).

## Tatsächlicher Kandidat

Der reproduzierbare Builder `scripts/dwd_baseline/real01_prep.py` erzeugt
`WeatherRouter-REAL01-PREP-a93d1a8.zip` ausschließlich aus den 184 eingefrorenen
Runtimeblobs des grünen Codes, ergänzt um dessen drei Legaldateien und das neue
Deploymentmanifest. Kein GitHub-Quellarchiv, kein FINAL-Paket, keine Rekonstruktion
des alten Rollbacks. Alle 188 ZIP-Einträge werden nach Erzeugung byteweise gegen
ihre Quellen geprüft; Doppelpfade, LFS-Zeiger und abweichende Dateisätze abgelehnt.
Feste ZIP-Zeitstempel erlauben reproduzierbare Builds. [Kandidaten-/Integritätsnachweis](CANDIDATE.json).

Die Produktidentität bleibt **1.0.3**, Loader **1.0-loader-333**; alle 184 Komponenten
gegen R12 unverändert. Identische Versionsbeschriftung bedeutet bei diesem
PREP-Snapshot nicht identischen historischen 1.0.3-FINAL-Code. Quelle und SHA256
müssen immer mitgeprüft werden. Eine tatsächliche Installation dieses unveränderten
PREP-Kandidaten ist derzeit nicht freigegeben.

## Vorschlag für die spätere gesonderte Versionsfreigabe

| Oberfläche | Vorschlag, noch nicht umgesetzt |
|---|---|
| DEV-Produkt-/Manifestversion | `1.0.4.dev1` |
| Backend-/Frontend-Buildidentität | dieselbe Manifestversion `1.0.4.dev1` |
| Loaderidentität | `1.0-loader-334`, eigene nächste Loadergeneration |
| Cache-/Lab-Frontendrevision | eindeutig `real01-dev1` |
| Consumer-Verträge | unverändert V1/V2, keine Produktversion als Vertragsversion |

Eine spätere Versionsrunde muss alle Versionsoberflächen gemeinsam ändern und
erneut prüfen. Keine Version, kein Loader und kein Cachetoken wurde hier geändert.
Die vorhandenen R12-Versionsprüfungen bleiben für die tatsächliche 1.0.3-Basis gültig.

## DRA V1/V2

Die Baseline enthielt noch kein `deploy-relay.json`. Das neue Manifest beschreibt
ausschließlich Projekt `weather_router`, öffentliche Quelle `weather-router-dev-pub`,
`repository_contents` und den vollständigen Austausch von
`custom_components/weather_router` unter `/config`. Keine Config Entries, `.storage`,
Extensions außerhalb der Runtime oder anderen Integrationen im Schreibbereich.
Schema V1 wird von beiden vorhandenen Engines gelesen. Grenzen: keine Symlinks,
1000 Dateien, 150 MiB. Tatsächlicher Komponentenbestand: 184 Dateien / 4.780.068 Bytes.

`home_assistant_restart` ist eine deklarierte erforderliche Folgeaktion, kein
ausgeführter oder automatisch genehmigter Neustart. DRA muss vor Vorschau/Installation
auf den genauen **PREP-Metadatencommit mit Manifest** auflösen; niemals den älteren
R12-Codecommit ohne Manifest oder einen beweglichen Branch als eingefrorene Quelle
ausgeben. Runtimeidentität zwischen beiden Commits wird vollständig geprüft.

Beide tatsächlichen vorhandenen Enginequellen werden nur lesend importiert. Mit
synthetischem Transport und neuem lokalem Dateisystemziel: Manifestparser,
Inventarisierung aller 184 Payloads, Planung, Vorschau, Staging, Backup, Austausch,
Nachprüfung und Rückfall. Fremder Zielbereich bleibt unverändert. Traversal-/Storage-
Ziele werden abgelehnt. Keine HA-Verbindung, kein echter DRA-UI-/Auth-/VM-Test.
V1 besitzt im geprüften Stand den internen Rollbackpfad, aber keine behauptete
manuelle Restore-API. V2 bietet den geprüften separaten Backup-Restore inklusive
Sicherheitssnapshot. [DRA-Nachweise](DRA-COMPATIBILITY.json).

Zwischenläufe korrigierten ausschließlich Prüfharness-Annahmen: V1-Methodensignatur,
leere Restverzeichnisse nach vollständigem Dateirückfall sowie zu lange lokale
Windows-Testpfade. Keine DRA-Datei geändert. Endgültige Fixtures verwenden kurze
neue Pfade. Kein Windows-Pfadfehler als HA-Linux-Regression ausgegeben.

Die vier installierten Branding-PNGs sind reguläre Git-Blobs. Ihre echten Bytes
wurden am geschützten Codecommit über den von DRA genutzten Raw-Contents-Medientyp
von GitHub abgerufen und gegen SHA256 geprüft. Keine Runtime-LFS-Zeiger. Die 38
LFS-Dateien gehören zur separat mitgesicherten Quell-/Dokumentationshistorie.

## Abhängigkeiten und reale Grenzen

Manifest unverändert: `h5py==3.16.0`, `pyproj==3.8.0`, `astronomy-engine==2.1.19`,
`timezonefinder==8.2.0`; HA-Abhängigkeiten frontend/http/websocket_api unverändert.
Für Linux x86_64/Python 3.12 und 3.13 jeweils zehn Wheels inklusive transitiver
Pakete vollständig aufgelöst, heruntergeladen, CRC/Metadaten/SHA256 geprüft.
[Transport-/Abhängigkeitsnachweis](TRANSPORT-DEPENDENCIES.json).

**Kein Linux-Import-/HA-Dependency-Installationsnachweis.** VM109-Architektur,
HA-Version und Pythonversion noch nicht real ausgelesen; vor Installation muss
Christian diese mit dem passenden Wheelsatz vergleichen. Andere Architekturen
benötigen eigene Auflösung. Wheels nie ungeprüft in HA kopieren; dessen verwaltete
Abhängigkeitsinstallation verwenden. Kein automatischer Download auf HA ausgeführt.

## Bedienung, Installation, Rückfall, Recovery

[Nummerierte Realtestmatrix mit Bedienungsanweisungen](REALTESTMATRIX.md),
[Installations-/Rückfallverfahren](INSTALLATION-ROLLBACK.md), zusätzlich der
[vollständige R12-Realabnahmeplan](../baseline/R12-HA-DEV-REALABNAHMEPLAN.md).
Sämtliche Realzeilen zunächst **NICHT GEPRÜFT**. Originale Installationspakete,
R12-Quellen, LFS, Offline-Prüfumgebung, aktueller Kandidat, Wheels, Anleitungen,
Manifeste, Prüfsummen und neue Nachweise im unabhängigen Betreibertransfer.
[Recovery- und Artefaktnachweise](RECOVERY.json).

Physisch externe Kopie muss Christian durchführen und danach verifizieren; sie
ist hier nur vorbereitet. Keine private Config-/Standort-/HA-Sicherung enthalten.
Tatsächlich installierter Iststand und reale private Konfiguration müssen vor
späterer Installation zusätzlich gesichert und isoliert wiederhergestellt werden.

Nach Abschluss **STOPP**. Keine tatsächliche Produktversionsänderung, keine HA-
Installation, kein Neustart, keine Veröffentlichung, kein Merge und kein DWD-Kern.
PROD VM101 vollständig unangetastet.
