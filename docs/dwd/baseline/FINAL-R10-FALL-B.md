# R10 – GBIF-Schutzfunktion: Fall B / STOPP für diesen Einzelfall

**Christian Köhler – ursprünglicher Schöpfer, Projektgründer und Auftraggeber.**

**Keine GBIF-Runtime- oder Defaultänderung und keine Korrektur der drei
betroffenen historischen Prüfmethoden umgesetzt.**

## Historische Sollsemantik

`docs/p5_bio_semantics.v1.json` verlangt ausdrücklich eine Domain-Opt-in-Hartschranke;
`docs/p5_bio_intent_design.v1.json` fordert deren Erhaltung. Beide Dokumente sind
gegenüber dem geschützten privaten Vergleichsstand
`c88b95aae186fd518deeb87d7d3dd90a97b218d9` blobidentisch mit den bereits öffentlichen
Dokumenten: `fce5b053dc78302ed6ca6fc0702d09121fcf067e` beziehungsweise
`534931889894c448b27f556c44000526c93fe7e9`. Keine privaten Inhalte wurden kopiert.
Die jüngere allgemeine Aktivierung der Standardprovider für Neuinstallationen
ersetzt laut Betreiberfreigabe diese spezielle Schutzanforderung nicht.

## Ausgeführte Verhaltensprüfung und Grenzen

`scripts/dwd_baseline/gbif_activation_probe.py` führt unveränderte echte Funktionen
aus: Optionsmerge und Validierung, `_runtime_state`, `_candidate_enabled`,
Profilregeln und die drei tatsächlichen Eligibility-Comprehensions des V1-Resolvers.
Anschließend laufen der vollständige echte `_resolve_candidate`-Ressourcenpfad
und die tatsächlichen GBIF-Adapter-/Taxon-Match-Methoden samt Normalisierung.
HA-Objekte, Provider-Metadatentypen und HTTP-Transport sind synthetische Fixtures.
Der HTTP-Aufruf wird lokal aufgezeichnet, eine synthetische GBIF-Antwort geliefert.
**Kein Live-GBIF, kein vollständiger HA-WebSocket-/Authentifizierungstest und
kein Download von Kachelpixeln.** Descriptorproduktion ist kein Datenverfügbarkeitsbeweis.

| Ebene | Verifizierter Ausgangsstand |
|---|---|
| Registrierung | `GbifBiodiversityProvider` registriert, Domäne `biological_hazards` |
| Providerdefault | Registry und Neuinstallationsoptionen aktivieren GBIF |
| Fachbereich | Neuinstallationsdefaults aktivieren auch `biological_hazards` |
| Ausdrückliche Betreiberentscheidung | In der frischen Probe fehlen beide Aktivierungsoptionen vollständig; der echte Merge ergänzt sie trotzdem aktiv |
| Routing | Echte globale/domain/provider Eligibility liefert geeignet |
| Profil | Ohne Profil keine zusätzliche Zustimmung nötig; restriktive Profile können weiterhin sperren |
| Netzwerk/Quellennutzung | Geeigneter Kandidat löst ohne ausdrückliches Opt-in den simulierten GBIF-Taxon-Match-Request aus und erzeugt einen Kachel-Descriptor |

Zehn Fälle werden tatsächlich ausgeführt. Frische Defaults und ausdrücklich
gesetztes GBIF+Domain lösen jeweils genau einen synthetischen HTTP-Aufruf aus.
Provider-AUS, Domain-AUS, Router-AUS, leere Provider-/Domainlisten, Profil-Ausschluss
und ein Profil ohne globale Domainfreigabe lösen keinen solchen Aufruf aus.
Gespeicherte Eingaben bleiben unverändert. Bei ausgeschalteter biologischer Domäne
bleibt der unabhängig aktivierte DWD-Wetterpfad geeignet. Der zugrunde liegende
Code für alle weiteren Provider bleibt vollständig unverändert.

**Befund:** Gewöhnliche Ausschluss-/Profilgates funktionieren. Die spezielle
positive, ausdrückliche GBIF-Domainzustimmung ist für frische Defaults dagegen
nicht vollständig erhalten. Das ist **Fall B**, kein Äquivalenznachweis für eine
bloße Umstellung der drei historischen Test-Sollwerte. Kein automatisches Polling
behauptet: der nachgewiesene Abruf wird durch eine Consumer-Anfrage ausgelöst.

