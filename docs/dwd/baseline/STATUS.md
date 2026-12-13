# WR-DWD-BASELINE-01 – Abschluss R9 / R8b / R10

**Christian Köhler – ursprünglicher Schöpfer, Projektgründer und Auftraggeber.**

**VERBINDLICHER STOPP zur gemeinsamen Prüfung durch Christian, ChatGPT und Claude.**

| Feld | Tatsächlich geprüfter Stand |
|---|---|
| Repository / Branch | `TheDaimos/weather-router-dev-pub` / ausschließlich `feature/dwd-baseline-repair` |
| Bestätigter Ausgangsstand | `ae18b4239c8957efa390a285e79b392bb2d34dde` |
| Geprüfter Codecommit | `378aadcad63da15a25cd271ea0606adf597df1a1`; danach ausschließlich Dokumentation/Evidenz |
| R9 | Manifest-/Backend-/Loader-/Frontendversionen mit bestehendem Helper geprüft; negative Gegenproben und alle übrigen Strukturprüfungen erhalten |
| Strukturfolgebefund | `provider registry: expected 38 providers, got 39`; historische Inventarschranke jetzt erreicht, keine weitere Reparatur autorisiert |
| R8b | Ausschließlich `_rdGitExport` korrigiert; neue Metadatenkopie, keine erfundenen Nummern; Originaltrace, Backend, Schemas und Archive unverändert |
| R10 | **Fall B** nach tatsächlichen Verhaltensgegenproben; spezielle positive GBIF-Domain-Opt-in-Schranke bei Neuinstallationsdefaults nicht vollständig wirksam. Kein GBIF-Runtimeeingriff, keine Umdeutung der drei historischen Tests |
| Preservation | **115/115**, alle bisherigen 105 Identitäten erhalten, lokal und je Python 3.12/3.13 in öffentlicher CI |
| Gesamtregression | **1191 durchgeführt / 1188 bestanden / 3 Fehlschläge / 0 Fehler / 0 übersprungen**, lokal und beide CI-Versionen |
| Restidentitäten | Dieselben drei GBIF-Tests; 104/107 historische Pythonprobleme behoben; keine zusätzliche finale Pythonproblemidentität |
| Node / JS / Datenschutz / Distribution | Bestanden; ursprüngliche Export-/Archivziel-/Datenschutzprüfungen erhalten |
| Mond / OPERA | Alle 18 Mondtests und sechs bisherige OPERA-Default-/Freigabe-/Aktualitätsprüfungen bestanden |
| Runtime | 181/183 Originalblobs identisch; vorher genehmigte GVP-Header-URL unverändert erhalten, jetzt nur weitere genehmigte Frontendfunktion. Gegenüber ae18b42 nur eine Runtime-Datei geändert |
| Gesamt-CI | **ROT** wegen drei GBIF-Pythonfehlern und Struktur-Inventarschranke, keine grüne Abnahme behauptet |
| Recovery | Ausgangsstand und neuer Code tatsächlich separat aus Bundle/ZIP/LFS wiederhergestellt; alte 99 Artefakte erneut gehasht; neues Betreiberpaket separat lokal vorbereitet |
| Einschränkungen | Physisch externe Kopie und tatsächliche HA-/DRA-Wiederherstellung **nicht durchgeführt**, keine VM kontaktiert |
| Schutz | Geschützte Branches, main, Tags und Releases unverändert; PROD VM101 unangetastet |

[Vollständiger Prüfbericht](FINAL-PRUEFBERICHT.md), [R10-Fall-B-Reparaturvorschlag](FINAL-R10-FALL-B.md),
[alle Restidentitäten](FINAL-FINDINGS.json), [einzelne Ausnahmen](FINAL-EXCEPTIONS.json),
[Recovery und SHA256](FINAL-RECOVERY.json), [geschützte Referenzen](FINAL-PROTECTED-REFS.json).

Öffentliche CI zum exakten Codecommit:
[Preservation/Regression 49138637819](https://github.com/TheDaimos/weather-router-dev-pub/actions/runs/49138637819),
[public-ci 49138637717](https://github.com/TheDaimos/weather-router-dev-pub/actions/runs/49138637717),
[Job-/Artefaktdetails](FINAL-CI-RESULTS.json), [lokale Regression](FINAL-REGRESSION.json).

Der Abschlusscommit enthält ausschließlich Dokumentation/Nachweise. Sein tatsächlicher
Remote-HEAD wird nach Push erneut gelesen und im unabhängigen lokalen, versionierten
Übergabenachweis mit abschließendem Bundle gesichert. Die früheren Prüfberichte und
Aufträge bleiben unverändert als historische Nachweise erhalten.

**Keine weitere GBIF-Runtimekorrektur, keine pauschale Strukturinventarkorrektur,
keine DWD-Kernimplementierung ohne gesonderte Freigabe. Kein Merge, PR oder Release.**
