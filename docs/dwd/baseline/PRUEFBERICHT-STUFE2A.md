# WR-DWD-BASELINE-01 – S2-01/S2-02 und Untersuchung 2B

**Christian Köhler – ursprünglicher Schöpfer, Projektgründer und Auftraggeber.**

Stand: 13.12.2026, ausgehend von bestätigtem `e06cac62400f097ff6a85da6291f826aedcdfb96`.
Freigabe und Grenzen: [AUFTRAG-STUFE2A.md](AUFTRAG-STUFE2A.md).
Dieser Bericht wird nach öffentlicher CI um exakte Commit-/Runnachweise ergänzt.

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
**Keine Runtime-, Provider-, Vertrags-, Manifest-/Versions-, bestehende Workflow-
oder Releaseänderung.** 430 der 451 alten Dateien bleiben unverändert; die 21
Ausnahmen betreffen ausschließlich Tests. Alle **183 Runtimeblobs identisch**.
Keine Tests gelöscht, deaktiviert, übersprungen oder pauschal abgeschwächt.

## Prüfungen und tatsächlicher Status

| Prüfung | Ergebnis vor öffentlicher CI |
|---|---|
| Eingangssicherung `e06cac6` | Zusätzliches vollständiges Bundle, Quell-ZIP, LFS-ZIP, SHA256; beide Quellen tatsächlich separat wiederhergestellt |
| Wiederhergestellte Quelle | 472 Dateien, 183 Runtimekomponenten, 38 LFS-Payloads; Commit/Tree/Blob/SHA256 identisch |
| 30 bisherige Sicherungsartefakte | Alle SHA256 erneut geprüft, nichts überschrieben |
| Bisheriges Preservation-Gate | 74/74 erneut bestanden |
| Neues Versions-/Ausnahmegate | 11 Prüfungen, einschließlich negativer Inhalts- und Indexgegenproben |
| Fachliche Gegenproben | 10 Prüfungen; echte unveränderte Funktionen mit synthetischem HTTP/HA-/DOM-Kontext; kein reales HA-/Consumerergebnis |
| Erwartete vollständige Testmenge | 1.171 = 1.126 Originaltests + 24 Stufe-1-Tests + 21 neue Prüfungen |
| Versionsproblemidentitäten | Erste Gesamtprüfung: 33/33 verschwunden, keine neue Identität; endgültiger Commitnachweis folgt |
| Offene historische Identitäten | 74: 73 Fehlschläge und ein Fehler; keine davon repariert |
| Verteilungsschutz / JS-Syntax | Bestanden |
| Originale Strukturprüfung | Weiterhin rot: Runtime-Map gegenüber Vertragsentwurf |
| Originaler Node-Exporttest | Weiterhin rot: 206 != 001; unverändert ausgeführt |
| Reale HA-/DRA-Wiederherstellung | **Nicht geprüft**, keine VM kontaktiert |
| Physisch externe Sicherung | **Nicht durchgeführt**, geprüftes Betreiberpaket lokal vorbereitet |

Die öffentliche CI läuft ausschließlich in `weather-router-dev-pub` auf dem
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
Nach der Versionsreparatur neu sichtbar werdende Assertions werden beim finalen
Abgleich separat erfasst; keine fachliche Folgereparatur erfolgt in diesem Auftrag.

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
Für den reparierten Prüfcode folgt ein neuer zusätzlicher Commit-/Quellcheckpoint;
das originale 1.0.3-Installationspaket bleibt die unveränderte Runtime-Referenz.

## Freigabegrenze

Nach finaler Regression, öffentlicher CI und Synchronisationsnachweis verbindlicher
**STOPP**. Weitergehende fachliche Runtime-/Vertrags-/Testreparaturen aus S2-03..06
benötigen gesonderte Freigaben. Keine Übernahme nach `feature/dwd-core`, kein main,
keine Tags/Releases oder privaten Actions, keine VM-/Produktivänderung.
**DWD 2a.2 bleibt zurückgestellt.**
