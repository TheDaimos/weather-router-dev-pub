# WR-DWD-BASELINE-01 – R9, R8b und R10

**Christian Köhler – ursprünglicher Schöpfer, Projektgründer und Auftraggeber.**

Bestätigte Basis `ae18b4239c8957efa390a285e79b392bb2d34dde`, ausschließlich
`feature/dwd-baseline-repair` in `TheDaimos/weather-router-dev-pub`.
[Auftrag und Grenzen](FINAL-AUFTRAG.md). Code-/CI-/Abschlussnachweise werden nach
den tatsächlichen Commitprüfungen ergänzt.

## R9 – gezielte Struktur-Versionsmodernisierung

`scripts/verify_m2_structure.py` verwendet nun denselben manifestbasierten
Produktversionshelper wie die reparierten Versionsprüfungen. Manifest, tatsächlicher
manifestlesender Backend-Ausdruck, Integrationsalias, Lab und Loader müssen
konsistent sein. Loadergeneration bleibt unabhängig von der Produktpatchnummer;
Consumer-Vertragsname und -version werden unverändert separat geprüft. Keine
Runtimeversion geändert, keine Rückkehr zu 0.10.0 und keine neue Manifest-Pinnung.

Negative Gegenproben prüfen falsches Manifest, widersprüchliches Frontend/Loader,
falsche API-Version und doppelte Deklarationen. Ein weiterer Test normalisiert nur
die ausdrücklich ersetzten Versionsknoten/Imports zurück und verlangt AST-Gleichheit
mit dem per Original-SHA256 verankerten öffentlichen Skript. **Alle anderen
Struktur-, Architektur-, Vertrags- und Inventarprüfungen bleiben erhalten.**

**Neu erreichter Folgebefund:** `provider registry: expected 38 providers, got 39`.
Der bisher durch die Versionsschranke verdeckte feste historische Inventarsollwert
passt nicht zum bereits geschützten 39-Provider-Stand einschließlich OPERA.
Klassifikation: historische Inventarabweichung des Prüfscripts, kein neuer Provider
oder Runtimefehler dieser Iteration. Nicht unter R9 repariert. Nachfolgende
Strukturprüfungen sind wegen dieser Abbruchstelle noch nicht vollständig erreicht;
keine grüne vollständige Strukturprüfung behauptet.

## R8b – ausschließlich `_rdGitExport`

Die alte Nummer wird ausschließlich aus einer neuen Kopie der Testmetadaten
entfernt. Nur eine tatsächlich registrierte Katalogzeile mit gültiger historischer
dreistelliger Stringnummer erhält das optionale Nummernfeld erneut. `000`,
Platzhalter, fehlende/fehlerhafte Werte und als unregistriert markierte Einträge
erhalten keine Nummer. Bekannte Nummern werden aus dem bestehenden Katalog gelesen,
nicht neu berechnet oder als 001/206 ersetzt.

Rohtrace, Traceidentität und alle anderen Testmetadaten bleiben unverändert.
Manuelle Auswahl-/Trace-Prüfung, V1/V2-Verzweigungen, Header-/Statuslogik, Backend-
Exporter, bestehende Archive, Wetter-Consumer-Verträge und Schemas unverändert.
Ein Test rekonstruiert nur diese eine Funktion aus der geschützten öffentlichen
Vorversion und verlangt SHA256-Gleichheit für die komplette übrige Frontenddatei.

Die ursprünglichen acht Gegenproben bleiben erhalten. Hinzu kommen elf Fälle für
Discovery-Reihenfolge/leere Discovery, ungültige Nummern und Registrierung sowie
eine Drei-Trace-Sequenz und ein Tracewechsel während eines ausstehenden Exports.
Die Snapshotidentität bleibt dabei zur ersten Trace gebunden. Originaler Node-
Exporttest mit Archivziel-/Datenschutzassertions bleibt erhalten und besteht.
[FINAL-R8B-EVIDENCE.json](FINAL-R8B-EVIDENCE.json) enthält ausschließlich synthetische
Belege, keine tatsächlichen Exporte oder Archivänderungen.

**Begrenzte Wirkung:** Der Backend-Exporter besitzt zusätzliche Metadaten-Fallbacks
und kann weiterhin von fremden Aufrufern direkt verwendet werden. Dieser Fix
bereinigt nur den genehmigten Frontendpfad. Keine universelle Backendgarantie,
keine Schemanormalisierung fremder Aufrufer und keine Archivmigration behauptet.

## R10 – Fall B: keine GBIF-Test- oder Runtimekorrektur

Die Aktivierungsebenen wurden mit unveränderten echten Merge-, Zustands-, Routing-,
Profil-, Resolver- und GBIF-Adapterfunktionen getrennt ausgeführt. Nur HA-Objekte,
Metadatentypen und HTTP-Transport sind synthetisch. Die tatsächlichen V1-Eligibility-
Comprehensions werden ausgeführt; keine vollständige HA-WebSocket-/Authentifizierungs-
Realabnahme behauptet.

Die frisch gemergten Defaults ohne gespeicherte ausdrückliche Aktivierung lassen
GBIF bis zum simulierten HTTP-Taxon-Match und zur Descriptorproduktion gelangen.
Explizites Provider-/Domain-/Router-AUS, leere Listen und restriktive Profile
blockieren weiterhin. Profile können eine global deaktivierte Domäne nicht
aktivieren. Keine Kachelpixel heruntergeladen und keine Live-GBIF-Anfrage gesendet.

