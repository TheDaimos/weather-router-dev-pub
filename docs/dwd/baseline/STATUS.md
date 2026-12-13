# WR-DWD-BASELINE-01 – Übergabestatus

**Christian Köhler – Auftraggeber und ursprünglicher Projektgründer.**

| Feld | Stand |
|---|---|
| Auftrag | WR-DWD-BASELINE-01 einschließlich WR-DWD-RECOVERY-GATE-01 |
| Arbeitsbranch | `feature/dwd-baseline-repair` |
| Verbindliche Basis | `4cd553e0140fe61e32a18b1802db6d46ce06f2ce` / WeatherRouter 1.0.3 / Loader 333 |
| Stufe 1 | **Umsetzung, Recovery und Stufe-1-Prüfung abgeschlossen – STOPP zur Betreiberprüfung** |
| Stufe 2 | **GESPERRT** |
| DWD 2a.2 | **ZURÜCKGESTELLT** |
| Runtime/Verträge/alte Tests | Alle 451 vorhandenen Dateien unverändert, Ausnahmeliste leer |
| Klassifikation | 107/107: 33 Versionsprüfungen, 23 Zählsollwerte, 4 Inventarlücken, 47 fachlich noch ungeklärt |
| Recovery | Bundle/ZIP/LFS/Offlineumgebung tatsächlich wiederhergestellt; originale 1.0.3-Paketblobs geprüft, 1.0.2-Rückfall separat gesichert |
| Geprüfter Codecommit | `4aa0c68d0f3d0501f7822dbbc3261cc5fd77b707`; Abschlussdokumentation in folgendem Dokumentcommit |
| Preservation | 451 alte Dateien unverändert; **74/74 gezielte Tests lokal und je Python 3.12/3.13 in CI bestanden** |
| Gesamtregression | Lokal und beide CI-Versionen **1.150/1.043/99/8/0**; exakt dieselben 107 historischen Problemidentitäten, Gesamt-CI weiterhin rot |
| Nächster Schritt | **Auf Christians ausdrückliche Stufe-2-Freigabe warten**, keine Reparatur und keine Übernahme nach `feature/dwd-core` |

Prüfbericht: [PRUEFBERICHT-STUFE1.md](PRUEFBERICHT-STUFE1.md).
Plan: [REPARATURPLAN-STUFE2.md](REPARATURPLAN-STUFE2.md).
Sicherungen/Hashes: [ARTIFACTS.json](ARTIFACTS.json).
Wiederaufnahme: zuerst diesen Status, Betreibergrenze und Recovery-Auftrag lesen;
Remote-HEAD erneut verifizieren. Vor Stufe 2 ausdrückliches Okay abwarten.

Bestehender DWD-Konzeptstatus auf `feature/dwd-core` bleibt unberührt.
Keine VM angesprochen, keine reale HA-/DRA-Wiederherstellung behauptet.

Öffentliche Nachweise: [CI-RESULTS.json](CI-RESULTS.json),
[Stufe-1-Preservation](https://github.com/TheDaimos/weather-router-dev-pub/actions/runs/49092489432),
[bestehender public-ci](https://github.com/TheDaimos/weather-router-dev-pub/actions/runs/49092489523).
Der erste Versuch `36bac74…` scheiterte zusätzlich an einem ausschließlich neuen
CRLF/LF-Inventaranker; mit negativen Gegenproben in `4aa0c68…` korrigiert und
in beiden CI-Versionen bestätigt. Keine Altprüfung dafür abgeschwächt.
Nach den Code-Pushes blieben geschützte Branches und FINAL-Tags unverändert.
Abschließende Remote-HEAD-/Lieferhashprüfung nach dem Dokumentationspush im Chat
und lokalen Übergabenachweis. **Stufe 2 bleibt GESPERRT.**
