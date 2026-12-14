# WR-DWD-REAL-01-HOTFIX – DRA126-Markerkompatibilität

Christian Köhler – ursprünglicher Schöpfer, Projektgründer und Auftraggeber.

Freigegebener Ausgang: öffentlicher Prüfbranch75052a9374baf3c23107f2b4a136f35da1e512d2;
privater deploy/dev2994e0993a785915e18906f3b87c2de77e6f6114.
Der bisherige BUILDd93a4c1e77453d1340f0330cba9dbe18577abeef bleibt geschützt.

## Isolierte Runtimekorrektur

Nur `custom_components/weather_router/__init__.py`:

```diff
-LAB_FRONTEND_REV = "real01-dev1-loader334"
+LAB_FRONTEND_REV = "2026-12-14-wr-v1.0.4-dev1-loader334"
```

Alle183 anderen Runtimeblobs unverändert. Produkt1.0.4.dev1, Loader1.0-loader-334,
Consumer-Verträge, Provider, Defaults, Optionen, wissenschaftliche Freigaben und
Fehlerisolation unverändert. Die Konstante aktualisiert wie bisher den Loader-
Cacheparameter. Keine Änderung oder Abschwächung der DRA-Versionsprüfung.

## Dauerhaft geschlossene Testlücke

`scripts/dwd_baseline/dra126_probe.py` führt den tatsächlichen unveränderten
`_preview_version_guard`, `_version_order` und `_read_local_version_file` sowie
den vollständigen eingebundenen V1-Markerextraktor aus dem öffentlichen
DRA-V2-Quellcommitbac7c58fe110a72b4a3eb8abe5a88aa38b60d026/Version0.1.126 aus.
Es handelt sich nicht um eine nachgebaute Markerwahl oder eigene Vergleichslogik.
Nur Contents-HTTP wird synthetisch ersetzt; temporäre lokale Dateien, Größen,
Blobprüfungen, Priorisierung und tatsächliche Entscheidungslogik laufen unverändert.

Referenzquellen und Hash-/Git-Provenienz in `dra126/`. Diese unveränderten öffentlichen
GPL-3.0-only-Testdaten sind mit Original-LICENSE/COPYRIGHT getrennt gekennzeichnet,
werden weder von WeatherRouter importiert noch in dessen188-Dateien-Installations-ZIP
aufgenommen. Keine privaten Quellen oder Diagnoseinhalte öffentlich übernommen;
keine Änderung der WeatherRouter-Produktlizenz oder des DRA-Repositories.

Der öffentliche Altstand ist ausdrücklich eine synthetische Marker-Fixture mit
den exakten gemeldeten Werten und der berechneten f-String-Form des alten Loaders,
keine kopierte private Alt-Runtime. Die bereits separat mit exakten183/184 privaten
Dateien ausgeführte Analyse bleibt lokal erhalten. Beide Prüfungen erklären die
gleiche Markerwahl: gemeinsamer LAB_FRONTEND_REV Rang70 schlägt Manifest Rang50;
alter berechneter Loader bildet kein gemeinsames Stringliteralpaar. Neue JS-
Buildmarker werden von der vorgeschalteten Dateikandidatenliste nicht gescannt.

Alle sechs abgenommenen Gegenproben sind dauerhafte eigene Testidentitäten:

1. Fehlerhafte bisherige Kennung reproduziert downgrade und Warnung.
2. Tatsächlicher neuer Runtimecachemarker liefert upgrade ohne falsche Warnung.
3. Späterer installierter Datumsmarker15.12.2026 liefert weiterhin downgrade/Warnung.
4. Bereits installierter real01-Marker lässt sich auf den genehmigten Marker aktualisieren.
5. Gleicher Cachemarker bei geänderten Dateien warnt weiterhin.
6. Höhere Manifestversion kann den gewählten Cachemarker nicht überstimmen.

