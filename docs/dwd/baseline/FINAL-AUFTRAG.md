# WR-DWD-BASELINE-01 – R9, R8b und R10

**Christian Köhler – Auftraggeber, ursprünglicher Schöpfer und Projektgründer.**

Freigabe 13.12.2026 nach Abnahme R1–R8, bestätigter Übergabestand
`ae18b4239c8957efa390a285e79b392bb2d34dde`, geprüfter Vorgängercode
`707f05229577731f03e86d67719e2bd67504b08d`. Ausschließlich
`TheDaimos/weather-router-dev-pub@feature/dwd-baseline-repair`.

- **R9 freigegeben:** Produktversionsprüfungen in `scripts/verify_m2_structure.py`
  gezielt auf tatsächliches Manifest und konsistente Backend-/Loader-/Frontend-
  Identität umstellen, vorhandenen Helper nutzen, Produkt und API strikt trennen,
  negative Gegenproben. Sämtliche anderen Struktur-/Architektur-/Vertrags-/Inventar-
  checks erhalten. Weitere erst danach sichtbare Befunde nur einzeln klassifizieren.
  Keine Runtimeänderung und keine pauschale weitere Strukturreparatur.
- **R8b freigegeben:** nur `_rdGitExport` gezielt korrigieren. Auswahl-/Trace-
  Übereinstimmung erhalten; Testmetadaten in neues Objekt kopieren, alte Nummer
  ausschließlich dort entfernen, ausschließlich gültige historische Nummer eines
  registrierten Katalogeintrags einsetzen. Keine erfundene Nummer, Rohtrace oder
  Traceidentität ändern. Historische Nummerierung, bestehende Archive, Backend-
  Export, Consumer-Verträge und Schemas unverändert. Acht bisherige Fälle und
  zusätzliche negative Discovery-/Metadaten-/Trace-/Konflikt-/Datenschutzprüfungen.
  Begrenzte Frontendwirkung ausdrücklich dokumentieren, keine universelle Garantie
  für fremde Backendaufrufer. Exakte Funktionsausnahme im Preservation-Gate.
- **R10 fachliche Aufklärung:** spezielle GBIF-Schutzsemantik
  `domain_opt_in_hard_gate` und `keep_existing_domain_opt_in` verbindlich.
  Registrierung, Providerdefault, Fachbereich, Routing, Profil, ausdrückliche
  Betreiberentscheidung und Netzwerkabruf getrennt tatsächlich prüfen.
  Fall A: drei Testannahmen nur nach vollständigem Äquivalenznachweis korrigieren,
  keine Runtimeänderung. Fall B: STOPP für diesen Einzelfall und minimaler Vorschlag
  mit ursprünglicher Semantik, aktueller Abweichung, Dateien, Bestands-/Neuinstallations-,
  Options-/Provider-/Consumerfolgen und Rückfall. **GBIF-Runtimeänderung gesperrt.**

Vor Änderungen neuen Wiederherstellungspunkt erzeugen und tatsächlich prüfen,
alle alten Sicherungen erhalten. Alle 105 Preservation-Identitäten erhalten,
jede neue Dateiausnahme einzeln dokumentieren. Runtimeänderung ausschließlich
R8b; bereits genehmigte GVP-Header-URL unverändert erhalten. Keine Provider-
änderung, insbesondere OPERA/DWD/NASA/Mond, keine neuen Features oder Refactorings.

Danach vollständige Pythonregression, Preservation, Struktur/Verträge,
Node/JavaScript, Datenschutz/Distribution, alle 18 Mondtests, OPERA-Gates und
Aktualität, öffentliche Python-3.12/3.13-CI, Identitätenvergleich, Recovery/Hashes,
Dokumentation, Commit und tatsächlichen Remote-HEAD-Abgleich durchführen.
Keine Tests löschen, überspringen oder abschwächen.

Geschützte Branches `feature/dwd-core`, `feature/wr103-release-check`, main,
bestehende Tags/Releases, private Entwicklungsbranches und PROD VM101 unverändert.
Keine privaten Actions, Force-Pushes, destruktiven Git-Operationen, Gezeiten/EOT20,
DWD-Kern, automatische Übernahme, Merge oder Veröffentlichung.
**Verbindlicher STOPP zur gemeinsamen Prüfung nach Abschluss.**
