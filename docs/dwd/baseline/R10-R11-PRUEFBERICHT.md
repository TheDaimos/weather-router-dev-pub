# WR-DWD-BASELINE-01 – R10-Fall-B-Reparatur und R11

Christian Köhler – ursprünglicher Schöpfer, Projektgründer und Auftraggeber.

Ausgangsstand `37ef07a5c99e742703a971ec06468731000eb81d`, ausschließlich
`TheDaimos/weather-router-dev-pub@feature/dwd-baseline-repair`.
Exakter Codecommit, endgültige Regression, öffentliche CI und aktualisierte
Recovery-Artefakte werden nach ihrer tatsächlichen Ausführung unten ergänzt.

## Inventarisierter, isolierter Änderungssatz

[Vor Implementierung erfasste Abrufpfade und Dateien](R10-R11-IMPLEMENTIERUNGSINVENTAR.md).
Sechs vorhandene Runtimedateien geändert und genau ein neues GBIF-Schutzmodul
ergänzt. Frühere GVP-Header- und Export2Git-Korrekturen bleiben byteidentisch erhalten.
Andere Provider, Consumer-Verträge, Schemas, Manifeste, Loader und Workflows
bleiben unverändert. Kein neuer DWD-Kern, kein neues Produktrelease.

`gbif_domain_consent` ist ein additiver boolescher Optionsschlüssel, Default und
fehlend = `false`, `true` ausschließlich ausdrücklich gespeicherte Zustimmung.
Keine Ableitung aus alten allgemeinen Listen. Bestehende Nutzer benötigen einmalig
die genehmigte Bestätigung. Router, biologischer Fachbereich, GBIF-Provider und
gegebenenfalls Consumerprofil bleiben weitere notwendige Bedingungen.
Ein Profil kann Zustimmung oder globale Freigaben nicht ergänzen.

Die bestehende Admin-Routingoberfläche zeigt „GBIF ausdrücklich erlauben“ mit
Erklärung für bestehende Installationen und Widerruf. Das vorhandene adminpflichtige
Routing-Update validiert und persistiert atomar; alle fremden Optionsschlüssel,
explizites AUS, leere Listen und Sidebarentscheidungen bleiben erhalten. Keine
Migration, kein Entitätswechsel. Die zusätzliche Option erweitert ausschließlich
die administrativen Routing-Settings, nicht öffentliche Consumer-V1/V2-Verträge.

Consumer-Eligibility und Admin-Providerpolicy sperren ausschließlich GBIF mit der
vorhandenen `provider_disabled`-Semantik. Die zentrale GBIF-Schranke prüft außerdem
unmittelbar vor Sessionerzeugung/HTTP sowie nach Await erneut die tatsächlichen
Config-Entry-Optionen. Direkte Map-, freie Taxon-, Match- und Diagnoseaufrufe der
originalen GBIF-Klasse können diese globalen Bedingungen nicht umgehen.
Keine Änderung von Quell-URLs, Taxonkatalog, Revision, Metadaten oder Exportformat.

Widerruf stoppt spätere Requests und unterdrückt die Deskriptorausgabe nach einer
bereits laufenden Anfrage. Eine gestartete HTTP-Anfrage wird dadurch nicht rückwirkend
ungeschehen; früher ausgegebene öffentliche GBIF-Kachel-URLs sind extern nicht
widerrufbar. Unbekannte private Extensions mit eigener HTTP-Implementierung bleiben
nicht überprüfbar. Profile werden an der Consumergrenze geprüft; ein Direktaufruf
ohne Profilkontext erhält keine erfundene Profilidentität.

## Ursprüngliche drei GBIF-Prüfidentitäten

`test_p5_bio_inventory.py`, `test_p5_bio_static_acceptance.py` und
`test_p5_bio_intent_design.py` prüfen weiterhin exakte Registryidentität,
biologische Domäne und historische Fachsemantik. Ein allgemeines Registrydefault
`true` ist nun ausdrücklich von tatsächlicher Quellenberechtigung getrennt:
zusätzliche echte Verhaltensprüfung zeigt ohne Zustimmung null HTTP-Aufrufe, mit
Zustimmung einen synthetischen Consumerrequest, bei Profilübersteuerungsversuch
weiterhin null. Historische JSON-Inventare und `domain_opt_in_hard_gate` /
`keep_existing_domain_opt_in` bleiben unverändert. Keine Assertions pauschal
abgeschwächt, kein Test gelöscht, deaktiviert oder übersprungen.

## R11 und neu sichtbarer Blocker

