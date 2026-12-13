# DWD-Kern 2a.2 – Vorprüfung: bestehende Baseline nicht grün

**Christian Köhler – ursprünglicher Schöpfer und Projektgründer.**

Stand: 13.12.2026. **Phase 2a.2 ist nicht abgeschlossen.** Der Kern wurde noch
nicht implementiert, importiert oder registriert. Die Freigabe vom 13.12.2026 in
[STATUS.md](STATUS.md) bleibt erhalten; das vollständige lokale Testgate ist
bereits im unveränderten Eingangsstand nicht erfüllt.

## Geprüfter Stand und Ergebnisse

Repository `TheDaimos/weather-router-dev-pub`, ausschließlich `feature/dwd-core`.
Eingangscommit `e471ed871125757fa7935b11dc02dfd06962a80d` wurde per Fast-forward
aus dem tatsächlichen Remote-Branch übernommen. Vor der Prüfung war der
Arbeitsbaum sauber; keine neue Code-, Test-, Vertrags- oder Workflowdatei war vorhanden.

```powershell
python -B -X utf8 -m unittest discover -s tests -p 'test_*.py' -v
python -B -X utf8 tests/wr_public_distribution_guard.py
python -B -X utf8 scripts/verify_m2_structure.py
node tests/test_git_export_frontend.cjs
git diff --stat d98a6c1dcf722e79a1480336582b6fadd13ac84b e471ed871125757fa7935b11dc02dfd06962a80d -- custom_components contracts tests scripts .github
```

| Prüfung | Tatsächliches Ergebnis |
|---|---|
| Vollständige bestehende Python-Suite | **1.108 ausgeführt: 1.001 bestanden, 99 Fehlschläge, 8 Fehler, 0 übersprungen**, Exit 1. |
| Wiederholung zur strukturierten Fehlererfassung | Identische 1.108/99/8/0; keine Testauswahl, keine Monkeypatches, keine geänderten Assertions. |
| Verteilungsschutz | Bestanden; keine Veröffentlichungsfreigabe daraus abgeleitet. |
| Strukturprüfung | Exit 1: `runtime consumer capability map differs from contract draft`. |
| Git-Export-Frontendtest | Exit 1 in `tests/test_git_export_frontend.cjs:115`: tatsächlich `206`, erwartet `001`. |
| Vergleich mit Runtimebasis `d98a6c1` | Leerer Diff für `custom_components`, `contracts`, `tests`, `scripts`, `.github`. Die vorhandenen Fehler stammen nicht aus DWD-Code dieser Phase. |

Lokale Werkzeuge: Python 3.12.10, Git 2.55.0.windows.5, Node 24.20.0,
PowerShell 7.6.9 unter Windows. Keine Abhängigkeit wurde geändert oder neu
installiert. Die acht Python-Fehler sind sieben `AttributeError` aus nicht
mehr passenden Versions-RegEx und ein `StopIteration` bei fehlendem
Provider-Inventareintrag; keine fehlenden Python-Pakete.

Maschinenlesbarer Nachweis mit **allen 107 betroffenen Test-IDs**, Ergebnisarten,
Umgebung und CI-Referenz: [BASELINE-2a.2.json](BASELINE-2a.2.json).
Die Datei enthält keine vollständigen Source-Dumps aus Assertion-Fehlermeldungen
und keine privaten Diagnose-/Standortdaten. Es wurden keine DWD-Liveabfragen oder
HA-/Companiontests durchgeführt.

## Konkrete Ursachen und erforderlicher separater Reparaturumfang

Diese Befunde sind keine Erlaubnis, die betreffenden geschützten Dateien zu ändern.
Nicht alle Fehlschläge dürfen pauschal als veraltete Tests abgetan werden:
Opt-in-, Provenienz- und Zeitsemantik müssen fachlich erhalten bleiben.