Zusätzlich strenger Ein-Literal-Rückvergleich gegen den ursprünglichen BUILD,
Erhaltung aller1243/167 Testidentitäten, tatsächliche V1-Ränge und fehlendes altes
Loaderpaar sowie weiterhin ungelöster separater DEV→FINAL-Zahlenvergleich geprüft.
Diese10 additiven Prüfungen laufen sowohl in der Python-Gesamtregression als auch
im Preservation-Gate und damit in beiden öffentlichen Python3.12/3.13-Workflows.
Keine Tests gelöscht, übersprungen, deaktiviert oder Assertions abgeschwächt.

## Preservation-Ausnahmen

Alle bisherigen Inventare bleiben bytegenau erhalten. Die neue separat gehashte
`HOTFIX-PRESERVATION.json` verankert Ausgangs-/Zielblob und SHA256 genau dieser
Runtimeänderung. Der Loader normalisiert ausschließlich das genehmigte Literal
zusätzlich zu den bereits genehmigten BUILD-Metadaten. Beliebige Inhalts- oder
Indexänderungen bleiben verboten. Bestehende183 Runtimefiles und alle Verträge
bleiben streng geprüft; neue Referenz-/Test-/Hilfsdateien einzeln per Hash geschützt.

Bestehende Testanpassungen: `test_dwd_real01_build.py` prüft das neue aktuelle
Literal; `wr_real01_build_contract.py` normalisiert nur den genehmigten Zusatzdelta;
`test_dwd_final_remainder.py` prüft den neuen genehmigten Runtimehash, alle fachlichen
Assertions unverändert. Der letzte Test ist über eine einzelne Methoden-Ausnahme
gegen den akzeptierten75052a9-Stand AST-begrenzt. Keine pauschale Testfreigabe.

## Ausgeführte lokale Prüfungen

- 1253/1253 Python-Tests, keine Fehler, Fehlschläge oder Skips.
- 177/177 Preservation-Prüfungen; alle bisherigen167 Identitäten erhalten.
- Struktur bis zum letzten Prüfpunkt, Consumer-Verträge, Verteilungsschutz,
  Node-Export und sämtliche Frontend-JavaScript-Syntaxprüfungen bestanden.
- Die18 Mondtests sowie OPERA-/GBIF-/Export-/Isolationsprüfungen bleiben Bestandteil
  der vollständigen Regression und des bestehenden Preservation-Gates.

Die öffentliche CI muss vor privater Übernahme für den exakten neuen Codecommit
unter Python3.12 und3.13 vollständig erfolgreich sein. Ergebnisse/Commits werden
nach tatsächlichem Abschluss ergänzt; kein vorweggenommenes grünes CI-Ergebnis.

## Recovery und weitere Grenzen

Vor Mutation neue öffentliche Bundle-/ZIP-/LFS-Sicherung des75052a9-Stands tatsächlich
restauriert:584 Dateien/184 Runtime/38 LFS-Payloads. Privater Checkpoint2994e099
mit vollständigem Bundle und exaktem ZIP separat restauriert:1456 Dateiblobs.
Vorherige Sicherungen und Nachweise bleiben erhalten. Neue Paket-, Commit- und
Remoteidentitäten sind erforderlich; der Hotfix ist nicht byteidentisch zum alten
BUILD-ZIP. Eine unveränderte Produktversion behauptet keine identischen Dateihashes.

Der eigenständige DRA-DEV→FINAL-Vergleichsauftrag bleibt unverändert offen:
`docs/dwd/real01-deploy-prep/DRA-VERSION-FOLLOWUP.md`. Keine DRA-Reparatur enthalten.

Privater Transfer erst nach grünem Abschluss: Remote erneut2994e099 prüfen, genau
ein Literal/Runtimeblob übernehmen, alle anderen183 Runtimeblobs und1272 privaten
Dateien einschließlich privatem Manifest und Kanal unverändert lassen. Normales
Fast-Forward-Push, Remote-HEAD und GitHub-Contents/alle Runtimeblobs nachprüfen.
Keine private Action, HA-Installation, Neustart, FINAL-Veröffentlichung, Merge,
DWD-Kern oder PROD-VM101-Berührung. Nach Bereitstellung verbindlicher STOPP;
Christian wiederholt die DRA-Updateprüfung auf VM109.
