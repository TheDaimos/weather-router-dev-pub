# WR-DWD-BASELINE-01 – Stufe-1-Änderungsnachweis

**Christian Köhler – ursprünglicher Schöpfer und Projektgründer.**

13.12.2026, ausgehend von `4cd553e0140fe61e32a18b1802db6d46ce06f2ce`:

- `36bac74bba43681df325a3eada1db6e58d4b5453`: ausschließlich neue
  Preservation-/Regression-/Recoverywerkzeuge, additive Tests, eigener öffentlicher
  Stufe-1-Workflow, vollständige Klassifikation, Sicherungs-/Restorebelege und Plan.
- `4aa0c68d0f3d0501f7822dbbc3261cc5fd77b707`: plattformneutraler LF-Anker des
  neuen Inventars mit negativer Inhaltsgegenprobe; erste CRLF/LF-CI-Abweichung
  offengelegt, zusätzlicher Wiederherstellungspunkt gesichert.
- Abschlussdokumentation: tatsächliche CI- und Artefaktprüfungen, Status/STOPP,
  gesicherte unabhängige öffentliche Referenzen. Keine weitere Codeänderung.

451 vorhandene Dateien einschließlich sämtlicher Runtime-Komponenten,
bestehender Tests/Verträge/Workflows unverändert. Keine Produktversionsänderung,
Migration, Installation, Änderung von main/Tags/Releases oder privater Quellimport.
Stufe 2 und DWD 2a.2 bleiben gesperrt/zurückgestellt.

## 13.12.2026 – kontrollierte Stufe 2A und Untersuchung 2B

- Bestätigten Übergabestand e06cac6 zusätzlich gesichert und aus Bundle/ZIP/LFS wiederhergestellt; überprüftes externes Betreiberpaket vorbereitet, physische Kopie offen.
- 33 Versionsidentitäten über Manifest-/Backend-/Lab-/Loaderkonsistenz repariert, 21 einzelne eingefrorene Testdateiausnahmen; Runtime und Verträge unverändert.
- 11 negative Versions-/Ausnahmeprüfungen und 10 fachliche Gegenproben ergänzt.
- Sämtliche 74 offenen Identitäten und 14 Map-Pfade untersucht; R1..R8 zur gesonderten Freigabe vorgelegt. Öffentliche CI für f7ed43e: 95/95 gezielte Prüfungen je Python 3.12/3.13; Gesamtregression 1171/1097/73/1/0 weiterhin rot. Keine neue finale Problemidentität. Zwischenrunden mit AST-/Ergebnisdatei-Prüffehlern und deren gezielten Korrekturen vollständig dokumentiert.
- Endgültigen Code aus Bundle/ZIP/LFS wiederhergestellt, finales externes Betreiberpaket separat erzeugt und intern gehasht; physische externe Kopie und reale HA-/DRA-Abnahme bleiben offen.
- STOPP zur Betreiberentscheidung; nur Dokumentation seit geprüftem Commit.


## 13.12.2026 – kontrollierte Einzelfreigaben R1–R8

- Historische OPERA-Metadatensemantik und allgemeine FINAL-Neuinstallationspolicy anhand geschützter Dokumentanker verifiziert, ohne private Text-/Quellkopien.
- R1 exakt 14 fehlende Metadaten-Vertragspfade; R2 datierte Inventare erhalten, explizite Delta-Bilanzen und aktuelle P6-Ansichten; R6 nicht numerische OPERA-Metadaten streng geprüft.
- R3 elf Default-Testidentitäten korrigiert, drei GBIF-Opt-in-Identitäten ausdrücklich unverändert zurückgestellt. Keine Registry-/Defaultänderung.
- R4 ausschließlich GVP-HTTP-Identifikationslink auf offizielles öffentliches Projekt; die weiteren 182 Runtimeblobs unverändert. Kein Manifest-/Loader-/Revisionswechsel.
- R5/R7/R8a freigegebene Verhaltens-/Text-/Katalog-Assertions korrigiert; R8b acht reale Funktionsgegenproben mit synthetischen Kontrollen und separater Änderungsvorschlag, keine Runtime-/Formatreparatur.
- Code 707f052: 105/105 Preservation/Gegenproben lokal und je CI 3.12/3.13; volle Regression 1181/1178/3/0/0. Node/JS/Distribution/Mond bestanden. Struktur erreicht nun alte 0.10.0-Schranke; Gesamt-CI bleibt rot.
- Ausgangsstand und Code aus neuen Bundle-/ZIP-/LFS-Checkpoints tatsächlich wiederhergestellt, alte 74 Artefakthashes bestätigt, aktualisiertes Betreiberpaket gehasht. Externe physische Kopie und reale HA-/DRA-Abnahme offen.
- Abschlussdokumentation folgt separat ohne Codeänderung; verbindlicher STOPP. Keine Übernahme, kein Release, kein DWD-Kern.

