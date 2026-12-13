# WR-DWD-BASELINE-01 – S2-01/S2-02 und Untersuchung 2B

**Christian Köhler – ursprünglicher Schöpfer, Projektgründer und Auftraggeber.**

Stand: 13.12.2026, ausgehend von bestätigtem `e06cac62400f097ff6a85da6291f826aedcdfb96`.
Freigabe und Grenzen: [AUFTRAG-STUFE2A.md](AUFTRAG-STUFE2A.md).
**S2-01/S2-02 und fachliche Untersuchung abgeschlossen – STOPP zur Einzelfreigabe.**
Geprüfter Code-/Workflowcommit: `f7ed43eeed7c6e1875bae4b371bce75644b90406`.
Abschließende Dokumentation folgt separat; seit diesem geprüften Commit keine Codeänderung.

## Änderung und Umfang

Die 33 veralteten Versionsprüfungen prüfen jetzt die tatsächliche Manifestversion,
den unveränderten manifestlesenden Backend-Ausdruck, die Integrationsaliasversion,
Lab und Frontendloader. Loaderlinie und Generation werden getrennt von der
Produktpatchnummer geprüft. V1-Vertragsnamen/-version bleiben unabhängig von der
Produktversion geschützt. Historische Mindeststände bleiben vollständige
Versionstupel; keine Rückkehr zu alten 0.10-Produktliteralen.

Geändert: genau **21 vorhandene Testdateien** (Helper und 20 Versionsmethoden).
13 weitere bestehende Versionsmethoden nutzen bereits den Helper und bleiben
dateiseitig unverändert. Alle ursprünglichen Testidentitäten bleiben erhalten.
Andere Testmethoden, Setup und Modulkonstanten der geänderten Dateien sind per
AST-Fingerabdruck geschützt. Jede Ausnahme ist separat begründet, mit Ausgangs-
und Zielblob sowie SHA256: [PRESERVATION-AUSNAHMEN-STUFE2A.md](PRESERVATION-AUSNAHMEN-STUFE2A.md)
und [STAGE2A-EXCEPTIONS.json](STAGE2A-EXCEPTIONS.json).

Zusätzlich: 11 Versions-/Ausnahmeprüfungen, 10 fachliche Gegenproben, gezielte
Erweiterung des neuen Gates und seines branchgebundenen öffentlichen Workflows.
**Keine Runtime-, Provider-, Vertrags-, Manifest-/Versions- oder Releaseänderung;
der ursprüngliche `public-ci` bleibt unverändert.** 430 der 451 alten Dateien bleiben unverändert; die 21
Ausnahmen betreffen ausschließlich Tests. Alle **183 Runtimeblobs identisch**.
Keine Tests gelöscht, deaktiviert, übersprungen oder pauschal abgeschwächt.

## Prüfungen und tatsächlicher Status

| Prüfung | Abschlussergebnis |
|---|---|
| Eingangssicherung `e06cac6` | Zusätzliches vollständiges Bundle, Quell-ZIP, LFS-ZIP, SHA256; beide Quellen tatsächlich separat wiederhergestellt |
| Wiederhergestellte Quelle | 472 Dateien, 183 Runtimekomponenten, 38 LFS-Payloads; Commit/Tree/Blob/SHA256 identisch |
| 30 bisherige Sicherungsartefakte | Alle SHA256 erneut geprüft, nichts überschrieben |
| Bisheriges Preservation-Gate | 74/74 erneut bestanden |
| Neues Versions-/Ausnahmegate | 11/11 bestanden, einschließlich negativer Inhalts- und Indexgegenproben |
| Fachliche Gegenproben | 10/10 bestanden; echte unveränderte Funktionen mit synthetischem HTTP/HA-/DOM-Kontext; kein reales HA-/Consumerergebnis |
| Vollständige Gesamtregression | Lokal und CI 3.12/3.13 jeweils **1.171 durchgeführt, 1.097 bestanden, 73 Fehlschläge, ein Fehler, keine übersprungenen Tests** |
| Versionsproblemidentitäten | 33/33 behoben; kein neuer Pythonfehler im finalen lokalen Lauf und in beiden CI-Versionen |
| Offene historische Identitäten | Exakt dieselben übrigen 74: 73 Fehlschläge und ein Fehler; keine davon repariert |
| Verteilungsschutz / JS-Syntax | Bestanden |
| Originale Strukturprüfung | Weiterhin rot: Runtime-Map gegenüber Vertragsentwurf |
| Originaler Node-Exporttest | Weiterhin rot: 206 != 001; unverändert ausgeführt |
| Reale HA-/DRA-Wiederherstellung | **Nicht geprüft**, keine VM kontaktiert |
| Physisch externe Sicherung | **Nicht durchgeführt**, geprüftes Betreiberpaket lokal vorbereitet |

