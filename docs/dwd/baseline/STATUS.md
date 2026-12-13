# WR-DWD-BASELINE-01 – Übergabestatus

**Aktuelle Iteration: kontrollierte Einzelfreigaben R1–R8 werden umgesetzt.**
S2-01..06 ist abgenommen. Genehmigter Umfang: [R1-R8-AUFTRAG.md](R1-R8-AUFTRAG.md).
Aktueller Bericht: [R1-R8-PRUEFBERICHT.md](R1-R8-PRUEFBERICHT.md).
R3/GBIF bleibt wegen spezieller Opt-in-Pflicht zurückgestellt; R8b nur Untersuchung.
Die folgende Stufe-2A-Übergabe ist historischer Vorgänger, keine Sperre dieser
mittlerweile ausdrücklich freigegebenen Einzelarbeiten. Nach CI erneuter STOPP.


**Christian Köhler – Auftraggeber und ursprünglicher Projektgründer.**

| Feld | Stand |
|---|---|
| Arbeitsbranch | `feature/dwd-baseline-repair` |
| Verbindliche Runtimebasis | `4cd553e0140fe61e32a18b1802db6d46ce06f2ce` / WeatherRouter 1.0.3 / Loader 333 |
| Bestätigte Stufe-1-Übergabe | `e06cac62400f097ff6a85da6291f826aedcdfb96`, durch Christian abgenommen |
| Stufe 2A / S2-01 und S2-02 | **ABGESCHLOSSEN – STOPP zur Betreiberentscheidung** |
| Stufe 2B / S2-03..06 | Nur Untersuchung/Gegenproben/Vorschläge, umgesetzt; keine fachliche Reparatur |
| Weitere Reparaturen | **GESPERRT bis zur Einzelfreigabe** |
| DWD 2a.2 | **WEITERHIN ZURÜCKGESTELLT** |
| Alte Dateien | 430/451 unverändert; 21 einzeln verankerte Testdateiausnahmen; alle 183 Runtimeblobs unverändert |
| Versionsprobleme | 33/33 behoben, final lokal und CI 3.12/3.13 keine zusätzliche Problemidentität |
| Offene Probleme | 1.171 Tests / 1.097 bestanden / 73 Fehlschläge / ein Fehler / null übersprungen; Struktur-/Mapdrift und Node 206 != 001 bleiben rot |
| Preservation | **95/95 lokal und je CI 3.12/3.13 bestanden**, einschließlich bisheriger 74 Prüfungen |
| Recovery | Neuer bestätigter Übergabestand aus Bundle und ZIP tatsächlich wiederhergestellt, LFS geprüft; alte Sicherungen erhalten |
| Externe Sicherung | Betreiberpaket lokal vorbereitet und gehasht; physisch externe Kopie **nicht durchgeführt** |
| HA/DRA | Reale Wiederherstellung weiterhin **nicht geprüft**, keine VM kontaktiert |

Aktuelle Freigabe: [AUFTRAG-STUFE2A.md](AUFTRAG-STUFE2A.md).
Änderungen und QA: [PRUEFBERICHT-STUFE2A.md](PRUEFBERICHT-STUFE2A.md).
Alle 21 Ausnahmen: [PRESERVATION-AUSNAHMEN-STUFE2A.md](PRESERVATION-AUSNAHMEN-STUFE2A.md).
Offene Identitäten: [STAGE2B-FINDINGS.json](STAGE2B-FINDINGS.json).
Vorschläge R1..R8: [REPARATURVORSCHLAEGE-STUFE2B.md](REPARATURVORSCHLAEGE-STUFE2B.md).
Sicherungen: [STAGE2A-RECOVERY.json](STAGE2A-RECOVERY.json), bisheriger [Recovery-Leitfaden](RECOVERY-LEITFADEN.md).

**Geprüfter Code-/Workflowcommit:** `f7ed43eeed7c6e1875bae4b371bce75644b90406`.
[Preservation/Untersuchung 49108186389](https://github.com/TheDaimos/weather-router-dev-pub/actions/runs/49108186389)
und [originaler public-ci 49108186360](https://github.com/TheDaimos/weather-router-dev-pub/actions/runs/49108186360)
sind vollständig geprüft. Gesamtworkflows bleiben wegen dokumentierter Restfehler rot.
Vollnachweise: [STAGE2A-CI-RESULTS.json](STAGE2A-CI-RESULTS.json),
[STAGE2A-REGRESSION.json](STAGE2A-REGRESSION.json),
[STAGE2A-PROTECTED-REFS.json](STAGE2A-PROTECTED-REFS.json).
Der separate Abschlusscommit ändert nur Dokumentation/Evidenz; sein tatsächlicher
Remote-HEAD wird nach dem Push erneut gelesen und im lokalen Liefernachweis gesichert.

**VERBINDLICHER STOPP. Auf Christians Einzelfreigabe zu konkreten Vorschlägen warten.**
Keine Gesamt-CI als grün bezeichnen, solange die dokumentierten Fehler bestehen.
`feature/dwd-core`, `feature/wr103-release-check`, main, bestehende Tags/Releases,
private Entwicklungsbranches und PROD VM101 bleiben unverändert.


Finales Betreiberpaket und dessen SHA256 stehen im Prüfbericht und Recovery-Inventar.
Es ersetzt keine physisch externe Kopie und keine reale HA-/DRA-Abnahme.
Die zwei isolierten Fehler des neuen Prüfablaufs in Zwischenrunden (AST-Darstellung,
vorzeitig erzeugte Ergebnisdatei) sind behoben und offen dokumentiert; im endgültigen
Stand keine neuen Problemidentitäten. Keine fachlichen Altprüfungen dafür geändert.