## 13.12.2026 – abschließende Restfehlerbearbeitung R9 / R8b / R10

- Bestätigten ae18b42-Ausgangsstand erneut gesichert und tatsächlich aus Bundle/ZIP/LFS wiederhergestellt; vorherige 99 Artefakthashes bestätigt.
- R9 nur Produktversionsprüfungen modernisiert; alle übrigen Strukturprüfungen durch AST-Gegenprobe erhalten. Jetzt erreichter historischer 38/39-Inventarbefund dokumentiert, nicht repariert.
- R8b nur `_rdGitExport` geändert: Testmetadaten kopieren, alte Nummer aus Kopie entfernen, ausschließlich registrierte gültige historische Nummer erneut setzen. Backend/Schemas/Archive unverändert; begrenzte Frontendwirkung dokumentiert.
- R10 mit zehn synthetischen HTTP-/HA-Fällen und echten unveränderten Funktionen untersucht: Fall B bestätigt. Drei historische GBIF-Testidentitäten unverändert rot; minimalen Vorschlag ohne Runtimeänderung vorgelegt.
- Codecommit 378aadcad63da15a25cd271ea0606adf597df1a1: 115/115 Preservation; volle Regression 1191/1188/3/0/0 lokal und öffentlich Python 3.12/3.13. Node/JS/Verteilungsschutz/18 Mondtests bestanden; Gesamt-CI bleibt rot.
- Neuen Code aus Bundle/ZIP/LFS tatsächlich wiederhergestellt: 519 Quelldateien, 183 Runtimekomponenten, 38 LFS-Payloads. 181/183 Originalruntimeblobs identisch; genehmigte GVP-URL unverändert, nur neue Frontendfunktion zusätzlich.
- Finale CI-/Recovery-/Integritätsnachweise dauerhaft dokumentiert; Betreibertransfer lokal vorbereitet. Physisch externe Kopie und reale HA-/DRA-Wiederherstellung offen. Verbindlicher STOPP.

## 13.12.2026 – R10-Fall-B-Schutzreparatur und R11-Providerinventar

