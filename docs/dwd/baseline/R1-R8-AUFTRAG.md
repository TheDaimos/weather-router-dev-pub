# WR-DWD-BASELINE-01 – kontrollierte Einzelfreigaben R1–R8

**Christian Köhler – Auftraggeber, ursprünglicher Schöpfer und Projektgründer.**

Betreiberauftrag 13.12.2026, bestätigter Übergabestand
`1fc00b07519b9a50975f55141d0e159dbd380d7b`. Ausschließlich öffentliches Repository
`TheDaimos/weather-router-dev-pub`, Branch `feature/dwd-baseline-repair`.
Die bisherige Stufe 2A/Untersuchung 2B ist abgenommen, alle bisherigen Schutz-,
Recovery- und Regression-Gates bleiben verbindlich.

## Genehmigter Umfang

1. **R1 bedingt:** exakt 14 vorhandene OPERA-Metadaten-Vertragspfade nach
   Bestätigung der historischen Semantik korrigieren. Metadata Discovery Only,
   nicht numerisch, keine Messwerte, Raster, zusätzliche Freshness-/Coverage-
   Autorität, kein gemeinsamer Niederschlagsraster-Intent und keine automatische
   wissenschaftliche RATE-/DBZH-/ACRR-Freigabe. Keine OPERA-Runtimeänderung.
   Ohne hinreichenden historischen Beleg separat zurückstellen.
2. **R2 nach R1:** genau die drei bestehenden Metadatenfähigkeiten in Katalog-
   und Inventarprüfungen berücksichtigen. Historische Sollstände behalten und
   eine nachvollziehbare Delta-Bilanz verwenden. Keine Fähigkeit entfernen oder
   umklassifizieren. Knoten, Kanten, Ressourcen, Zeit, Quellen und Coverage streng
   weiterprüfen. Datierte P5-/P6-Dokumente nicht pauschal überschreiben.
3. **R3 bedingt, nur Tests/Inventare:** Standardprovider-Aktivierung für
   Neuinstallationen war zur ersten FINAL-Version beabsichtigt. Gespeicherte
   Entscheidungen, leere Listen, Router-AUS und Sidebar-AUS vollständig erhalten.
   Wissenschaft, Zugang, Lizenzen, Experimente und zwingende produktspezifische
   Opt-ins bleiben unabhängig. Unklare Einzelpflichten zurückstellen. Keine
   Runtime-Defaults ändern und keine Provider zur Testberuhigung deaktivieren.
4. **R4 isolierte Runtime-Ausnahme:** ausschließlich GVP-User-Agent-Header-URL
   und unmittelbar zugehörige Tests; bevorzugt offizielles öffentliches Projekt
   `https://github.com/TheDaimos/weather-router-pub`. HTTP-Identifikation prüfen;
   Providerrevision, Vulkanrollen, Quellenklassen, Abruflogik und übrige Funktionen
   unverändert lassen. Einzelne ausdrückliche Preservation-Ausnahme erforderlich.
5. **R5:** alte Aurora-Quellwortlautprüfungen durch Verhalten der tatsächlichen
   Zeitnormalisierung ersetzen. Observation Time/Messzeit und Forecast Time/
   Gültigkeitszeit getrennt, UTC/Offsets normalisieren, Ungültiges ablehnen,
   fehlende Messzeit niemals durch Abrufzeit ersetzen. Kein Provider-/API-Eingriff.
6. **R6 nach R1:** nur die drei belegten nicht numerischen OPERA-Metadatenobjekte
   in Tests entsprechend behandeln; numerische Ressourcen streng weiterprüfen.
   Keine erfundenen Größen/Einheiten/Messwerte und keine Runtimeänderung.
7. **R7:** aktuellen Export2Git-Buttontext und reale Tracebindung funktional
   prüfen; Runtime und Exportlogik unverändert.
8. **R8a:** Anzeige/Archiv anhand des stabilen echten Katalogs vergleichen;
   historische Nummern unverändert, weder 001 noch 206 pauschal fest verdrahten.
   **R8b ausschließlich Untersuchung:** unbekannte Discovery-ID mit archiviertem
   Platzhalter NEU separat untersuchen und minimalen Vorschlag zu Format,
   Tracebindung, Archiv- und Consumer-Kompatibilität erstellen. Runtime-Reparatur
   und Formatänderung nicht freigegeben.

## Schutz, Prüfung und STOPP

Vor Änderungen neuen Wiederherstellungspunkt erzeugen und tatsächlich prüfen;
alte Sicherungen erhalten. Jede geänderte Datei einzeln mit Ausgangs-/Zielblob,
Grund und Funktionsnachweis dokumentieren. Alle 95 bisherigen Preservation-
Prüfidentitäten erhalten und erforderliche Gegenproben hinzufügen. Keine Tests
löschen, überspringen oder abschwächen, keine pauschalen Dateiausnahmen.

Vollständige lokale Regression, Preservation, Struktur/Verträge, JS-/Node-Tests
und öffentliche Python-3.12/3.13-CI tatsächlich ausführen; verbleibende Identitäten
vergleichen und sämtliche Runtime-/Vertragsänderungen dokumentieren. Anschließend
committen, ausschließlich den Reparaturbranch synchronisieren und **verbindlicher
STOPP zur gemeinsamen Prüfung durch Christian, ChatGPT und Claude**.

Keine neuen Features, DWD-Kern, Gezeiten, EOT20 oder Refactorings. Keine OPERA-
Freigabeänderung, keine Änderungen an DWD, NASA oder Mond, keine ungeprüften
Consumer-Vertragsänderungen. `feature/dwd-core`, `feature/wr103-release-check`,
main, bestehende Tags/Releases und private Entwicklungsbranches bleiben geschützt.
Keine privaten Actions, CI nur im öffentlichen DEV-Repository. Keine Force-Pushes,
destruktiven Git-Operationen, automatischen Merges oder Veröffentlichungen.
PROD VM101 unangetastet; reale HA-/DRA-Abnahme nicht Bestandteil dieses Auftrags.

Historischer Semantiknachweis ohne private Quelltextübernahme:
[R1-HISTORISCHE-SEMANTIK.json](R1-HISTORISCHE-SEMANTIK.json).
