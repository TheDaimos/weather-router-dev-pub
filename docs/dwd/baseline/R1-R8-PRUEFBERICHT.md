# WR-DWD-BASELINE-01 – Einzelfreigaben R1–R8

**Christian Köhler – ursprünglicher Schöpfer, Projektgründer und Auftraggeber.**

Ausgangsstand `1fc00b07519b9a50975f55141d0e159dbd380d7b`, ausschließlich
`feature/dwd-baseline-repair` in `TheDaimos/weather-router-dev-pub`.
Freigabe: [R1-R8-AUFTRAG.md](R1-R8-AUFTRAG.md).
**Umgesetzt und geprüft – verbindlicher STOPP.**
Geprüfter Codecommit: `707f05229577731f03e86d67719e2bd67504b08d`.
Abschließende Dokumentation folgt separat; keine Codeänderung seit diesem Stand.

## Umsetzung und Freigabegrenzen

| Paket | Tatsächliche Bearbeitung |
|---|---|
| R1 | Historische Metadaten-Semantik bestätigt; exakt 14 zuvor fehlende Pfade in der Vertragskopie ergänzt. Runtime-Katalog und OPERA-Provider unverändert. |
| R2 | Explizite additive Delta-Bilanz und aktuelle P6-Inventaransichten; sämtliche datierten P5-/P6-JSON-Originale bleiben unverändert. Mengen-, Knoten-, Kanten- und Semantikprüfungen bleiben streng. |
| R3 | Elf eindeutig zuordenbare Default-Testidentitäten korrigiert, tatsächlichen Neu-/Bestandsoptionen-Merge geprüft. Drei GBIF-Identitäten wegen spezieller Domain-Opt-in-Pflicht unverändert zurückgestellt. Keine Registry-/Default-/Config-Entry-Änderung. |
| R4 | Genau eine Runtimezeile: GVP-User-Agent-Link zum offiziellen öffentlichen WeatherRouter-Repository. Alle übrigen GVP-Bytes unverändert; echte Requestfunktion mit synthetischer HTTP-Antwort und HTTP-Fehler geprüft. |
| R5 | Zwei alte Aurora-Quellwortlautprüfungen durch Verhalten der echten UTC-/Zeitgrenze ersetzt. Observation/Forecast-Rollen, Offsets, ungültige und fehlende Zeit bleiben geprüft. Kein Aurora-/Consumer-Code geändert. |
| R6 | Exakt drei OPERA-Metadaten-Piloten strikt nicht numerisch, quantity/unit null; alle numerischen Piloten bleiben streng geprüft. |
| R7 | Aktuelle Export2Git-Beschriftung plus Verhalten der echten Headerfunktion: Markierung nur für tatsächlich bestätigte aktuelle Trace. Keine Runtimeänderung. |
| R8a | Node-Test vergleicht Archivnummer mit dem echten registrierten Katalogeintrag; weder 001 noch 206 als pauschaler Ersatz. Alle übrigen Export-/Datenschutzassertions bleiben erhalten. |
| R8b | Acht zusätzliche synthetische Exportfälle untersucht; alter Nummernübertrag bei fehlender Discovery ebenfalls sichtbar. Nur [Änderungsvorschlag](R8B-AENDERUNGSVORSCHLAG.md), kein Format-/Runtimeeingriff. |

## Nachgewiesene Semantik statt Zahlenangleichung

Geschützte Entwicklungsunterlagen zu R05-Discovery und dem History-Hotfix belegen
die separate `value`-/Metadaten-Zuordnung einschließlich Zeit- und Coverage-Grenzen.
Die FINAL-Vorbereitung dokumentiert ausdrücklich die allgemeine Provideraktivierung
für **Neuinstallationen** und Vorrang gespeicherter Config-Entry-Optionen.
[R1-HISTORISCHE-SEMANTIK.json](R1-HISTORISCHE-SEMANTIK.json) nennt unveränderliche
Commit-/Blobanker. Private Unterlagen wurden nur gelesen; keine privaten Texte,
Programme, Standortdiagnosen oder Anlagen in das öffentliche Repository übernommen.

R1 ergänzt ausschließlich die drei vorhandenen IDs. Der negative Vergleich
entfernt genau diese 14 Zusatzpfade aus einer Kopie und verlangt anschließend
vollständige Gleichheit mit dem per SHA256 verankerten **öffentlichen** alten
Katalog. Physik, Metadata Discovery Only, keine absolute Messzeit/Freshness,
Coverage unknown/authority none und keine gemeinsame Rasterintent-Zuordnung
werden zusätzlich funktional und mit manipulierten Gegenbeispielen geprüft.