## Minimaler Reparaturvorschlag – nicht implementiert

Eine gesonderte, ausdrücklich gespeicherte **GBIF-spezifische Bestätigung für die
biologische Domäne** könnte die vorhandenen Regeln ergänzen. Fachbereich aktiv,
Provider aktiv, Router aktiv und Profilzulässigkeit bleiben notwendige Bedingungen;
für GBIF wäre zusätzlich diese ausdrückliche Bestätigung nötig. Andere biologische
oder meteorologische Provider erhalten keine zusätzliche Schranke.

Mögliche gezielte Dateien und Aufgaben nach individueller Freigabe:

- `const.py`: neuer klar benannter GBIF-Zustimmungsschlüssel mit fehlend = nicht
  bestätigt; keine Änderung der globalen Provider-/Domainlisten.
- `__init__.py`: Boolvalidierung, defensive Persistenz und administrative
  Routing-Settings-Ausgabe. Fehlende Zustimmung nicht aus allgemeinen Altlisten
  ableiten; keine irreversible Migration.
- `consumer_api.py`: Zustimmung im tatsächlichen Runtimezustand lesen und gezielt
  bei GBIF-Eignung verlangen. Sonstige Provider-/Fallback-/Profilregeln unverändert.
- `websocket_api.py`: der vorhandene Adminpfad `biological_taxon_layer` prüft heute
  `_provider_policy`; auch hier wäre die gezielte GBIF-Bestätigung vor Abruf nötig.
- Vorhandene administrative Routingoberfläche: verständliche ausdrückliche
  Bestätigung speichern; öffentliche Wetter-Consumer-V1/V2-Verträge nicht erweitern.

Dies ist ein **Vorschlag zur Einzelfreigabe**, keine fertig entwickelte neue
Option oder Runtimefunktion. Ein rein an der Consumer-Grenze angebrachter Fix
deckt nicht automatisch fremde Direktaufrufe der internen Providerklasse ab.
Falls auch diese verbindlich zu sperren sind, müsste eine zusätzliche zentrale
GBIF-Abrufprüfung im Provider gezielt genehmigt und mit Extensions geprüft werden.
Keine pauschale Garantie für unbekannte private Aufrufer.

## Folgen und noch notwendige Betreiberentscheidung

- **Neuinstallation:** Ohne ausdrückliche Bestätigung keine GBIF-Anfrage; alle
  anderen Standardprovider behalten ihre Defaults und unabhängigen Abrufpfade.
- **Bestehende GBIF-Nutzer:** Eine allgemeine gespeicherte `true`-/Domainliste
  beweist nicht, ob sie ausdrücklich gewählt oder durch damalige Defaults
  persistiert wurde. Automatische Zustimmung wäre unbelegt. Eine neue einmalige
  Bestätigung könnte bestehende GBIF-Nutzung bis dahin unterbrechen; dies benötigt
  Christians bewusste Kompatibilitäts-/Migrationsentscheidung.
- **Gespeicherte Entscheidungen:** Explizites AUS und leere Listen bleiben AUS;
  kein Profil kann fehlende globale Freigabe oder fehlende Bestätigung übersteuern.
  Vorhandene Optionen, Entitäten und Consumer-Identitäten nicht umbenennen.
- **Andere Provider/Consumer:** Keine globale biologische Abschaltung und keine
  Wetterprovider-Auswirkung; nur GBIF könnte bis zur Bestätigung nicht geeignet
  sein. Bestehende Unavailable-Semantik verwenden, kein erfundener Nullbestand und
  kein Ersatz durch Wetterwarnungen oder andere biologische Daten.
- **Rückfall:** Vor Umsetzung vollständige Code- und private Config-Entry-/Options-
  Sicherung auf freigegebenem DEV-Ziel. Neuer Schlüssel wäre rein additiv;
  Quellrollback und geprüfte Optionswiederherstellung dürfen keine Daten verlieren.
  Der Rückfall auf die jetzige Runtime würde auch den hier belegten fehlenden
  positiven Schutz wiederherstellen und bedarf deshalb einer bewussten
  Betreiberentscheidung. Keine HA-/DRA-Rückfallabnahme vorgetäuscht.

**STOPP für R10 nach Fall B.** Drei historische GBIF-Testidentitäten unverändert
rot lassen; keine globale Defaultkorrektur, keine Providerdeaktivierung und keine
automatische Sicherheits-/Runtimeänderung im laufenden Auftrag.
