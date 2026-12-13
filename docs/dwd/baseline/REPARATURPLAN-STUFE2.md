# WR-DWD-BASELINE-01 – Reparaturplan, Stufe 2 gesperrt

**Christian Köhler – ursprünglicher Schöpfer und Projektgründer.**

**Historischer Plan aus Stufe 1. Aktueller Freigabeumfang: ausschließlich S2-01/S2-02 sowie Untersuchung S2-03..06, siehe [AUFTRAG-STUFE2A.md](AUFTRAG-STUFE2A.md). Weitergehende Reparaturen bleiben gesperrt.**

Stufe 1, Stand 13.12.2026. Arbeitsbasis ausschließlich
`4cd553e0140fe61e32a18b1802db6d46ce06f2ce` (WeatherRouter 1.0.3,
Loader `1.0-loader-333`). Kein Reparaturpunkt dieses Plans wurde umgesetzt.

## Vollständige Einzelklassifikation

[CLASSIFICATION-107.json](CLASSIFICATION-107.json) enthält für jede der 107
Identitäten: FAIL/ERROR, Kategorie, konkrete Testdatei/Zeile, geprüften
Quellcommit, Ursachenbefund, Reparaturvorschlag und Freigabegrenze.
Der jeweilige technische Beleg gilt nur für die tatsächlich scheiternde
Assertion, nicht automatisch für danach nicht erreichte Assertions.

| Betreiberkategorie | Anzahl | Einordnung |
|---|---:|---|
| 1 Veraltete Versionsprüfung | 33 | Literal-/RegEx-Erwartung `0.10.*` bzw. `0.10-loader-*` gegenüber tatsächlicher Manifestversion 1.0.3/Loader 333. Sieben der acht Python-Errors entstehen hier durch `.group()` auf einem fehlenden Match. |
| 2 Veralteter Test-Sollwert | 23 | Nachweislich eingefrorene Bestandszähler, u. a. 280 statt 283 interne, 227 statt 230 öffentliche Fähigkeiten, 38 statt 39 Provider. Das beweist Zahlenwachstum, nicht automatisch die fachliche Zulässigkeit jeder Capability. |
| 3 Belegt veraltete Vertragskopie | 0 | Formaler Drift allein entscheidet nicht, welche Semantik autoritativ ist. Die betreffenden Fälle bleiben unter 7. |
| 4 Belegter Runtime-/Vertragsfehler | 0 | Keine neue fachliche Schuldzuweisung ohne reproduzierbaren Verhaltenstest. Dies bedeutet nicht „Runtime fehlerfrei“. |
| 5 Fehlerhafte Testumgebung | 0 | Vollständige identische Reproduktion mit installierten bestehenden Mondabhängigkeiten und zusätzlich offline wiederhergestellter Umgebung. |
| 6 Fehlender/nicht mehr gültiger Testbestand | 4 | P6-Provider-/Routeninventar enthält OPERA nicht vollständig; ein `StopIteration` sowie fehlende OPERA-Zuordnungen. |
| 7 Noch ungeklärte fachliche Abweichung | 47 | Vertragskopie, Providerdefaults/-rollen, Aurora-Zeitnormalisierung und Diagnostiktext sind gegen die ursprüngliche Freigabe zu prüfen. Keine automatische Entwarnung. |
| **Gesamt** | **107** | **99 Fehlschläge und 8 Fehler** |

Zusätzlich zur Pythonliste bleibt der eigenständige Node-Exporttest rot
(`206 != 001`); er ist keine 108. Python-Identität. Strukturprüfung scheitert
weiter am Map-Drift. [MAP-DRIFT.json](MAP-DRIFT.json) listet die 14 abweichenden
JSON-Pfade auf; die Inhalte werden nicht in dieser Stufe synchronisiert.

## Abfolge nach ausdrücklicher Stufe-2-Freigabe

1. **S2-01 – erneute Sicherung und Gate:** aktuellen bestätigten Reparatur-HEAD
   sichern; keine Übernahme nach `feature/dwd-core`. Preservation-Gate und
   historischen Fehlerbestand zuerst erneut prüfen. Stage-1-Ausnahmeliste ist leer.