- Ausgangsstand 37ef07a aus Bundle/ZIP/LFS tatsächlich wiederhergestellt; alle vorherigen 128 Artefakthashes bestätigt.
- GBIF-spezifische additive ausdrückliche Domainzustimmung, Default false, atomare administrative Persistenz/Widerruf. Keine allgemeinen Default-/Listen-/Entitäts-/Consumervertragsänderungen. Zentrale GBIF-Abrufgrenze schützt direkte Originalprovideraufrufe, Adminsuche und Diagnostik.
- Drei historische GBIF-Tests trennen allgemeine Registryaktivierung von echter Abrufberechtigung und verlangen funktionalen Consent-/Profilnachweis.
- R11 erhält historische 38 vollständige Modul-/Klassenidentitäten und ergänzt genau OPERA mit striktem Mengen-/Duplikatvergleich; Negativfälle bestanden. Weiterer historischer 227/230-Strukturblocker dokumentiert, nicht repariert.
- Code 0bf5d519fd2f87e271dfb5a1bdd77131728ed9b3: 1215/1215 Python, 139/139 Preservation einschließlich alter 115 lokal und je öffentlicher Pythonversion 3.12/3.13; Mond18, OPERA6, Node/JS/Verteilungsschutz bestanden. Preservation-CI grün; public-ci ausschließlich Struktur rot.
- Neuer Code aus Bundle/ZIP/LFS tatsächlich wiederhergestellt: 535 Quelldateien, 184 Runtimekomponenten, 38 LFS-Payloads. 175/183 Originalruntimeblobs identisch; voriger GVP-/Exportfix unverändert. Neue sechs vorhandene Dateien und ein neues GBIF-Schutzmodul isoliert genehmigt.
- Recovery-/Optionsrückfallleitfaden, neue einzelne Hash-/Blobausnahmen, CI-/Regressionsbelege und lokaler Betreibertransfer dokumentiert. Reale HA-/DRA-Abnahme und physisch externe Kopie offen. Verbindlicher STOPP.

## R12 – vollständiger Strukturabschluss und Gesamtregression

- Ausgangsstand ec72ceb tatsächlich aus Bundle/ZIP/LFS wiederhergestellt; Unterbrechungsstand ohne unvollständige Dateien/Testläufe rekonstruiert und erhalten.
- Exakte historische 38/280/227-Identitäten plus ausschließlich genehmigte OPERA-Metadaten; vollständige Semantik/Consumer-Zuordnungen und strikter Duplikatschutz. Zwei weitere alte Providerprüfannahmen innerhalb R1/R2/R3 modernisiert, sonstige Strukturprüfungen per AST erhalten.
- 22 additive Negativ-/Scope-/Runtimegegenproben, alle bisherigen 139 Identitäten erhalten: 161/161 Preservation. 184/184 aktuelle Runtimeblobs und alle Verträge unverändert, auch gegenüber früher zulässigen älteren Blobs strikt geschützt.
- Code a93d1a821b1de86083355b8a6b41eed006b4685f: 1237/1237 Python, Struktur bis zum letzten Prüfpunkt, Verträge, Node/JS, Verteilungsschutz, Mond18, OPERA6 und GBIF-Schutz bestanden. Beide öffentlichen Workflows unter Python 3.12/3.13 erstmals vollständig grün.
- Neuer Code aus Bundle/ZIP/LFS tatsächlich wiederhergestellt: 545 Quelldateien, 184 Runtimekomponenten, 38 LFS-Payloads. Alle vorigen 160 Artefakthashes erneut bestätigt, neuer vollständiger lokaler Betreibertransfer vorbereitet.
- Konkreten VM109-Realabnahme-/Backup-/DRA-/Konfigurationsrestoreplan erstellt, nichts installiert. Reale HA-/DRA-Abnahme und physisch externe Kopie offen. STOPP; kein Merge/Release/DWD-Kern.

## WR-DWD-REAL-01-PREP – Installationsvorbereitung ohne Versions-/HA-Änderung

- R12-Code a93d1a8 und Übergabe227b753 als technisch abgenommene geschützte Referenzen dauerhaft dokumentiert und erneut gesichert.
- Tatsächliches PREP-ZIP aus exakt184 Runtimeblobs plus Legaldateien/Deploymentmanifest, zweimal byteidentisch erstellt. Produkt1.0.3/Loader333 unverändert; spätere DEV-Identität1.0.4.dev1/Loader334 nur vorgeschlagen.
- Root-DRA-V1-Manifest und dessen einzelne Hash-/Index-Gatefreigabe ergänzt. Beide vorhandenen lokalen DRA-Engines durch echten Inventar-/Staging-/Backup-/Installations-/Restorecode an synthetischen Zielen geprüft; keine DRA-Quelldateien oder HA-Systeme verändert.
- Vier tatsächliche Raw-Contents-PNG-Abrufe gehasht; keine LFS-Zeiger in Runtime. Linuxx86_64-Abhängigkeiten für Python3.12/3.13 als je10 Wheels samt Metadaten/Hashes gesichert, tatsächliche VM109/Imports ungeprüft.
- 33 nummerierte Realtestfälle, Installations-/Rückfallverfahren und vollständiges unabhängiges Operatorpaket vorbereitet. Python1237/1237, Preservation161/161 und öffentliche CI beider Pythonversionen grün. STOPP; kein Merge/Release/Versionswechsel/HA/DWD-Kern.