Damit fehlt die vollständige spezielle positive GBIF-Domain-Opt-in-Schutzfunktion
für Neuinstallationsdefaults. **Fall B / STOPP für diesen Einzelfall.** Die drei
historischen GBIF-Prüfmethoden bleiben unverändert rot; sie werden nicht auf die
heutigen Defaults umgedeutet. Kein GBIF-, Registry-, Options-, Routing-, Profil-
oder anderer Providercode geändert.

[FINAL-R10-EVIDENCE.json](FINAL-R10-EVIDENCE.json) enthält zehn ausführbare Fälle.
[FINAL-R10-FALL-B.md](FINAL-R10-FALL-B.md) dokumentiert ursprüngliche Semantik,
aktuellen Verlust, gezielten Vorschlag, betroffene Dateien, Folgen für Bestands-
und Neuinstallationen, gespeicherte Entscheidungen, andere Provider/Consumer und
Rückfall. Eine tatsächliche GBIF-Reparatur benötigt weiterhin Einzelfreigabe.

## Preservation und einzelne Ausnahmen

Alle **105** bisherigen Prüfidentitäten bleiben erhalten; zehn neue negative,
Funktions-, Scope- und GBIF-Gegenproben erweitern die Matrix auf **115**.
Keine Tests gelöscht, deaktiviert oder übersprungen. Nur durch R8b genehmigte
Verhaltenserwartungen werden in bestehenden Gegenproben aktualisiert; historische
Fällenamen und alle anderen semantischen Assertions bleiben erhalten.

Die alten 451 Dateien bleiben gegen Originalblobs/SHA256 geschützt. Die bisherigen
neun zusätzlich eingefrorenen Gate-/Test-/Werkzeugdateien sind gegen ihre
bestätigten Übergabestände verankert. Vorige 21- und 40-Dateien-Ausnahmelisten
bleiben unverändert gehasht. [FINAL-EXCEPTIONS.json](FINAL-EXCEPTIONS.json) ergänzt
**sechs einzeln benannte** neue Zielstände: Strukturprüfscript, Frontenddatei,
R8b-Gegenprobenscript und drei bestehende Testdateien. Zusammen 62 aktuell
genehmigte Dateiausnahmen gegenüber den kombinierten Schutzinventaren; kein
pauschaler Test-/Runtimepfad freigegeben. Gatekontrollcode bleibt als eigener
Quell-Diff geprüft, nicht durch einen zirkulären Selbsthash signiert.

**181/183 Runtimeblobs unverändert gegenüber der geschützten 1.0.3-Basis**:
bereits genehmigte GVP-Header-URL unverändert erhalten, jetzt ausschließlich eine
weitere genehmigte Funktion im Diagnosefrontend. DWD, OPERA, NASA, Mond,
Extensions, Backendexport, öffentliche Consumer-Verträge, Schemas, Manifest,
Loader, ursprünglicher public-ci und branchgebundener Prüfworkflow unverändert.

## Lokale Endprüfung vor öffentlichem Commitnachweis

| Prüfung | Ergebnis |
|---|---|
| Preservation | 115/115 einschließlich aller bisherigen 105 Identitäten |
| Volle Pythonregression | 1.191 durchgeführt, 1.188 bestanden, drei Fehlschläge, null Fehler, null übersprungen |
| Restidentitäten | Ausschließlich dieselben drei GBIF-Tests; keine zusätzliche finale Pythonproblemidentität |
| R9-Versionen | Konsistenz und negative Gegenproben bestanden |
| Struktur gesamt | Weiter rot wegen neu erreichter historischer 38/39-Inventarschranke |
| Node-Export | Bestanden, einschließlich bestehender Archivziel-/Datenschutzprüfungen |
| Mond / OPERA | Vorige 18 Mondtests und sechs OPERA-Default-/Freigabe-/Aktualitätsprüfungen Bestandteil der erhaltenen Matrix |
| R10 | Zehn Fälle mit echten unveränderten Funktionen; Fall B belegt, kein Runtimeeingriff |

Die öffentliche CI muss den exakten Codecommit unter Python 3.12 und 3.13 prüfen.
Gesamtregression und Struktur behalten ihre Fehlerexits; keine grüne Gesamt-CI
behaupten. Nach dem tatsächlichen Lauf folgen exakte Job-/Artefakt-/SHA256-Belege.

## Recovery und STOPP

Vor Änderungen neuen Checkpoint erzeugt und tatsächlich aus Bundle, Quell-ZIP
und LFS wiederhergestellt:
`C:/Git/Recovery/WR-DWD-BASELINE-01/R9-R8b-R10-prechange-ae18b42`.
507 Quelldateien, 183 Runtimekomponenten und 38 LFS-Payloads gegen Commit/Tree/
Blob-/SHA256-Identitäten geprüft. Alle alten Sicherungen erhalten. Für den geprüften
neuen Code folgt ein zusätzlicher eigener Checkpoint.

Keine physisch externe Kopie und keine reale HA-/DRA-Wiederherstellung behauptet,
keine VM kontaktiert. Nach finaler Regression, öffentlicher CI, Dokumentation,
Commit und tatsächlicher Remote-HEAD-Verifizierung verbindlicher **STOPP zur
gemeinsamen Prüfung**. Keine automatische Übernahme, kein Merge/PR/Release/Tag,
keine DWD-Kernfreigabe und keine private Action. Geschützte Branches und PROD
VM101 bleiben unangetastet.