R2 bewahrt alle historischen Dateien und Werte, einschließlich 226/227/280/38
und historischer Audit-Diskrepanzen. [R2-CATALOG-DELTA.json](R2-CATALOG-DELTA.json)
enthält genau +1 Provider, +3 interne und +3 öffentliche Metadatenpfade.
Neuere aktuelle Ansichten werden aus alten Daten **plus** dieser expliziten
Ergänzung gebildet: [R2-CURRENT-INVENTORIES.json](R2-CURRENT-INVENTORIES.json).
Keine alten Knoten/Kanten werden gelöscht oder umklassifiziert; die neue
Klassifikation der drei neuen Einträge lautet ausdrücklich `diagnostics_only`.
Private historische Belegreferenzen bleiben privat; die neuen öffentlichen
Deltaeinträge verweisen gesondert auf den aktuellen öffentlichen Auftrag.

## Einzige genehmigte Runtimeänderung

`custom_components/weather_router/providers/smithsonian_volcanoes.py`:
HTTP-User-Agent-URL von `weather-router-dev` nach `weather-router-pub`.
Produktkennung `/0.10`, Providerrevision, RSS-Ziel, Accept-Header, Timeout,
Abruflogik, Wochenberichtsrolle und Quellenklasse bleiben unverändert. Ein Test
setzt nur die neue URL zurück und verlangt SHA256-Gleichheit mit dem kompletten
geschützten Originalblob. **182 von 183 Runtimeblobs unverändert**, ein Blob
enthält ausschließlich diese genehmigte URL-Korrektur. Manifest 1.0.3, Loader,
DWD/NASA/Mond, OPERA, Consumer-V1/V2, Options-/Cache-/Routing-/Isolationscode und
Exportimplementierung unverändert. Keine Ersetzung des originalen FINAL-Pakets.