| Bereich | Konkreter Befund | Abzugrenzender Reparaturschritt vor dem DWD-Code-Push |
|---|---|---|
| Runtime und Vertragskopie | `consumer_capability_map.json`: 39 Provider, 283 interne, 230 öffentliche Fähigkeiten; `contracts/consumer_v1/capability-map.draft.json`: 38/280/227. Nur Runtime enthält `opera` und `weather.opera.rate_history`, `.rate_discovery`, `.dbzh_discovery`. | Den akzeptierten OPERA-Vertragsstand feststellen; Kopie, Semantik-/Routinginventare und tatsächliche Capability-/Providerzuordnung konsistent nachführen. Keine Fähigkeit entfernen oder Vertragssemantik still ändern, nur um Zahlen zu erfüllen. |
| Versionsprüfungen | `const.py` liest die Produktversion aus `manifest.json`; Loader ist `1.0-loader-330`. `tests/wr_public_version_contract.py` und mehrere direkte Test-RegEx verlangen dagegen literal `0.10.*` bzw. `0.10-loader-*`. | Versionsprüfungen an die bestehende autoritative 1.0-Versionsermittlung anpassen, mit negativer Prüfung widersprüchlicher Oberflächen. Runtime nicht auf eine alte DEV-Version zurücksetzen. Bestehende Tests nur nach ausdrücklicher Freigabe ändern. |
| Inventare/Zahlen | Tests erwarten 280 interne Fähigkeiten, teilweise 227 öffentliche und 38 Provider. P6-Inventare enthalten keine passende OPERA-Zuordnung; dadurch u. a. `StopIteration`. | Genehmigten aktuellen Bestand gegen echte Registry/Verträge auditieren, vollständige Zuordnungsprüfungen erhalten. Zahlen nicht bloß erhöhen oder Assertions entfernen. |
| Defaults/Opt-in | Mehrere Tests verlangen `default_enabled=false`, während aktuelle Provider-/Registryangaben davon abweichen. | Je betroffener Quelle akzeptierten Default und Netzwerk-Opt-in feststellen; keine automatischen Default-/Provideränderungen im DWD-Auftrag. Dieser Teil kann eine fachliche Entscheidung erfordern. |
| Aurora-/Zeit- und Diagnostikprüfungen | Zwei Tests suchen eine ältere konkrete `valid_time`-Zuweisung; ein Diagnostiktest erwartet einen nicht vorhandenen UI-Text. | Vor Anpassung verifizieren, dass Beobachtungs-/Vorhersagezeit und Statusfeedback weiterhin korrekt erhalten bleiben. Keine Zeitsemantik abschwächen, keine Runtime nur für einen Stringtest umschreiben. |
| Git-Export | Der Frontendtest erwartet Capability-UI-Nummer `001`, erhält `206`. | Nummerierung und aktuell angezeigten Katalogkontext gegen geltenden Exportstandard prüfen; Regressionstest und Implementierung bewusst abgleichen. Keine erfundene UI-Nummer akzeptieren. |

Diese Arbeiten betreffen ausdrücklich geschützte bestehende Tests,
Verträge/Consumer-Metadaten und möglicherweise fachliche Defaultentscheidungen.
Sie sind kein Bestandteil der freigegebenen isolierten Kernextraktion.
Alternative: Christian stellt auf `feature/dwd-core` einen bereits überprüften,
grünen Ausgangsstand bereit, danach wird derselbe unveränderte Gesamtlauf wiederholt.
Keine bloße Gate-Ausnahme und kein Ausblenden fehlgeschlagener Tests empfohlen.

## Bereits vorhandene GitHub-Evidenz

Der GitHub-Connector liefert für die Runtimebasis
`d98a6c1dcf722e79a1480336582b6fadd13ac84b` den abgeschlossenen, fehlgeschlagenen
[public-ci-Lauf 1411](https://github.com/TheDaimos/weather-router-dev-pub/actions/runs/45457051318).
Beide Jobs `validate (3.12)` und `validate (3.13)` scheiterten bei Python-Tests,
Strukturprüfung und Git-Export. Verteilungsschutz und JS-Syntax bestanden.
Der tatsächlich gelesene Log von Job `138669233730` (Python 3.12.16 unter Linux)
meldet ebenfalls **1.108 Tests, 99 Fehlschläge, 8 Fehler**, denselben Map-Konflikt
und denselben Git-Export-Befund `206 != 001`.

Das ist ein **bereits vorhandener Lauf der identischen Runtimebasis**, kein neu
grüner Feature-Branch-Lauf und kein Nachweis einer DWD-Implementierung. Für den
Dokumentcommit `e471ed8` wurde kein Push-Lauf gefunden (`[skip ci]`). Ein neuer
Code-Push zum Umgehen des lokalen Gates wurde nicht durchgeführt. Keine
Workflowänderung, kein Rerun und kein Eingriff in main.

## Übergabe und Grenze

Nach Auftrag Teil C wird vor der Unterbrechung der Nachweis einschließlich
Status dokumentiert und ausschließlich auf `feature/dwd-core` mit `[skip ci]`
committed/gepusht. Dies ist ein Dokumentationscommit, kein Code-Push und kein
Abschluss von 2a.2. Runtime, Provider, Verträge, bestehende Tests, Workflows und
Lizenzen bleiben bytegleich zum Eingangsstand; noch keine neuen Kerntests.

**Erforderliche Entscheidung:** gesonderter Auftrag zur oben abgegrenzten
Baseline-Reparatur einschließlich Freigabe betroffener bestehender Tests/
Vertragskopien, oder Bereitstellung einer grünen korrigierten Basis.
Die bisherige 2a.2-Freigabe ersetzt diese zusätzliche Berechtigung nicht.
Bis dahin kein Kern-Code-Push und keine Behauptung, public-ci sei grün.
Keine installierbare Version/ZIP/Demo oder neue Abhängigkeit entstanden.
