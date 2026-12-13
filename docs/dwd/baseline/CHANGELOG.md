# WR-DWD-BASELINE-01 – Stufe-1-Änderungsnachweis

**Christian Köhler – ursprünglicher Schöpfer und Projektgründer.**

13.12.2026, ausgehend von `4cd553e0140fe61e32a18b1802db6d46ce06f2ce`:

- `36bac74bba43681df325a3eada1db6e58d4b5453`: ausschließlich neue
  Preservation-/Regression-/Recoverywerkzeuge, additive Tests, eigener öffentlicher
  Stufe-1-Workflow, vollständige Klassifikation, Sicherungs-/Restorebelege und Plan.
- `4aa0c68d0f3d0501f7822dbbc3261cc5fd77b707`: plattformneutraler LF-Anker des
  neuen Inventars mit negativer Inhaltsgegenprobe; erste CRLF/LF-CI-Abweichung
  offengelegt, zusätzlicher Wiederherstellungspunkt gesichert.
- Abschlussdokumentation: tatsächliche CI- und Artefaktprüfungen, Status/STOPP,
  gesicherte unabhängige öffentliche Referenzen. Keine weitere Codeänderung.

451 vorhandene Dateien einschließlich sämtlicher Runtime-Komponenten,
bestehender Tests/Verträge/Workflows unverändert. Keine Produktversionsänderung,
Migration, Installation, Änderung von main/Tags/Releases oder privater Quellimport.
Stufe 2 und DWD 2a.2 bleiben gesperrt/zurückgestellt.

## 13.12.2026 – kontrollierte Stufe 2A und Untersuchung 2B

- Bestätigten Übergabestand e06cac6 zusätzlich gesichert und aus Bundle/ZIP/LFS wiederhergestellt; überprüftes externes Betreiberpaket vorbereitet, physische Kopie offen.
- 33 Versionsidentitäten über Manifest-/Backend-/Lab-/Loaderkonsistenz repariert, 21 einzelne eingefrorene Testdateiausnahmen; Runtime und Verträge unverändert.
- 11 negative Versions-/Ausnahmeprüfungen und 10 fachliche Gegenproben ergänzt.
- Sämtliche 74 offenen Identitäten und 14 Map-Pfade untersucht; R1..R8 zur gesonderten Freigabe vorgelegt. Öffentliche CI für f7ed43e: 95/95 gezielte Prüfungen je Python 3.12/3.13; Gesamtregression 1171/1097/73/1/0 weiterhin rot. Keine neue finale Problemidentität. Zwischenrunden mit AST-/Ergebnisdatei-Prüffehlern und deren gezielten Korrekturen vollständig dokumentiert.
- Endgültigen Code aus Bundle/ZIP/LFS wiederhergestellt, finales externes Betreiberpaket separat erzeugt und intern gehasht; physische externe Kopie und reale HA-/DRA-Abnahme bleiben offen.
- STOPP zur Betreiberentscheidung; nur Dokumentation seit geprüftem Commit.
