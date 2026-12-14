# WR-DWD-REAL-01-BUILD – versionierter DEV-Installationskandidat

Christian Köhler – ursprünglicher Schöpfer, Projektgründer und Auftraggeber.

Ausschließlich `TheDaimos/weather-router-dev-pub@feature/dwd-baseline-repair`.
PREP technisch abgenommen, bestätigte Übergabe
`9ef2890534e6a7c6f0b4c4941c438c24fdd2c8d5`.
Geschützte technische Referenzen `a93d1a821b1de86083355b8a6b41eed006b4685f`
und `227b75346fecf446374574b91877926888674f54` bleiben unverändert erhalten.

## Bestehender privater DRA-Kanal – vor Versionierung geprüft

[Kanal-/Versionsnachweis](CHANNEL-CHECK.json). Tatsächlicher Remote-HEAD des
empfohlenen privaten `deploy/dev` ist `850c3542a8b3b181edc5837205bbeb374ed72eab`,
Produktversion `0.10.330`, Loader `0.10-loader-333`. Die lokale private Arbeitskopie
war älter; nur Remote-Tracking gelesen/aktualisiert, kein Checkout, kein privater
Branch/Arbeitsbaum geändert. Keine privaten Quellen in öffentliche Repositories
oder Pakete übernommen. Keine private Action und keine HA-Verbindung.

Keine Kollision der vorgesehenen Identität mit dem tatsächlich empfohlenen Kanal
oder den geprüften benannten Versionsreferenzen. `1.0.4.dev1` und
`1.0-loader-334` ausgewählt. Vorhandener tatsächlicher DRA-Zahlenvergleich stuft
Produkt und Loader gegenüber Kanal0.10.330 sowie Basis1.0.3/Loader333 als Upgrade ein.

**Grenze des bestehenden DRA:** Dieser Vergleich ist numerisch, nicht PEP440-aware.
`1.0.4.dev1` kann darin über einem späteren FINAL `1.0.4` liegen. Das ist keine
neue Regression dieser Versionierung, wird aber ausdrücklich nicht als korrekte
automatische Zukunftspromotion dargestellt. Spätere Promotion/Rückfall muss Version
und SHA bewusst prüfen. DRA wurde weder geändert noch umgangen; privater Kanal
und dessen Empfehlung bleiben unverändert. Tatsächlich installierte HA-/DRA-Version
weiterhin erst bei späterer Realabnahme verifizieren.

## Ausschließlich genehmigte Metadaten

| Datei | Änderung |
|---|---|
| `manifest.json` | Produktversion `1.0.4.dev1`, restliche Metadaten/Abhängigkeiten unverändert |
| `const.py` | Loader `1.0-loader-334`; manifestbasiertes Backend unverändert |
| `frontend/weather-router-lab.js` | Buildidentität `1.0.4.dev1` |
| `frontend/weather-router-lab-dev-loader.js` | Buildidentität, Loader334 und Ladehinweis DEV |
| `__init__.py` | Cachekennung `real01-dev1-loader334`, keine weitere Logikänderung |

**179/184 Komponentenblobs byteidentisch.** Bei den übrigen fünf Dateien lassen
sich ausschließlich die einzeln benannten Ersetzungen zurücknehmen; danach sind
alle 184 Komponenten wieder exakt zur PREP-Basis identisch. Keine fachliche Runtime-,
Provider-, Options-, Cache-/Routing-/Fallback-/Freigabe- oder Vertragsänderung.
GBIF-Zustimmung, GVP-Header und Export2Git-Korrektur vollständig erhalten.
Native Sidebar/Entities/Profile/persistierte Betreiberentscheidungen unverändert.

[Einzelne Hash-/Blobausnahmen und exakte Ersetzungen](BUILD-PRESERVATION.json).
Vorige Inventare/Ausnahmelisten unverändert. Zehn einzeln benannte geänderte Dateien
(fünf Runtime-Metadaten, fünf bestehende Test-/Helperdateien), kombinierte Zahl75;
kein pauschaler Runtime-/Testpfad. Neuer Buildhelper und sechs additive Gegenproben
exakt eingefroren. Gatekontrollcode separat geprüft.

Der strikte Produktversionshelper akzeptiert kanonische Stable- oder `.devN`-
Versionen ohne führende Nullen. DEV muss oberhalb der geschützten 1.0.3-FINAL-Basis
liegen. Manifest-/Backend-/Lab-/Loaderkonsistenz, doppelte/fehlende Deklarationen,
ungültige Versionen und getrennte Consumer-Vertragsversionen bleiben streng geprüft.
Bestehende Live-Tests wurden auf aktuelle Versionsoberflächen aktualisiert, nicht
auf historische Fixtures umgelenkt. Alle bisherigen161 Identitäten bleiben erhalten;
sechs neue Prüfmethoden ergeben167 Preservation-/Gegenproben.

