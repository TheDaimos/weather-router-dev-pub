# WR-DWD-BASELINE-01 – R12 Strukturabschluss und Gesamtregression

Christian Köhler – ursprünglicher Schöpfer, Projektgründer und Auftraggeber.

Ausschließlich `TheDaimos/weather-router-dev-pub@feature/dwd-baseline-repair`.
Bestätigte Basis `ec72ceb781f949eda30c643d89ed0cffc3931345`;
geschützter vorher geprüfter Code `0bf5d519fd2f87e271dfb5a1bdd77131728ed9b3`.
Geprüfter neuer Codecommit: `a93d1a821b1de86083355b8a6b41eed006b4685f`.
Danach nur Abschlussdokumentation/Evidenz; endgültige Synchronisation separat verifiziert.

## Wiederaufnahme und Sicherung

Die Nutzungslimit-Unterbrechung hat keinen fachlichen STOPP ausgelöst. Tatsächlicher
Worktree rekonstruiert: HEAD ec72ceb, sechs staged R12-Dateien, kein Runtime-/Vertrags-
Diff. Neuer Prechange-Checkpoint und 22 Strukturgegenproben sowie vorige zehn
Scope-/Versions-/Exportgegenproben waren vollständig abgeschlossen. Logs mit
abschließendem `OK`, JSON vollständig lesbar; kein unvollständiges Sicherungsartefakt
oder unterbrochener fortzusetzender Testlauf gefunden. Diese Pakete nicht neu gebaut.
Offene Gesamtregression/Preservation, Realabnahmeplan, CI und Übergabe anschließend
fortgesetzt; ihre vollständigen Läufe enthalten die Gegenproben regulär erneut.

Vor Änderungen Checkpoint `C:/Git/Recovery/WR-DWD-BASELINE-01/R12-prechange-ec72ceb`
aus Bundle, Quell-ZIP und echten LFS-Payloads tatsächlich separat wiederhergestellt:
540 Quelldateien, 184 Runtimekomponenten, 38 LFS-Payloads, Tree
`70876276b466a9a14b16588784e8b18b29017e08`. Commit-/Tree-/Blob-/SHA256-Identitäten
und Git-fsck geprüft. Alle vorherigen Sicherungen bleiben erhalten.

## R12: vollständige historische Identitäten und Semantik

`scripts/verify_m2_structure.py` ersetzt die historische Capabilityzählung durch
`_verify_capability_delta`: ursprünglicher vollständiger Katalog mit
38 Providern / 280 internen / 227 öffentlichen Capabilities, unverändert gehasht,
plus ausschließlich das bereits genehmigte OPERA-Metadatendelta.
[Separat verankerte Ergänzungen](R12-APPROVED-OPERA-DELTA.json) enthalten die exakten
drei internen/öffentlichen IDs samt sämtlichen bestehenden Metadaten-/Consumer-
Zuordnungen. Erwarteter aktueller Stand: 39/283/230. Zahlen sind nur zusätzliche
Konsistenzbedingungen, nicht der eigentliche Identitätsnachweis.

Die vollständige rekonstruierte Map muss kanonisch JSON-identisch sein. Dadurch
bleiben sämtliche historischen Zuordnungen und alle aktuellen genehmigten
Ressourcen-, physikalischen, Quellen-, Coverage-, Zeit-/Freshness- und Candidate-
Metadaten exakt erhalten. Kanonisches JSON unterscheidet auch `false` und `0`.
Strikter JSON-Reader verwirft doppelte Schlüssel auf jeder Ebene in Runtime-
und Vertragsmap, statt eine Capability stillschweigend zu überschreiben.
OPERA bleibt ausschließlich nicht numerische Metadata Discovery ohne zusätzliche
Raster-, Messwert-, Coverage-, Zeit-/Freshness- oder wissenschaftliche Autorität.

22 additive Prüfmethoden erfassen insbesondere fehlende historische IDs,
unzulässige Ergänzungen, Austausch bei gleicher Zahl, doppelte JSON-/Mapping-
Identitäten, veränderte Ressourcentypen, physikalische Größen/Einheiten,
Coverage-/Zeit-/Freshnessautorität, Niederschlagsintentaufnahme, historische
Consumer-Zuordnungen und Inventar-/Delta-Manipulationen. Positive Prüfung führt
das vollständige Script bis zur tatsächlichen letzten Ausgabe
`WeatherRouter provider structure: OK` aus.

## Weitere erreichte historische Prüfungen – begrenzte Freigabe genutzt

Nach der 227/230-Schranke wurden zwei bereits fachlich gedeckte Altannahmen sichtbar:

