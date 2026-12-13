# WR-DWD-BASELINE-01 – Abschluss R10-Fall-B / R11

Christian Köhler – ursprünglicher Schöpfer, Projektgründer und Auftraggeber.

**VERBINDLICHER STOPP zur gemeinsamen Prüfung durch Christian, ChatGPT und Claude.**

| Feld | Verifizierter Stand |
|---|---|
| Repository / Branch | `TheDaimos/weather-router-dev-pub` / ausschließlich `feature/dwd-baseline-repair` |
| Bestätigter Ausgangsstand | `37ef07a5c99e742703a971ec06468731000eb81d` |
| Geprüfter Codecommit | `0bf5d519fd2f87e271dfb5a1bdd77131728ed9b3`; danach nur Abschlussdokumentation/Evidenz |
| R10 | Zusätzliche ausdrückliche GBIF-Zustimmung administrativ erteilbar, strikt validiert, persistent und widerrufbar; zentrale GBIF-Abrufschranke schützt auch originale Direktaufrufe und Diagnostik |
| R11 | 38 historische vollständige Provideridentitäten plus genau OPERA; fehlende/zusätzliche/ausgetauschte/doppelte Provider abgelehnt |
| Python gesamt | **1215/1215 bestanden**, null Fehler, Fehlschläge oder übersprungene Tests; lokal und öffentliche Python 3.12/3.13 |
| Preservation | **139/139 bestanden**, alle bisherigen 115 Identitäten erhalten |
| Historische Probleme | **107/107 Pythonproblemidentitäten behoben**, keine neue finale Pythonproblemidentität |
| Strukturfolgebefund | **227 statt 230 öffentliche Fähigkeiten erwartet**; historische Capabilityzählung jetzt erreicht, kein weiterer Fix autorisiert |
| Öffentliche CI | Preservation **grün**, public-ci **rot ausschließlich wegen Struktur**; keine Gesamtfreigabe |
| Node / JS / Datenschutz / Distribution | Bestanden, ursprünglicher Export unverändert erhalten |
| Mond / OPERA | 18 Mondtests und sechs Default-/Freigabe-/Aktualitätsprüfungen bestanden; Runtime unverändert |
| Runtime | 175/183 Originalblobs identisch; sechs genehmigte vorhandene Dateien plus neues GBIF-Modul dieser Iteration; frühere GVP-/Exportkorrekturen unverändert |
| Defaults und Verträge | Allgemeine Provider-/Domaindefaults, gespeicherte AUS-/Leerlistenentscheidungen, Entitäten und öffentliche Consumer-V1/V2-Verträge unverändert |
| Recovery | Ausgangsstand und neuer Code tatsächlich aus Bundle/ZIP/LFS wiederhergestellt; alte 128 Artefakte erneut gehasht, neues Betreiberpaket separat lokal vorbereitet |
| Grenzen | Keine physisch externe Kopie, keine reale HA-/DRA-Wiederherstellung oder Installation; keine VM kontaktiert |
| Weitere Arbeit | Zusätzliche Strukturkorrekturen, DWD-Kern, Merge und Veröffentlichung nicht freigegeben |

[Vollständiger Prüfbericht](R10-R11-PRUEFBERICHT.md), [Änderungs-/Abrufpfadinventar](R10-R11-IMPLEMENTIERUNGSINVENTAR.md),
[einzelne Ausnahmen](R10-R11-EXCEPTIONS.json), [alle 107 IDs/Befundvergleich](R10-R11-FINDINGS.json),
[Recovery und SHA256](R10-R11-RECOVERY.json), [Consent-/Optionsrückfall](R10-R11-RECOVERY-LEITFADEN.md).

[Preservation 49155248698](https://github.com/TheDaimos/weather-router-dev-pub/actions/runs/49155248698),
[public-ci 49155248703](https://github.com/TheDaimos/weather-router-dev-pub/actions/runs/49155248703),
[CI-Artefakte/Jobs](R10-R11-CI-RESULTS.json), [lokale Regression](R10-R11-REGRESSION.json).

Der Abschlusscommit enthält nur Dokumentation/Evidenz. Anschließend tatsächlichen
Remote-HEAD erneut lesen, sauberen Arbeitsbaum und geschützte Referenzen bestätigen;
finales Bundle und versionierter lokaler Übergabenachweis sichern diesen Stand.
Vorige Berichte und Sicherungen bleiben erhalten. Kein Merge/Release, kein DWD-Kern,
keine privaten Actions, keine Änderungen an main/geschützten Branches/Tags/PROD VM101.
