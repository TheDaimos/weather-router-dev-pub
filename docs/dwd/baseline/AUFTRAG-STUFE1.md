# WR-DWD-BASELINE-01 – verbindliche Stufe-1-Grenze

**Christian Köhler – Auftraggeber, Projektinhaber und ursprünglicher Schöpfer.**

Konsolidierte Betreiberfreigabe vom 13.12.2026. Diese Datei hält den wirksamen
Auftragsumfang fest; sie ersetzt keine historischen Schutzregeln.

- Repository: `TheDaimos/weather-router-dev-pub`.
- Einziger Arbeitsbranch: `feature/dwd-baseline-repair`.
- Verbindlicher Ausgangscommit: `4cd553e0140fe61e32a18b1802db6d46ce06f2ce`.
- Funktionale Referenz: WeatherRouter 1.0.3. Geschützter Rückfall: 1.0.2 FINAL.
- Private Kandidaten und öffentlicher FINAL-Quellstand ausschließlich lesend.
- **Stufe 1 freigegeben:** Ausgangsbasis verifizieren/sichern, Recovery-Gate
  einschließlich praktischer Wiederherstellung, alle 107 historischen
  Testprobleme klassifizieren, automatisiertes Preservation-Gate implementieren,
  detaillierten Reparaturplan sowie Ergebnisse/Sicherungsreferenzen dokumentieren.
- **Danach STOPP zur Betreiberfreigabe. Stufe 2 gesperrt. DWD-Phase 2a.2 zurückgestellt.**
- Keine tatsächlichen Runtime-/Vertragsreparaturen, Features, Gezeiten, EOT20
  oder ungefragten Refactorings. Keine alten Tests löschen/überspringen/abschwächen.
- Unverändert: `feature/dwd-core`, `feature/wr103-release-check`, main, bestehende
  Tags/Releases und private Entwicklungsbranches. Keine destruktiven Git-Befehle.
- Öffentliche CI ausschließlich im DEV-Prüfrepo, keine privaten Actions,
  keine PROD-VM101-Aktion. Reale Tests nur DEV VM109 nach Freigabe.

Alle Provider, Consumer V1/V2, Profile, Extensions, OPERA einschließlich
wissenschaftlicher/experimenteller Schranken und gespeicherter Entscheidungen,
DWD/NASA, Mond, Wind/Temperatur/Synoptik, GR, Aurora, WSP, DRA, Export2Git,
native HA-Optionen sowie Cache-/Routing-/Fallback-/Fehlerisolation bleiben
geschützt. Unabhängige Komponenten dürfen einander weder blockieren noch
verzögern oder still ändern. Historisches WR-/GR-Referenzpaar zusätzlich erhalten.

Detailauftrag: [WR-DWD-RECOVERY-GATE-01](../WR-DWD-RECOVERY-GATE-01.md).
Historische Dokumentidentitäten: [REFERENCES.json](REFERENCES.json).
Technische Ergebnisse: [PRUEFBERICHT-STUFE1.md](PRUEFBERICHT-STUFE1.md).

Christian und ChatGPT müssen die Entwicklung ohne Claude/Codex übernehmen und
auf einen überprüften Stand zurückführen können. Deshalb sind unabhängige
Artefakte und tatsächlich ausgeführte Wiederherstellung Pflicht; Dokumentation
oder grüne Teilprüfungen allein sind kein vollständiger Abnahmenachweis.
