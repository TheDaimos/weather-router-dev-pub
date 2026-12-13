# WR-DWD-BASELINE-01 – aktueller Arbeitsstand

**Aktuelle Freigabe: R9 / R8b / R10; Umsetzung und Abschlussprüfung laufen.**
[Auftrag](FINAL-AUFTRAG.md), [aktueller Bericht](FINAL-PRUEFBERICHT.md),
[R10 Fall B / STOPP für GBIF](FINAL-R10-FALL-B.md). Die nachfolgende R1–R8-Tabelle
ist die abgenommene historische Übergabe ae18b42; neue Arbeiten sind gesondert
autorisiert. DWD-Kern und GBIF-Runtimeänderungen bleiben gesperrt.

## Historischer Vorgänger R1–R8

**Christian Köhler – Auftraggeber, ursprünglicher Schöpfer und Projektgründer.**

| Feld | Verifizierter Stand |
|---|---|
| Repository / Branch | `TheDaimos/weather-router-dev-pub` / ausschließlich `feature/dwd-baseline-repair` |
| Bestätigter Ausgangsstand | `1fc00b07519b9a50975f55141d0e159dbd380d7b` |
| Geprüfter Codecommit | `707f05229577731f03e86d67719e2bd67504b08d`; danach nur Abschlussdokumentation/Evidenz |
| Vorige Stufen | Stufe 1, S2-01..06 durch Christian abgenommen; 33 Versionsprobleme unverändert behoben |
| R1 | Historische Metadaten-Semantik bestätigt; exakt 14 Vertragspfade ergänzt, kein OPERA-Runtimeeingriff |
| R2 / R6 | Historische Inventare unverändert, explizite additive Delta-Bilanzen/current views und strenge nicht numerische Metadatenprüfungen |
| R3 | Elf eindeutige Testidentitäten korrigiert; drei GBIF-Identitäten wegen spezieller Domain-Opt-in-Pflicht unverändert zurückgestellt |
| R4 | Einzige Runtimeänderung: genau eine GVP-Header-URL; andere 182/183 Runtimeblobs unverändert |
| R5 / R7 / R8a | Autorisierte Verhaltens-/Text-/Katalog-Testkorrekturen umgesetzt, betreffende Runtime unverändert |
| R8b | Acht Gegenproben und konkreter minimaler Vorschlag; Runtime-/Formatreparatur weiterhin **NICHT freigegeben** |
| Preservation | **105/105** lokal und je CI Python 3.12/3.13, alle vorherigen 95 Identitäten erhalten |
| Volle Regression | **1.181 durchgeführt / 1.178 bestanden / drei Fehlschläge / null Fehler / null übersprungen**, lokal und beide CI-Versionen |
| Historische Probleme | 104/107 behoben, exakt drei GBIF-Probleme verbleiben; keine neue finale Pythonproblemidentität |
| Node / JS / Distribution | Bestanden; auch alle 18 Mondtests unverändert grün |
| Struktur | Mapkonflikt behoben; erstmals alte `0.10.0`-Versionsschranke erreicht, Skript unverändert und weiter rot |
| Öffentliche Gesamt-CI | Weiterhin **ROT**, keine Freigabe behauptet |
| Recovery | Neuer Ausgangsstand und neuer Code jeweils tatsächlich aus Bundle/ZIP/LFS wiederhergestellt; alle alten Sicherungen erhalten |
| Externe Sicherung / HA-DRA | Neues Betreiberpaket lokal vorbereitet und intern gehasht; physisch externe Kopie und reale HA-/DRA-Wiederherstellung weiterhin **nicht durchgeführt** |
| Weitere Reparaturen / DWD 2a.2 | **GESPERRT** bis zur jeweiligen gesonderten Freigabe |

Aktueller [Auftrag](R1-R8-AUFTRAG.md), [vollständiger Prüfbericht](R1-R8-PRUEFBERICHT.md),
[einzelne Ausnahmen](R1-R8-EXCEPTIONS.json), [Identitäten/Folgebefunde](R1-R8-FINDINGS.json),
[R8b-Vorschlag](R8B-AENDERUNGSVORSCHLAG.md), [Recovery und Hashes](R1-R8-RECOVERY.json).

Öffentliche Nachweise zum exakten Codecommit:
[Preservation 49134516373](https://github.com/TheDaimos/weather-router-dev-pub/actions/runs/49134516373),
[public-ci 49134516438](https://github.com/TheDaimos/weather-router-dev-pub/actions/runs/49134516438),
[CI-Artefakte/Jobs](R1-R8-CI-RESULTS.json), [lokale Gesamtregression](R1-R8-REGRESSION.json),
[unveränderte geschützte Referenzen](R1-R8-PROTECTED-REFS.json).

**VERBINDLICHER STOPP zur gemeinsamen Prüfung durch Christian, ChatGPT und Claude.**
Keine eigenständige Folgekorrektur von GBIF-Opt-in, R8b-Export oder dem neu
sichtbaren historischen Struktur-Versionsgate. Keine Übernahme nach `feature/dwd-core`,
kein main, keine bestehenden Tags/Releases oder privaten Actions verändert.
Keine VM kontaktiert, PROD VM101 unangetastet. Keine automatische DWD-Kernfreigabe.

Der separate Abschlusscommit enthält nur Dokumentation/Evidenz. Nach dessen Push
werden tatsächlicher Remote-HEAD und sauberer Arbeitsbaum erneut geprüft; ein
zusätzliches finales Bundle und der lokale versionierte Übergabenachweis sichern
auch diesen Dokumentationsstand. Alle vorherigen Prüfberichte und Aufträge bleiben
als historische Nachweise unverändert verfügbar.
