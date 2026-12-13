# Kontrollierte Freigabe und Grenzen – Stufe 2A / Untersuchung 2B

**Christian Köhler – Auftraggeber, ursprünglicher Schöpfer und Projektgründer.**

Betreiberfreigabe vom 13.12.2026 nach Abnahme von Stufe 1, Übergabecommit
`e06cac62400f097ff6a85da6291f826aedcdfb96`. Repository ausschließlich
`TheDaimos/weather-router-dev-pub`, Arbeitsbranch `feature/dwd-baseline-repair`.
Funktionale Basis weiterhin WeatherRouter 1.0.3 / `4cd553e0140fe61e32a18b1802db6d46ce06f2ce`.

## Freigegeben

- **S2-01:** bestätigten Arbeitsstand zusätzlich sichern, bestehende Sicherungen
  erhalten, Recovery und Preservation prüfen, externe Sicherung für den Betreiber
  vorbereiten und tatsächlichen Sicherungsstatus ausweisen.
- **S2-02:** 33 nachgewiesene historische Versionsprobleme auf manifestbasierte
  Produktversion und konsistente Backend-/Lab-/Loaderidentität umstellen.
  Runtime-Version bleibt unverändert. Keine abgeschwächten Assertions; negative
  Gegenproben und einzeln dokumentierte Dateiausnahmen sind Pflicht.
- **S2-03..06:** ausschließlich fachliche Untersuchung, reproduzierbare Gegenproben
  und konkrete Reparaturvorschläge für 23 Zählsollwerte, vier Inventarlücken,
  47 fachliche Abweichungen, 14 JSON-Vertragspfade und Node `206 != 001`.
- Vollständige Regression einschließlich separat erfasster neu erreichter
  Assertions, bisherige 74 Preservation-Tests plus neue Prüfungen, öffentliche
  CI Python 3.12/3.13, Änderungen und Recovery-Referenzen dokumentieren.

## Weiterhin gesperrt

Fachliche Runtime-/Vertrags-/Provider-/Exportreparaturen benötigen **Einzelfreigabe**.
Keine ungeprüfte Synchronisierung der Vertragskopie, keine aus höheren Zählern
abgeleitete OPERA-Freigabe. Keine neuen Features, DWD-Kernimplementierung,
Gezeiten, EOT20, Refactorings, gelöschten/übersprungenen/abgeschwächten Altprüfungen.

OPERA RATE/DBZH/ACRR, Ringpuffer und wissenschaftliche Gates einschließlich
1650/1651/3600 s bleiben geschützt; ebenso DWD, NASA, Mond mit allen 18 Tests,
sämtliche Provider, Consumer V1/V2, GewitterRadar, Aurora, Weather Station Premium,
Extensions, DRA, Export2Git/Datenschutz, native HA-Optionen, gespeicherte
Entscheidungen, Cache/Refresh/Routing/Fallback/Isolation und historisches WR-/GR-Paar.

Keine destruktiven Git-Operationen, Force-Pushes, Änderungen an `feature/dwd-core`,
`feature/wr103-release-check`, main, bestehenden Tags/Releases oder privaten
Entwicklungsbranches. Keine privaten Actions, CI ausschließlich im öffentlichen
DEV-Repository. **PROD VM101 unangetastet.** Kein realer HA-/DRA-Test freigegeben.

## Verbindlicher STOPP

Nach S2-01/S2-02 und Untersuchung 2B: Änderungsbericht, vollständige Dateiliste,
Begründung jeder Preservation-Ausnahme, Gesamtregression, Ergebnisse alter/neuer
Schutztests, verbleibende Identitäten, konkrete Vorschläge, aktualisierte
Recovery-Referenzen und öffentliche CI-Ergebnisse übergeben. Keine grüne
Gesamt-CI behaupten, solange Fehler bestehen. DWD 2a.2 bleibt zurückgestellt.

Die fehlende physisch externe Sicherung und tatsächliche HA-/DRA-Wiederherstellung
bleiben dokumentierte Einschränkungen der abgenommenen Stufe 1. Die vorherigen
Aufträge einschließlich Recovery-Gate und Schutzdokumenten gelten weiter.