2. **S2-02 – Versionsprüfung:** bestehenden Helper
   `tests/wr_public_version_contract.py` und direkte historische RegEx gezielt
   auf die tatsächliche, manifestbasierte Versionsermittlung und konsistente
   Loader-/Frontendidentität umstellen. Nicht Runtime zurück auf `0.10` ändern.
   Negative Fixtures für widersprüchliche Manifest-/Frontend-/Loaderangaben,
   fehlende/mehrdeutige Deklarationen und falsche Produkt-/Vertragsversion ergänzen.
3. **S2-03 – Katalog und Inventare:** vollständige Provider-/Capabilitymengen
   gegen den zugelassenen OPERA-Ausbau auditieren. RATE/DBZH-Discovery und
   History nicht als wissenschaftlich freigegebene Raster interpretieren.
   Nachweislich veraltete Inventare vervollständigen; keine bloße Zahlenerhöhung,
   keine entfernten alten Fähigkeiten, keine Profilpriorisierung. Neue Elemente
   müssen genaue Resource-/Zeit-/Coverage-/Quellen-/Eligibilitysemantik besitzen.
4. **S2-04 – Vertragskopie:** die 14 Pfade im Drift feldweise prüfen. Herkunft
   und freigegebenes Verhalten der aktuellen Runtime ermitteln; erst dann als
   veraltete Kopie (Kategorie 3) oder tatsächliche Vertragsabweichung
   klassifizieren. Beabsichtigte öffentliche Semantikänderungen bleiben ein
   separater Betreiberentscheid, auch nach Stufe-2-Freigabe.
5. **S2-05 – Defaults und Rollen:** Registry, Provider-Metadaten, globale Router-
   und Fachbereichsfreigabe, wissenschaftliche Gates, neue Installationen und
   gespeicherte Entscheidungen getrennt prüfen. Der aktuelle Code nennt die
   Aktivierung der Standardprovider für neue 1.0-Installationen; das ersetzt
   keine fachliche Auslegung historischer Opt-in-Anforderungen. Keine Quelle
   zur Testberuhigung deaktivieren, gespeicherte Optionen niemals überschreiben.
6. **S2-06 – Aurora-Zeit und Diagnostik/Export:** echte normalisierte Mess- und
   Prognosezeiten, fehlende Zeit, Zeitzone/Offset, registrierte Zeitsemantik und
   Feedalter testen. Erst nach Äquivalenznachweis alte Stringassertions ersetzen.
   Exportnummer muss aus dem wirklich angezeigten Katalogkontext stammen, mit
   unveränderter Traceidentität und Datenschutz; `206` weder blind akzeptieren
   noch auf `001` fest verdrahten. Kein globaler Fallback.
7. **S2-07 – Gesamtprüfung:** vollständige bestehende Suite und neue negative
   Tests, Struktur-/Verträge, JS-/Frontend, Preservation, Paket- und
   Datenschutznachweise lokal ausführen. Alte Tests nicht löschen/überspringen;
   jede geänderte Assertion benötigt ihren fachlichen Ersatz und Nachweis.
8. **S2-08 – öffentliche CI und STOPP:** ausschließlich den Reparaturbranch
   pushen, Python 3.12/3.13 wirklich grün prüfen. Christian entscheidet separat
   über die Übernahme der korrigierten Basis und die weitere DWD-Entwicklung.

## Änderungsausnahmen und Sperren

In Stufe 1 sind alle **451 vorhandenen Dateien**, einschließlich 183
Runtime-Komponentenblobs, bestehender Tests, Vertragskopien und Workflows,
eingefroren. Ausschließlich neue Dokumentation, Gatewerkzeuge, additive Tests
und ein eigener branchgebundener Prüfworkflow wurden ergänzt.

Für Stufe 2 sind Ausnahmen pro Datei und Git-Blob zu beantragen/dokumentieren:
Grund, erwartete Semantik, Gegenprobe, konkrete Regression und gültiger
Betreiberentscheid. Das Gate darf nicht pauschal auf „alle Tests/Verträge frei“
umgestellt werden. Runtime-Ausnahmen nur für nachgewiesene Fehler und minimalen
Eingriff; neue Features, Gezeiten, EOT20 und Refactorings bleiben ausgeschlossen.

Der ursprüngliche `public-ci` bleibt in Stufe 1 erwartungsgemäß rot. Der neue
Preservation-Workflow unterdrückt die historische Gesamtregression nicht und
liefert bei ihren Fehlern ebenfalls Exit 1. Bestandsschutz grün und historische
Gesamtregression rot sind getrennte Ergebnisse, keine Gesamtfreigabe.