Die öffentliche CI lief ausschließlich in `weather-router-dev-pub` auf dem
Reparaturbranch, Python 3.12 und 3.13. Die Gesamtregression wird nicht unterdrückt;
historische Fehler lassen die Workflows weiterhin scheitern. Ein grünes
Preservation-Teilgate ist keine grüne Gesamt-CI.

## Zwischenrunde: neue AST-Prüfung unter Python 3.13

Erster Implementierungscommit `20f8163d92502e22b03a99df8c3f2856e13757e3`:
[Preservation-CI 49107656148](https://github.com/TheDaimos/weather-router-dev-pub/actions/runs/49107656148),
[public-ci 49107656133](https://github.com/TheDaimos/weather-router-dev-pub/actions/runs/49107656133).
Python 3.12 bestand alle 95 gezielten Prüfungen. Python 3.13 meldete zusätzlich
eine neue AST-Fingerabdruckprüfung rot. Die alten Versionsidentitäten waren
bereits in beiden Versionen behoben; eingefrorener Datei-/Indexschutz war grün.

Ursache isoliert: `ast.dump` lässt seit Python 3.13 standardmäßig optionale
leere Listen in seiner **Darstellung** weg. Der neue Test hatte diese Darstellung
versionsübergreifend gehasht, obwohl die Quellblobs identisch waren.
Beleg: [Python-3.13-Dokumentation](https://docs.python.org/3.13/library/ast.html#ast.dump).
Der Zwischenstand wurde zusätzlich vollständig gesichert und aus Bundle/ZIP
wiederhergestellt. Keine Arbeit an fachlichen Reparaturen auf diesem Stand.

Gezielte Korrektur nur im neuen Prüfcode: deterministische rekursive AST-
Feldserialisierung einschließlich leerer Listen/None statt Darstellungsstring.
Die 20 Metadatenfingerabdrücke wurden erneut aus **unveränderten Originalblobs
4cd553e** berechnet. Genehmigte Dateipfade, Ausgangs-/Zielblobs und SHA256 der
21 Ausnahmen bleiben identisch; nur AST-Metadaten und ihr Listenanker ändern sich.
Gegenproben unterscheiden leere Liste/None und geänderte Assertion-Werte.
Keine Altassertion oder Runtime wird zur Behebung dieses Prüfcodefehlers geändert.
Abschließende erneute CI für beide Pythonversionen ist Pflicht.

Zweiter isolierter Workflowbefund: Der neue Gegenproben-Schritt schrieb sein
JSON vor der Gesamtregression in den Checkout. Der unverändert strenge
Bestandsschutz verweigerte diese unversionierte Ergebnisdatei korrekt als
`unapproved_addition:stage1-results/semantic-counterprobes.json`. Dadurch gab es
im eigenen Workflow eine weitere neue Testidentität, auch unter Python 3.12.
Sie betrifft kein Modul/keinen Vertrag. Der originale `public-ci` erzeugt diese
Datei nicht. Korrektur ausschließlich im neuen Workflow: Gegenprobenergebnis
**nach** der Gesamtregression erzeugen. Kein zusätzliches Dateipräfix freigegeben,
keine alte `.gitignore` geändert, keine Assertion abgeschwächt. Die Zwischenläufe
werden einschließlich ihrer tatsächlich zusätzlichen Identitäten dokumentiert.

## Fachliche Untersuchung

[STAGE2B-FINDINGS.json](STAGE2B-FINDINGS.json) erfasst jede der 107 historischen
Identitäten: 33 repariert, 74 mit Quellstellen und unveränderten Assertions offen.
[REPARATURVORSCHLAEGE-STUFE2B.md](REPARATURVORSCHLAEGE-STUFE2B.md) enthält R1..R8
mit konkretem Umfang, Belegen, Gegenproben und erforderlicher Einzelfreigabe.

Die 47 zuvor ungeklärten Fälle verteilen sich präziser auf 27 Mapprüfungen,
14 Defaultprüfungen, zwei User-Agent-URL-Prüfungen, zwei Aurora-Zeitprüfungen,
eine physikalische Pilotannahme und einen Diagnosebuttontext. Die zwei GVP-Fälle
waren in Stufe 1 zu grob als Default/Rolle eingeordnet. Keine technisch belegte
Abweichung wird deshalb automatisch als fachlich unbedenklich bezeichnet.

Die öffentliche Historie erklärt die drei OPERA-Metadaten-IDs und alle 14
Mapabweichungen, beweist jedoch nicht allein die ursprüngliche Betreiberfreigabe
aller öffentlichen Felder. Defaults und gespeicherte Entscheidungen sind getrennt
untersucht. Die zusätzliche unbekannte Discovery-ID zeigt einen `NEU`-Export;
die unveränderte Original-Unknown-Fixture ohne Discovery-ID erhält korrekt kein
Nummernfeld. Keine zweite Original-Node-Fehlbehauptung und kein neuer Pythonfehler.
Nach Reparatur der 33 Versionsmethoden sind keine zusätzlichen fachlichen Python-
Assertions fehlgeschlagen. Die neue Unknown-Discovery-Konstellation ist separat
dokumentiert. Die beiden zwischenzeitlichen Fehler des neuen Prüfablaufs sind
mit ihren tatsächlichen Identitäten unten und in den CI-Nachweisen ausgewiesen.

## Sicherungen und Übernahmefähigkeit

[STAGE2A-RECOVERY.json](STAGE2A-RECOVERY.json) enthält zusätzliche Artefakte,
exakte Hashes und geprüften Status. Neues PRE-CHANGE-Verzeichnis:
`C:/Git/Recovery/WR-DWD-BASELINE-01/stage2A-prechange-e06cac6`.
Externes Übertragungspaket:
`C:/Git/Recovery/WR-DWD-BASELINE-01/external-transfer-e06cac6/WR-DWD-Recovery-Operator-e06cac6.zip`
mit SHA256 **af8782f9c389bede0517164b3756812b980ae572b13199bd19febc0c14e85364**.
36 enthaltene Artefakte einschließlich altem vollständigem Übergabenachweis
und neuem bestätigtem Übergabestand sind im Archiv anhand des Transfermanifests
geprüft. Enthaltene Offline-Wheels gelten für Windows/Python 3.12.

Für die externe Sicherung: ZIP und `SHA256SUMS.txt` auf ein physisch anderes
Medium kopieren, dort SHA256 erneut prüfen, in ein neues Verzeichnis entpacken
und alle Einträge gegen `TRANSFER-MANIFEST.json` prüfen. Der existierende
[Recovery-Leitfaden](RECOVERY-LEITFADEN.md) gilt weiter. Lokaler separater Pfad ist
kein externes Medium. Keine HA-/DRA-Wiederherstellung daraus behauptet.
Zusätzliche Codecheckpoints `20f8163`, `3c25a56` und der endgültig geprüfte
`f7ed43e` sind jeweils aus Bundle und ZIP tatsächlich wiederhergestellt;
das originale 1.0.3-Installationspaket bleibt die unveränderte Runtime-Referenz.

## Freigabegrenze

Finale Regression und öffentliche CI sind geprüft. Nach abschließendem
Dokumentationspush und erneutem Remote-HEAD-Abgleich gilt verbindlicher **STOPP**. Weitergehende fachliche Runtime-/Vertrags-/Testreparaturen aus S2-03..06
benötigen gesonderte Freigaben. Keine Übernahme nach `feature/dwd-core`, kein main,
keine Tags/Releases oder privaten Actions, keine VM-/Produktivänderung.
**DWD 2a.2 bleibt zurückgestellt.**


## Endgültiger öffentlicher Commitnachweis

- Code-/Workflowcommit: `f7ed43eeed7c6e1875bae4b371bce75644b90406`.
- [Preservation/Untersuchung – Run 49108186389](https://github.com/TheDaimos/weather-router-dev-pub/actions/runs/49108186389):
  **95/95 gezielte Prüfungen je Python 3.12.16/3.13.18 bestanden**; auch der
  separate Gegenprobenschritt erfolgreich. Gesamtregression bewusst nicht
  unterdrückt und rot mit exakt den bekannten 74 Restidentitäten.
- [Originaler public-ci – Run 49108186360](https://github.com/TheDaimos/weather-router-dev-pub/actions/runs/49108186360):
  beide Pythonmatrizen dieselben 1.171/1.097/73/1/0. Alle 18 Mondtests,
  Verteilungsschutz und JS-Syntax erfolgreich; Strukturprüfung und originaler
  Node-Exporttest weiterhin rot. Keine neue Gesamt-CI-Freigabe.
- Alle vier endgültigen Artefakt-ZIPs tatsächlich heruntergeladen, ihre SHA256
  mit GitHub-Metadaten verglichen und Inhalte/Fehleridentitäten geprüft.
  [STAGE2A-CI-RESULTS.json](STAGE2A-CI-RESULTS.json) enthält Jobs/Schritte,
  Artefakt-IDs/Digests, alle Zwischenläufe und Mengenabgleiche.
- [STAGE2A-REGRESSION.json](STAGE2A-REGRESSION.json) ist die lokale volle
  Regression zum exakten Commit. [STAGE2A-PROTECTED-REFS.json](STAGE2A-PROTECTED-REFS.json)
  belegt erneut die unveränderten geschützten Branches und FINAL-Tags.
- Codecommit `20f8163` hatte im eigenen Workflow unter 3.12 eine zusätzliche
  Gateidentität, unter 3.13 zwei (AST und Ergebnisdatei). `3c25a56` behob AST;
  der eigene Workflow hatte noch die Ergebnisdatei-Identität, während originaler
  public-ci bereits exakt die 74 Restfehler zeigte. `f7ed43e` behebt den Ablauf.
  Keine dieser zusätzlichen Prüfidentitäten besteht im endgültigen Stand fort.

## Ausgeführte lokale Befehle

Aus Repositorywurzel mit der wiederhergestellten Python-3.12-Umgebung:

```powershell
python -B scripts/dwd_baseline/preservation.py --functional
python -B scripts/dwd_baseline/regression.py --output <Prüfverzeichnis-außerhalb-des-Checkouts>/full-regression.json
python -B scripts/dwd_baseline/investigate.py --output <Prüfverzeichnis-außerhalb-des-Checkouts>/semantic-counterprobes.json
python -B tests/wr_public_distribution_guard.py
python -B scripts/verify_m2_structure.py
node tests/test_git_export_frontend.cjs
Get-ChildItem custom_components/weather_router/frontend -Filter *.js | ForEach-Object { node --check $_.FullName }
```

Gesamtregression, Struktur und originaler Node-Test behalten ihren Fehlerexit.
Keine echte Provider-Netzabfrage, kein Git-Export an Dritte und keine reale
HA-/DRA-Abnahme durch die synthetischen Gegenproben behauptet.


## Zusätzliches finales Betreiberpaket

`C:/Git/Recovery/WR-DWD-BASELINE-01/external-transfer-stage2a-f7ed43e/WR-DWD-Recovery-Operator-stage2A-f7ed43e.zip`

SHA256: **a28441ec505f79f4580c5828a890eb619acea2d549cb2b417430219a72889b7e**.
386.522.749 Bytes; 21 enthaltene Artefakte einzeln gegen das Transfermanifest
geprüft, ZIP-CRC geprüft. Enthält das erste vollständige Betreiberpaket,
zusätzlich den tatsächlich wiederhergestellten endgültigen Code-/Workflowstand
f7ed43e (Bundle/Quell-ZIP/LFS), die vier endgültigen CI-Artefakte und ergänzende
Abschlussbefunde. Beide Pakete liegen weiterhin nur lokal; externe physische
Kopie nicht behauptet. `SHA256SUMS.txt` und `TRANSFER-MANIFEST.json` liegen daneben.
Ein zusätzlicher Bundle des finalen Dokumentations-HEAD einschließlich geschützter
öffentlicher Referenzen wird nach dem finalen Commit außerhalb des Arbeitsbaums
mit Hash und erneut gelesenem Remote-HEAD im Übergabenachweis erfasst.