HTTP-Grundlage: [RFC 9110 §10.1.5](https://www.rfc-editor.org/rfc/rfc9110.html#section-10.1.5).
Das offizielle öffentliche Repository wurde erreichbar gelesen. Eine zusätzliche
dienstspezifische GVP-User-Agent-Vorgabe ließ sich nicht belegen; die GVP-FAQ war
über den verfügbaren Abruf nicht zugänglich. Kein 403-Bypass, keine behauptete
GVP-Liveabnahme und keine Änderung von Lizenz-/Zugangsbedingungen. Nur die bereits
vorhandene, syntaktisch unveränderte HTTP-Identifikation erhält einen öffentlichen
Projektlink; synthetische HTTP-Tests sind separat als solche gekennzeichnet.

## Bestandsschutz und Ausnahmeinventar

Die ursprünglichen 451 Dateien bleiben gegen ihre SHA256/Blobs geschützt.
Sechs zusätzliche Gate-/Test-/Workflowdateien sind gegen `1fc00b0` eingefroren.
Die ursprüngliche 21-Dateien-Ausnahmeliste aus Stufe 2A bleibt unverändert und
über ihren bisherigen Hash verankert. Die ergänzenden **40** einzeln aufgeführten
Änderungen umfassen 37 vorhandene Testdateien, eine Vertragskopie, eine GVP-Datei
und ein Untersuchungswerkzeug. Überlappungen ergeben **58** aktuelle Ausnahmen
gegen die kombinierten Schutzinventare; keine pauschale Test-/Providerfreigabe.

[R1-R8-EXCEPTIONS.json](R1-R8-EXCEPTIONS.json) enthält je Datei Originalblob,
Übergabeblob/-SHA256, Zielblob/-SHA256, Grund, Freigabe, betroffene Methoden und
Gegenproben. Nicht genehmigte AST-Teile bleiben gegen Originale verankert.
Gatekontrollcode wird als eigener nachvollziehbarer Quell-Diff geprüft, nicht
mittels eines unmöglichen zirkulären Selbsthashes signiert. Neue Test-/Werkzeug-
Dateien sind konkret benannt; kein Wildcard-Präfix für beliebige Tests ergänzt.
Keine alten Tests gelöscht, deaktiviert oder übersprungen.

## Aktuelle lokale Ergebnisse

| Prüfung | Endgültiges Ergebnis |
|---|---|
| Frühere Preservation-Matrix | Alle 95 Identitäten unverändert vorhanden und bestanden |
| Neue Gegenproben | Zehn zusätzliche bestandene Prüfungen, einschließlich R4-HTTP, genauer 14-Pfade-Differenz, negativer Semantik-/Ausnahmekontrollen und R8b-Grenzen |
| Volle Pythonregression | **1.181 durchgeführt, 1.178 bestanden, drei Fehlschläge, null Fehler, null übersprungen** |
| Historische Problemidentitäten | 33 früher behoben + 71 jetzt behoben = 104/107; exakt drei GBIF-Identitäten bleiben zurückgestellt |
| Node-Exporttest | Bestanden, einschließlich Archivzielschutz, echter Katalognummer und fehlender unbekannter Nummer |
| JS-Syntax / Distribution-Guard | Bestanden |
| Originale Strukturprüfung | Weiterhin rot; Mapgleichheit jetzt bestanden, danach erstmals alte 0.10.0-Versionsschranke erreicht |

In der lokalen Entwicklung wurden ein fehlender Defaultparameter im neuen
Deltahelper und zwei fehlende Testhelper-Imports durch die volle Regression
aufgedeckt und korrigiert. Diese waren Prüfcodeschnittstellenfehler, keine
Runtime-/Providerregression. Die Endregression muss ausschließlich die drei
unverändert zurückgestellten GBIF-Probleme enthalten; keine neue Pythonidentität
darf als grüner Abschluss verdeckt werden. Öffentliche CI für den exakten Commit bestätigt beide Pythonversionen; beide
Gesamtworkflows bleiben wegen der zurückgestellten Restfehler rot.

## Offene Einzelfälle

1. **R3 / GBIF:** `docs/p5_bio_semantics.v1.json` nennt ausdrücklich
   `domain_opt_in_hard_gate`; das Intentdesign verlangt `keep_existing_domain_opt_in`.
   Die allgemeine FINAL-Neuinstallationsregel klärt diesen speziellen Widerspruch
   nicht. Die drei ursprünglichen Default-Prüfmethoden bleiben unverändert.
   Betreiberentscheidung erforderlich; keine Runtime-Defaultänderung ausgeführt.
2. **R8b:** unbekannte Discovery-ID kann `NEU` archivieren; ohne Discovery kann
   eine alte Nummer aus `trace.test` erhalten bleiben. Vorschlag und Auswirkungen
   sind separat dokumentiert; Backend-Metadaten haben zusätzliche Fallbackquellen.
   Keine Runtime- oder Schemaänderung ohne neue Einzelfreigabe.
3. **STRUKTUR-LEGACY-VERSION:** `scripts/verify_m2_structure.py:363` verlangt
   `manifest.version == 0.10.0`; auch Literal-/RegEx-Prüfungen darunter erwarten
   die frühere Backenddeklaration. Dieser alte Fehler war bisher durch den
   Mapkonflikt verdeckt. Das Skript ist unverändert. Eine gesonderte kleine
   Modernisierung auf tatsächliche Manifest-/Loaderidentität mit negativen
   Gegenproben ist vorzuschlagen; nicht Runtime auf 0.10.0 zurücksetzen und nicht
   eigenmächtig unter R1–R8 reparieren.

Vollständiger Identitätenvergleich: [R1-R8-FINDINGS.json](R1-R8-FINDINGS.json).
Die Strukturfolgeprüfung und R8b sind keine zusätzlichen Python-Testidentitäten.

## Recovery und Abschluss

Vor Änderungen neuen, tatsächlich wiederhergestellten Checkpoint angelegt:
`C:/Git/Recovery/WR-DWD-BASELINE-01/R1-R8-prechange-1fc00b0`.
Bundle und Quell-ZIP: 488 Dateien, alle 183 damaligen Runtimeblobs, 38 separat
überprüfte LFS-Payloads. Commit, Tree und Blobidentitäten stimmen überein.
Alle früheren Sicherungen bleiben erhalten. Der geprüfte neue Code ist zusätzlich aus Bundle und ZIP tatsächlich wiederhergestellt:
`C:/Git/Recovery/WR-DWD-BASELINE-01/R1-R8-code-707f052`, 503 Dateien, 183 Runtimekomponenten,
38 LFS-Payloads. Alle Blobs entsprechen dem neuen Codecommit; genau ein Runtimeblob
weicht wegen R4 vom Original ab. Originales 1.0.3-Paket nicht überschrieben.

Keine physisch externe Kopie und keine reale HA-/DRA-Wiederherstellung behauptet.
Keine VM angesprochen. Nach finaler lokaler/öffentlicher Prüfung, Abschlussbericht,
Commit und Remote-HEAD-Abgleich **verbindlicher STOPP**. Keine Übernahme nach
`feature/dwd-core`, kein main/Tag/Release/PR/Merge und keine DWD-Kernfreigabe.


## Endgültige öffentliche CI und Integrität

- [Preservation/Untersuchung – Run 49134516373](https://github.com/TheDaimos/weather-router-dev-pub/actions/runs/49134516373):
  **105/105** je Python 3.12/3.13 erfolgreich, einschließlich aller 95 bisherigen
  Prüfidentitäten und zehn neuer Gegenproben. Gesamttestschritt bleibt rot wegen
  exakt der drei unverändert zurückgestellten GBIF-Fehlschläge.
- [Originaler public-ci – Run 49134516438](https://github.com/TheDaimos/weather-router-dev-pub/actions/runs/49134516438):
  je **1.181/1.178/3/0/0**. Moon 18/18, Distribution-Guard, JS-Syntax und der
  originale Node-Exporttest erfolgreich. Strukturprüfung scheitert an der alten
  0.10.0-Versionsbedingung. Keine neue Gesamt-CI-Freigabe behauptet.
- Die vier tatsächlichen CI-Artefakt-ZIPs wurden heruntergeladen, ihre SHA256
  mit GitHub-Metadaten verglichen und Inhalte/Identitäten unabhängig geprüft.
  [R1-R8-CI-RESULTS.json](R1-R8-CI-RESULTS.json) enthält exakte Job-/Artefaktbelege.
  [R1-R8-REGRESSION.json](R1-R8-REGRESSION.json) ist die lokale volle Regression
  zum gleichen Commit. Keine neue finale Pythonproblemidentität, keine Skips.
- Ursprüngliche Strukturprüfung und ursprünglicher `public-ci` wurden nicht
  geändert. Der vorhandene branchgebundene Preservation-Workflow trägt noch
  seinen historischen Namen „Stage 2A“, prüft über das weiterentwickelte Gate
  aber explizit den aktuellen R1–R8-Code. Kein privater Action-Lauf gestartet.
- [R1-R8-RECOVERY.json](R1-R8-RECOVERY.json) erfasst zusätzliche Sicherungen und
  Hashes. Sämtliche **74** bisherigen Artefakthashes wurden erneut bestätigt.
  Geschützte öffentliche Branches und FINAL-Tags wurden erneut remote gelesen
  und unverändert bestätigt; der Abschluss-HEAD wird nach dem Push erneut gelesen.

## Tatsächlich ausgeführte Befehle

```powershell
python -B scripts/dwd_baseline/preservation.py --functional
python -B scripts/dwd_baseline/regression.py --output <Prüfverzeichnis-außerhalb-des-Checkouts>/full-regression.json
python -B scripts/verify_m2_structure.py
python -B tests/wr_public_distribution_guard.py
node tests/test_git_export_frontend.cjs
node scripts/dwd_baseline/r8b_counterprobe.cjs
Get-ChildItem custom_components/weather_router/frontend -Filter *.js | ForEach-Object { node --check $_.FullName }
```

Gesamtregression und Strukturprüfung behalten ihren Fehlerexit. Kein Installieren
auf einer VM, kein tatsächlicher Git-Export und keine Consumer-/Geräte-Realabnahme.
Für die unabhängige Übernahme liegen alle Quell-/Teständerungen, exakte Dateiausnahmen,
aktuelle Inventaransichten, verbleibende Identitäten und Reparaturempfehlungen im
Arbeitsbranch. Weiter offen sind nur die expliziten Folgeentscheidungen zu GBIF,
R8b und dem neu erreichten historischen Struktur-Versionsgate.


## Aktualisiertes Betreiberpaket und Abschlusscheckpoint

`C:/Git/Recovery/WR-DWD-BASELINE-01/external-transfer-R1-R8-707f052/WR-DWD-Recovery-Operator-R1-R8-707f052.zip`

SHA256: **7f3c3b7a4af37afbb9140f287f8f7da763a7d5b609ff69905f8e4ad3e7a0f36c**.
483.612.850 Bytes, ZIP-CRC und alle 20 enthaltenen Artefakthashes geprüft.
Enthält das bisherige vollständige Recovery-Paket mit Originalinstallationspaket,
Rückfallquellen und Offline-Wheels, zusätzlich den tatsächlich wiederhergestellten
neuen Code (Bundle/Quell-ZIP/LFS), vier endgültige CI-Artefakte und Abschlussbefunde.
Dies ist eine Quell-/Prüfsicherung, **kein neues Installationspaket oder Release**.
`SHA256SUMS.txt` und `TRANSFER-MANIFEST.json` liegen daneben. Externe physische
Kopie weiterhin nicht durchgeführt; keine reale HA-/DRA-Wiederherstellung.

Der endgültige Dokumentations-HEAD wird nach dem Push erneut gelesen und ein
zusätzliches vollständiges Bundle mit geschützten Branchreferenzen außerhalb
des Arbeitsbaums erzeugt. Hashes, sauberer Arbeitsbaum, getesteter Codecommit
und tatsächlicher Remote-HEAD stehen im versionierten lokalen Übergabenachweis.
Seit geprüftem Codecommit 707f052 werden ausschließlich Dokumentation und
Evidenz ergänzt. **STOPP zur gemeinsamen Prüfung.**
