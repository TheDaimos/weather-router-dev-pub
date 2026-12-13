# WR-DWD-BASELINE-01 – Übergabestatus

**Christian Köhler – Auftraggeber und ursprünglicher Projektgründer.**

| Feld | Stand |
|---|---|
| Arbeitsbranch | `feature/dwd-baseline-repair` |
| Verbindliche Runtimebasis | `4cd553e0140fe61e32a18b1802db6d46ce06f2ce` / WeatherRouter 1.0.3 / Loader 333 |
| Bestätigte Stufe-1-Übergabe | `e06cac62400f097ff6a85da6291f826aedcdfb96`, durch Christian abgenommen |
| Stufe 2A / S2-01 und S2-02 | Freigegeben und umgesetzt; finale öffentliche Commitprüfung läuft im nächsten Schritt |
| Stufe 2B / S2-03..06 | Nur Untersuchung/Gegenproben/Vorschläge, umgesetzt; keine fachliche Reparatur |
| Weitere Reparaturen | **GESPERRT bis zur Einzelfreigabe** |
| DWD 2a.2 | **WEITERHIN ZURÜCKGESTELLT** |
| Alte Dateien | 430/451 unverändert; 21 einzeln verankerte Testdateiausnahmen; alle 183 Runtimeblobs unverändert |
| Versionsprobleme | 33/33 in erster Gesamtregression behoben; keine neue Pythonidentität |
| Offene Probleme | 74 historische Pythonidentitäten; Struktur-/Mapdrift und Node 206 != 001 bleiben rot |
| Preservation | Bisherige 74 Tests erneut bestanden; 21 zusätzliche negative Versions-/Ausnahme- und fachliche Prüfungen |
| Recovery | Neuer bestätigter Übergabestand aus Bundle und ZIP tatsächlich wiederhergestellt, LFS geprüft; alte Sicherungen erhalten |
| Externe Sicherung | Betreiberpaket lokal vorbereitet und gehasht; physisch externe Kopie **nicht durchgeführt** |
| HA/DRA | Reale Wiederherstellung weiterhin **nicht geprüft**, keine VM kontaktiert |

Aktuelle Freigabe: [AUFTRAG-STUFE2A.md](AUFTRAG-STUFE2A.md).
Änderungen und QA: [PRUEFBERICHT-STUFE2A.md](PRUEFBERICHT-STUFE2A.md).
Alle 21 Ausnahmen: [PRESERVATION-AUSNAHMEN-STUFE2A.md](PRESERVATION-AUSNAHMEN-STUFE2A.md).
Offene Identitäten: [STAGE2B-FINDINGS.json](STAGE2B-FINDINGS.json).
Vorschläge R1..R8: [REPARATURVORSCHLAEGE-STUFE2B.md](REPARATURVORSCHLAEGE-STUFE2B.md).
Sicherungen: [STAGE2A-RECOVERY.json](STAGE2A-RECOVERY.json), bisheriger [Recovery-Leitfaden](RECOVERY-LEITFADEN.md).

Nach öffentlicher CI Python 3.12/3.13 und finalem Remote-HEAD-Abgleich verbindlicher STOPP.
Keine Gesamt-CI als grün bezeichnen, solange die dokumentierten Fehler bestehen.
`feature/dwd-core`, `feature/wr103-release-check`, main, bestehende Tags/Releases,
private Entwicklungsbranches und PROD VM101 bleiben unverändert.