Neue Scopefingerprints vergleichen die Versionierungsänderung gegen die bereits
abgenommene PREP-Übergabe9ef2890. Frühere akzeptierte Testkorrekturen bleiben so
selbst erhalten. Ein Zwischenlauf mit noch auf den älteren ursprünglichen Helper-
AST bezogenem Scope wurde als rot dokumentiert und gezielt korrigiert; keine
fachliche Assertion entfernt oder deaktiviert.

## Paket und DRA

`scripts/dwd_baseline/real01_build.py` baut aus genau dem geprüften Buildcommit
ein echtes `WeatherRouter-1.0.4.dev1-DEV.zip`: 184 Runtimekomponenten, drei Legaldateien,
unverändertes Deploymentmanifest, zusammen188 eindeutige Einträge. Keine privaten
Daten, Quellarchive als Installationsersatz oder LFS-Zeiger in der Runtime.
Feste ZIP-Metadaten und zweiter byteidentischer Build prüfen Reproduzierbarkeit.
Jede Payload wird gegen den Quellcommit und die Metadatenumkehr gegen die PREP-
Basis geprüft. Quelle ist der Buildcommit mit eigenem `deploy-relay.json`, nicht
der alte grüne Codecommit ohne Manifest und nicht der bewegliche Branch.

DRA V1 und V2: bestehende lokale Referenzengines, synthetischer Transport und
neue kurze lokale Testziele. Inventar, Markerextraktion, Planung, Vorschau,
Staging, Backup, Dateiaustausch, Nachprüfung und Rückfall tatsächlich ausführen.
Keine Behauptung einer HA-Installation, UI-/Admin-/Auth- oder Linux-Realabnahme.
Abhängigkeiten gegenüber PREP unverändert; die vorbereiteten Linux-x86_64-
Wheelsätze für Python3.12/3.13 bleiben gültige Auflösungsnachweise, keine echte
VM109-/Linux-Importgarantie.

Vor späterer Installation: neue konkrete Version und Build-SHA im bestehenden
Projekt `weather_router` bewusst auswählen, alten privaten Kanal nicht still
umstellen, keine parallelen DRA-Schreiber. [33 Realtestschritte](../real01/REALTESTMATRIX.md)
und [Installations-/Rückfallplan](../real01/INSTALLATION-ROLLBACK.md) bleiben fachlich
gültig; deren frühere PREP-Identitätsangaben durch diesen Buildnachweis ersetzen.
Kein Rückfall durch bloßes Zurückschreiben alter Versionsliterale.

## Recovery und Grenze

Vor Änderungen neuen Checkpoint aus Bundle/ZIP/LFS tatsächlich wiederhergestellt:
564 Quelldateien,184 Runtimekomponenten,38 LFS-Dateien; Tree
`c2d3c8069f143e89cabf47ac46bb8204228d4634`.
`C:/Git/Recovery/WR-DWD-BASELINE-01/REAL01-BUILD-prechange-9ef2890`.
Alle früheren Sicherungen und Nachweise bleiben erhalten. Exakten neuen Quellstand,
Pakethashes, Regression, öffentliche CI und Recovery nach tatsächlicher Ausführung
im Abschluss ergänzen.

**Keine HA-Installation, kein Neustart, keine Veröffentlichung, kein Merge und
keine DWD-Kernimplementierung. PROD VM101 unangetastet.** Nach geprüftem
DEV-Kandidaten verbindlicher STOPP zur gemeinsamen Prüfung.

## Endgültige ausgeführte Abnahme

Geprüfter Buildcommit **`d93a4c1e77453d1340f0330cba9dbe18577abeef`**.
Lokal und öffentlich unter Python3.12/3.13: **1243/1243 Python-Tests,
167/167 Preservation-/Gegenproben**, null Fehler/Fehlschläge/übersprungen.
Sämtliche bisherigen161 Identitäten erhalten. Struktur bis zum letzten Prüfpunkt,
Verträge, Mond18, OPERA6, GBIF-Admin/Abrufschutz, Node-Export, JavaScript und
Verteilungsschutz bestanden. Keine neue finale Fehleridentität.