1. Zweite explizite Map-Providerliste enthielt noch keine OPERA-ID. Die ursprüngliche
   Liste bleibt erhalten; genau `opera` additiv ergänzt. Vollständiger Mapping-
   Vergleich und R11-Providervergleich verhindern fehlende/zusätzliche/ausgetauschte
   Provider. Grundlage: abgenommene R1/R2-Delta-Bilanz.
2. Alter `opt_in_modules`-Block verlangte deaktivierte allgemeine Registrydefaults.
   Historische Modulgruppe erhalten, Prüfung auf den bereits abgenommenen R3-
   Verhaltenshelper umgestellt: tatsächlicher Providerdefault und Neuinstallations-
   Optionsmerge aktiviert, gespeicherte AUS-/Leerlisten-/Router-/Sidebarentscheidungen
   bleiben unverändert. Spezielle GBIF-Zustimmung bleibt unabhängig erhalten.
   Keine Runtime- oder Defaultänderung; negative Gegenprobe lehnt falschen
   Registrydefault ab. Wissenschaftliche/providerinterne Opt-ins nicht verändert.

Danach vollständige Strukturprüfung bis zum letzten Prüfpunkt bestanden. Keine
neue fachliche Abweichung und keine weitere Runtime-/Vertragsreparatur erforderlich.
AST-Rücknormalisierung erlaubt ausschließlich die R9-/R11-/R12-Deltas und verlangt
Identität aller übrigen ursprünglichen Struktur-, Architektur- und Vertragsprüfungen.

## Preservation und unveränderte Runtime

Alle **139 bisherigen Prüfidentitäten** erhalten; 22 neue Prüfmethoden erweitern
die ausführbare Matrix auf **161**. Keine Tests gelöscht, deaktiviert, übersprungen
oder pauschal abgeschwächt. Nur die genehmigte bestehende AST-Scopeprüfung kennt
zusätzlich die exakt benannten R12-Nodes und vergleicht weiterhin den kompletten
übrigen ursprünglichen Script-AST.

[R12-PRESERVATION.json](R12-PRESERVATION.json) dokumentiert zwei einzeln verankerte
Ausnahmen mit ursprünglichem, Übergabe- und Zielblob/SHA256: Strukturscript und
`tests/test_dwd_final_remainder.py`. Beide waren bereits früher individuell
freigegeben; kombinierte Zahl weiterhin 70, keine pauschale Dateifreigabe.
Neuer R12-Test exakt gehasht. Gatekontrollcode separat geprüft.

Zusätzlich zum historischen Gate erzwingt R12 die **exakten aktuellen 184 Runtime-
Komponentenblobs**, sämtliche aktuellen Vertragsdateien und historische DWD-
Nachweisdokumente. Selbst ein früher genehmigter älterer Runtimeblob ist jetzt
verboten. Arbeitsdateien UND Git-Index geprüft, einschließlich echter LFS-Inhalte
oder unveränderter Pointer. Keine Providerregistrierung, kein GBIF-/GVP-/Exportfix,
kein Default/Consumervertrag/Schema/Cache-/Routing-/Fallbackpfad geändert.

## Realabnahmeplan und Grenzen

[Eigenständig ausführbarer HA-DEV-Realabnahmeplan](R12-HA-DEV-REALABNAHMEPLAN.md)
mit Iststand-/Paket-/Konfigurationssicherung, tatsächlichem isoliertem Restore,
DRA V1/V2, nativer Integration, Neustarts, allen betroffenen Consumer-/Provider-
Familien, GBIF-Zustimmung/Persistenz/Widerruf, Export2Git, Mond, OPERA-Zeitgrenzen,
Fehlerisolation und kontrolliertem Paket-/Optionsrückfall.

**Plan nicht ausgeführt.** Keine HA-Installation, keine reale HA-/DRA-Abnahme,
keine VM kontaktiert, PROD VM101 unverändert. Physisch externe Sicherung weiterhin
nicht nachgewiesen; lokale Operatortransferpakete sind keine Off-Device-Kopie
und keine installierbaren Produktarchive. Auch eine grüne Quell-CI autorisiert
keinen Merge, Release oder DWD-Kern. Abschluss: verbindlicher STOPP zur gemeinsamen
Prüfung durch Christian, ChatGPT und Claude.

## Endgültige ausgeführte Abnahme zum exakten Codecommit