## WR-DWD-REAL-01-BUILD – 1.0.4.dev1 / Loader334

- Tatsächlichen privaten empfohlenen DRA-Kanal remote geprüft:850c3542,0.10.330/Loader333; lokale ältere Arbeitskopie nicht als Kanalstand verwendet. Keine Versionsnamenskollision, keine privaten Quellen übernommen, privater Kanal unverändert.
- Exakt fünf Versions-/Loader-/Cache-/DEV-Anzeigemetadaten aktualisiert.179/184 Komponenten bytegleich, alle184 nach exakter Metadatenumkehr gleich; Verträge und fachliche Runtime unangetastet.
- Zehn einzelne Dateiausnahmen mit Hash/Blob/Scope, sechs additive DEV-Version-/Scopegegenproben. Alle bisherigen161 Identitäten erhalten. Produktversionen und API-Vertragsversionen getrennt.
- Build d93a4c1e77453d1340f0330cba9dbe18577abeef:1243/1243 Python,167/167 Preservation, Struktur/Verträge/Node/JS/Datenschutz/Mond/OPERA/GBIF lokal und CI3.12/3.13 grün.
- Tatsächliches DEV-ZIP zweimal byteidentisch gebaut. Beide lokalen DRA-Engines samt tatsächlicher Markerextraktion, Installation und Rückfall an neuen synthetischen Zielen bestanden. AwesomeVersion25.8.0 validiert DEV-Format; bestehende numerische DRA-Vergleichsgrenze für spätere FINAL-Promotion ausdrücklich dokumentiert.
- Vorher und neuer Build tatsächlich aus Bundle/ZIP/LFS wiederhergestellt; alle267 früheren Artefakthashes erneut geprüft, vollständiger neuer Operatortransfer vorbereitet. Keine HA-Installation/Realabnahme, keine externe Kopie, kein Release/Merge/DWD-Kern. STOPP.

## WR-DWD-REAL-01-DEPLOY-PREP – 14.12.2026

BUILD abgenommen. Privaten deploy/dev850c3542 erneut gelesen, vollständige private
Bundle-/ZIP-/lokaleExtras-Sicherung und tatsächlicher Quellrestore. Vollständiges
pfadweises Delta privat inventarisiert.184 exakte BUILD-Runtimefiles/1272 unberührte
private Restdateien projiziert, keine Branchänderung. DRA-V1/V2-Privatbindung und
Rückfall synthetisch bestanden, V2-Preflight und Preservation167/167 bestanden.
Übertragungs-/Rückfallplan,33 privateKanal-Realtestschritte, kompakte externe
Recovery-Anleitung und separater DRA-Versionsfolgeauftrag dokumentiert.
Keine Runtime-/Vertrags-/DRA-/HA-Änderung. Verbindlicher STOPP.

## WR-DWD-REAL-01-HOTFIX – 14.12.2026

Genehmigtes LAB_FRONTEND_REV-Literal korrigiert, Produkt/Loader unverändert.
Dauerhafter unveränderter DRA126-Guard/V1-Extraktor mit6 Gegenproben und4 weiteren
Schutzprüfungen.1253/1253 Regression,177/177 Preservation, öffentliche3.12/3.13-CI
grün. Öffentlicher Code1959775; privater Hotfix3cc648be synchronisiert und remote
verifiziert. Exakt eine Runtimezeile,183/1272 sonstige Blobs unverändert.
Recovery vor/nach tatsächlich geprüft. Keine HA-Installation, verbindlicher STOPP.