Die vollständige historische Liste aus 38 Modul-/Klassenidentitäten bleibt im
Strukturscript erhalten. `_verify_provider_delta` verlangt zusätzlich genau
`opera/OperaProvider` und vergleicht die vollständige Menge plus eindeutige Anzahl.
Fehlende, zusätzliche, ausgetauschte oder doppelte Einträge werden abgelehnt.
Keine Runtime-Registryänderung. R9-Versionen und alle übrigen Struktur-/Vertrags-/
Architekturprüfungen durch AST-Rücknormalisierung unverändert nachgewiesen.

**Danach erstmals sichtbar:** `consumer capability map: expected 227 public
capabilities, got 230`. Historische feste Capability-Zählprüfung, bereits vorhandene
drei R1/R2-OPERA-Metadatenfähigkeiten; keine neue Capability dieser Iteration.
Kein eigenmächtiger Austausch weiterer Sollwerte. **Strukturprüfung und damit
public-ci bleiben rot.** Spätere Strukturprüfungen sind wegen dieses Abbruchs noch
nicht alle erreicht; eine vollständige grüne Strukturabnahme wird nicht behauptet.
Ein nächster Vorschlag wäre eine separat freizugebende Prüfung der vollständigen
historischen Capability-Identitäten plus exakt der belegten drei Metadaten-IDs,
mit Negativfällen; keine Änderung von OPERA-Runtime oder wissenschaftlichen Freigaben.

## Ausführbare Nachweise und Preservation

Alle bisherigen 115 Prüfidentitäten erhalten; additive GBIF-/R11-Matrix umfasst
24 weitere Prüfmethoden, zusammen 139 Preservation-/Gegenproben. Darunter:
alle mindestens 20 geforderten Zustände, direkte Abrufgrenzen, administrativer
Taxonabruf, grant/save/revoke, simulierte Optionspersistenz/Neustart, ungültige
Werte, Profilrestriktionen, synthetische HTTP-Fehler/Timeouts, null Sessionerzeugung
ohne Zustimmung und Widerruf während Await. Echte Pollenadapterfunktion mit
synthetischem HTTP unabhängig ausgeführt. DWD-/OPERA-/NASA-Eligibility bleibt bei
beiden Zustimmungszuständen und GBIF-Fehlern unabhängig; bestehende umfangreichere
Cross-Provider-Mosaiktests bleiben erhalten.

Der Node-Admin-Gegenbeleg führt tatsächlichen Renderer, Changehandler, Updatepfad
und Rerender mit synthetischem DOM/HA aus. Kein echter Browsertest oder HA-Auth-
Realtest behauptet. Admin-Dekorator und tatsächliches voluptuous-Schema zusätzlich
geprüft. Originale Node-Export-/Datenschutzprüfungen bleiben unverändert.

Neue [13 einzelne Dateiausnahmen](R10-R11-EXCEPTIONS.json) mit Ausgangs-/Übergabe-/
Zielblobs und SHA256; vorherige Listen unverändert gehasht, zusammen 70 bestehende
Dateiausnahmen. Zwei vorher neue Gate-/Testdateien zusätzlich eingefroren, vier
neue Source-/Test-/Werkzeugdateien einzeln exakt eingefroren. Keine pauschale
Runtime- oder Testfreigabe. Gatekontrollcode separat geprüft. AST-Gegenprobe
entfernt nur additive Consentknoten und verlangt Originalgleichheit aller übrigen
Python-Runtimenodes; Frontendgleichheit außerhalb der zwei additiven Abschnitte
bytegenau. [Scope und 115 ursprüngliche IDs](R10-R11-SCOPE.json).

Zwischenprüfungen legten Fehler ausschließlich in neuen Testfixtures/-Scopeprüfungen
offen (Adminfixture mit unvollständigem Providerkatalog, fehlende Helperimports,
Async-AST-Normalisierung und voluptuous-Dictschlüssel). Diese wurden gezielt
korrigiert; endgültige Ergebnisidentitäten gesondert vergleichen. Kein solcher
Zwischenlauf wird als grüner Abschluss ausgewiesen.

## Recovery und verbindlicher STOPP

[Konkreter Rückfallleitfaden für Consent/Optionspersistenz](R10-R11-RECOVERY-LEITFADEN.md).
Vor Änderungen Ausgangsstand aus Bundle/ZIP/LFS tatsächlich geprüft. Alte
128 Artefakte bleiben erhalten. Neue Codesicherung, Hashvergleich und finales
Synchronisationsprotokoll nach tatsächlicher Ausführung ergänzen.

Keine physisch externe Kopie und keine reale HA-/DRA-Wiederherstellung behauptet,
keine Installation und keine VM kontaktiert. PROD VM101 unverändert.
Nach Code-/CI-/Recovery-/Remoteprüfung **verbindlicher STOPP**. Keine automatische
Übernahme, kein Merge/PR/Release/Tag, keine DWD-Kernimplementierung. Die zusätzliche
Strukturabweichung benötigt eine gesonderte Freigabe.