| Prüfung | Lokal / öffentliche Python 3.12 und 3.13 |
|---|---|
| Gesamte Pythonregression | **1237/1237**, null Fehler, Fehlschläge oder übersprungene Tests |
| Preservation und Gegenproben | **161/161**, sämtliche bisherigen 139 Identitäten erhalten |
| Historische Fehleridentitäten | 107/107 behoben, keine neue finale Pythonproblemidentität |
| Struktur komplett | **Bestanden bis zum letzten Prüfpunkt**, keine offenen Strukturblocker |
| Verträge | Vollständige Prüfungen bestanden, alle Vertragsdateien gegenüber ec72ceb unverändert |
| Aktuelle Runtime | **184/184 Komponentenblobs unverändert**, einschließlich GBIF/GVP/Export2Git |
| Mond / OPERA | Alle 18 Mondtests und sechs Default-/Freigabe-/Aktualitätsprüfungen bestanden |
| GBIF | Alle vorhandenen 24 Consent-/Abruf-/Admin-/Scopeprüfungen und Node-Admin-Gegenbeleg bestanden |
| Node / JS / Distribution | Originalexport/Datenschutz, sämtliche Frontend-Syntax und Verteilungsschutz bestanden |

[Preservation-CI 49166723994](https://github.com/TheDaimos/weather-router-dev-pub/actions/runs/49166723994)
und [public-ci 49166724081](https://github.com/TheDaimos/weather-router-dev-pub/actions/runs/49166724081)
sind **vollständig grün**, jeweils Python 3.12 und 3.13. Vier Artefaktarchive
heruntergeladen, SHA256 gegen GitHub-Artefaktdigests sowie tatsächliche Log-/JSON-
Inhalte geprüft. [CI-Jobs und Artefakte](R12-CI-RESULTS.json),
[lokale Gesamtregression](R12-REGRESSION.json), [alle 107 IDs / Restbefundvergleich](R12-FINDINGS.json),
[vollständiger Runtime-/Vertragsblobvergleich](R12-RUNTIME-IDENTITY.json).

Ausgeführte Befehle (aus dem Repo, lokales Python 3.12.10):

```powershell
python -B scripts/dwd_baseline/preservation.py --functional
python -B scripts/dwd_baseline/regression.py --output C:/Git/Work/WR-DWD-BASELINE-01/r12-regression-a93d1a8.json
python -B scripts/verify_m2_structure.py
python -B tests/wr_public_distribution_guard.py
node tests/test_git_export_frontend.cjs
node scripts/dwd_baseline/gbif_admin_probe.cjs
```

Zusätzlich alle Frontenddateien mit `node --check`; genaue öffentliche Befehle in
den unveränderten Workflows. Rohlogs dauerhaft unter
`C:/Git/Recovery/WR-DWD-BASELINE-01/R12-local-a93d1a8`.
[Geschützte Referenzen](R12-PROTECTED-REFS.json) erneut lesend geprüft, unverändert.
Der zusätzliche Lauf nach Codecommit bindet lokale Evidenz an denselben exakten
SHA wie CI; keine uncommitteten Quellen als abweichenden Stand ausgegeben.

## Geprüfte neue Codesicherung

Checkpoint `C:/Git/Recovery/WR-DWD-BASELINE-01/R12-code-a93d1a8` tatsächlich aus
Bundle, Quell-ZIP und LFS separat wiederhergestellt: **545 Quelldateien,
184 Runtimekomponenten, 38 echte LFS-Payloads**, Tree
`462c9c8e74bb2e32e5b60c9cf326dee4fd931d12`. Commit/Tree/alle Quellblobs,
SHA256 und Git-fsck bestanden. Alle vorherigen **160 Artefakthashes** erneut geprüft.
[Recovery-Artefakte/Prüfsummen](R12-RECOVERY.json). Keine reale HA-Wiederherstellung.

Abschluss-Remote-HEAD und finales Dokumentationsbundle werden nach Push in einem
separaten lokalen versionierten Übergabenachweis verifiziert. Der Abschlusscommit
ändert ausschließlich Dokumentation/Nachweise. **STOPP**, keine automatische
Installation, Übernahme, Veröffentlichung, kein Merge und kein DWD-Kern.

## Vollständiger übertragbarer Betreibertransfer

`C:/Git/Recovery/WR-DWD-BASELINE-01/external-transfer-R12-a93d1a8/WR-DWD-Recovery-Operator-R12-a93d1a8.zip`

SHA256 `f81d30682ac0dcdc333ae17da81061c0b5a4f0e3a4f4a2afc1a667ad58564e6e`, 782265538 Bytes.

Vorheriges vollständiges Paket unverändert eingebettet, neuer Codecheckpoint,
LFS, CI-Artefakte, Rohlogs, Quell-Recoverywerkzeug und Realabnahme-/Reviewunterlagen.
ZIP-CRC und sämtliche internen SHA256 tatsächlich gelesen und geprüft. Äußere
Prüfsumme neben dem Archiv. Reviewstand vor diesem äußeren Hashabschnitt eingefroren;
späteres Dokumentations-HEAD zusätzlich durch finales Bundle/Übergabeprotokoll.
**Nur lokal vorbereitet, nicht physisch extern kopiert. Kein Installations-ZIP.**