[public-ci 49234971783](https://github.com/TheDaimos/weather-router-dev-pub/actions/runs/49234971783)
und [Preservation 49234971777](https://github.com/TheDaimos/weather-router-dev-pub/actions/runs/49234971777)
**vollständig grün**. Vier Artefaktarchive heruntergeladen, SHA256 gegen GitHub-
Digests sowie tatsächliche Log-/JSON-Inhalte geprüft. [CI-Nachweise](CI-RESULTS.json),
[lokale Regression](REGRESSION.json), [DRA-/Marker-/Rückfallnachweise](DRA-RESULTS.json).

Zwei Builds sind byteidentisch. Beide vorhandenen lokalen DRA-Engines verwenden
denselben unveränderlichen Buildcommit samt Manifest und erkennen die tatsächlichen
Produkt-/Loaderstrings. Alle184 installierten Payloads nachgeprüft, fremde Ziele
unverändert und Rückfall auf die synthetischen Ausgangsdateien verifiziert.

Nach [Home-Assistant-Manifestspezifikation](https://github.com/home-assistant/developers.home-assistant/blob/master/docs/creating_integration_manifest.md)
muss eine Custom-Integration eine von AwesomeVersion erkannte Version führen.
AwesomeVersion25.8.0 erkennt `1.0.4.dev1` als gültige DEV-Version und ordnet sie
über1.0.3 und unter1.0.4 ein. [Isolierter Bibliotheksnachweis](VERSION-CHECK.json).
Das ersetzt keinen Test der tatsächlich auf VM109 installierten HA-/DRA-Version.
DRA selbst verwendet weiterhin seinen abweichenden numerischen Vergleich;
spätere FINAL-Promotion deshalb nicht automatisch als kompatibel behaupten.

Der frühere PREP-Hinweis „noch keine Produktversionsänderung“ ist für diesen
gesondert genehmigten BUILD-Auftrag erledigt. **HA-Installation bleibt gesperrt.**
In der Realtestmatrix ersetzen für Zeile07 die tatsächlichen Builddaten dieses
Berichts die alte unverändertePREP-Identität:179 byteidentische Dateien plus genau
fünf reversible Metadatenänderungen. In Zeile08 den Buildcommit dieses Berichts
aus `weather-router-dev-pub` wählen, niemals den privaten Kanal still umstellen.
Die übrigen33 Realprüfzeilen bleiben NICHT GEPRÜFT und erfordern separate Freigabe.

Ausgeführte lokale Befehle (aus dem Repo):

```powershell
python -B scripts/dwd_baseline/preservation.py --functional
python -B scripts/dwd_baseline/regression.py --output C:/Git/Work/WR-DWD-BASELINE-01/build-regression-d93a4c1.json
python -B scripts/verify_m2_structure.py
python -B tests/wr_public_distribution_guard.py
node tests/test_git_export_frontend.cjs
node scripts/dwd_baseline/gbif_admin_probe.cjs
python -B scripts/dwd_baseline/real01_build.py --source d93a4c1e77453d1340f0330cba9dbe18577abeef --output NEUES_KURZES_ZIEL
```

Zusätzlich alle Frontenddateien mit `node --check`. DRA-Probe mit demselben Builder
und `--dra-engine` aus lokaler lesender Referenz, kein HA-/Netzwerkziel. Rohlogs
unter `C:/Git/Recovery/WR-DWD-BASELINE-01/BUILD-local-d93a4c1`.

Neuen Buildstand tatsächlich separat aus Git-Bundle, Quell-ZIP und LFS
wiederhergestellt: **570 Quelldateien,184 Runtimekomponenten,38 LFS-Dateien**,
Tree `f6b7a2f353a0bf0e3b583208c6d6e126b4483227`.
Git-fsck, Commit/Tree/alleBlobs/SHA256 bestanden. Alle bisherigen267 Artefakthashes
erneut bestätigt; [Recovery-Nachweise](RECOVERY.json). Keine reale HA-/DRA-
Wiederherstellung oder physisch externe Kopie behauptet.

Nach reinem Dokumentationsabschluss tatsächlichen Remote-HEAD erneut lesen und
finales Bundle/Übergabeprotokoll sichern. Grüner Build autorisiert keine
Installation, Veröffentlichung, keinen Merge oder DWD-Kern. **Verbindlicher STOPP.**

## Tatsächliche Artefakte

DEV-Kandidat: `C:/Git/Recovery/WR-DWD-BASELINE-01/BUILD-candidate-d93a4c1/WeatherRouter-1.0.4.dev1-DEV.zip`

SHA256 `a239564b9cd2c048d28e984dea6d25de62fbb7ba01d97324e8b65e81e553e664` (2215876 Bytes).

Vollständiger Operatortransfer: `C:/Git/Recovery/WR-DWD-BASELINE-01/external-transfer-BUILD-d93a4c1/WR-DWD-REAL01-BUILD-Recovery-d93a4c1.zip`

SHA256 `0709c749d07013f95053dc4ff4ff2bda4f1662fe9f9503d4b44cc4677115ee51` (1356040873 Bytes).

ZIP-CRC und sämtliche internen SHA256 tatsächlich gelesen und verifiziert;
äußere Prüfsumme neben dem Archiv. Vollständiger vorheriger Transfer unverändert
eingebettet. Keine physisch externe Kopie oder reale HA-Wiederherstellung behauptet.
**Geprüfter DEV-Build fertig – verbindlicher STOPP.**
