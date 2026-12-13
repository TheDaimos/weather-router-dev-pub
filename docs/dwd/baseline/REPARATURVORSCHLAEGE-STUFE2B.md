# Fachliche Aufklärung und konkrete Vorschläge – keine Reparaturfreigabe

**Christian Köhler – ursprünglicher Schöpfer, Projektgründer und Auftraggeber.**

Stand: 13.12.2026. **Keiner der folgenden Vorschläge wurde umgesetzt.**
Die 183 Runtime-Dateien und sämtliche Vertragskopien bleiben unverändert.
Alle 74 offenen Pythonidentitäten mit Originalassertions und Quellstellen:
[STAGE2B-FINDINGS.json](STAGE2B-FINDINGS.json). Reproduzierbare Datengegenproben:
[STAGE2B-COUNTERPROBES.json](STAGE2B-COUNTERPROBES.json).
Öffentliche historische Commit-/Blobanker: [STAGE2B-PROVENANCE.json](STAGE2B-PROVENANCE.json).

## R1 – 14 Vertragspfade / 27 scheiternde Tests

Der initiale öffentliche Commit `b34bc4c610155dbceaeed14431838dfc2cf15e79`
enthält auf beiden Seiten 38 Provider / 280 interne / 227 öffentliche Fähigkeiten.
Commit `598a6fde2fb4ac703a600c57cdf94905b729baf5` ergänzt ausschließlich in der
Runtime RATE-/DBZH-Discovery (39/282/229); sein Titel nennt „approved OPERA-only“.
`13d0bf1d95aff43fc4ed6300e9540946008dea3a` ergänzt RATE-History (39/283/230).
Die Vertragskopie bleibt 38/280/227. Alle 14 heutigen Unterschiede betreffen
diese drei OPERA-Metadatenfähigkeiten; keine gemeinsamen Altwerte unterscheiden sich.

**Fachliche Grenze:** `value`, nicht numerisch, quantity/unit null,
`metadata_discovery_only`, keine Freshness-/Coverage-/Rasterautorität.
Die öffentlichen Notizen verweigern ausdrücklich eine wissenschaftliche
Raster-/Messwertfreigabe. Diese drei IDs sind keine RATE-/DBZH-Rasterfreigabe
und dürfen nicht in den gemeinsamen Niederschlagsraster-Intent eingehängt werden.
RATE/DBZH/ACRR und ihre bestehenden wissenschaftlichen Gates bleiben separat.

**Vorschlag nach Einzelfreigabe:** nur die 14 aufgeführten Pfade in
`contracts/consumer_v1/capability-map.draft.json` als freigegebene Metadatenverträge
ergänzen; exakte Mengen, Nullphysik, Ressourcentyp, Coverage, Quellen- und
Zeitsemantik sowie unveränderte Altpfade prüfen. Alternativ zunächst weitere
Betreiberunterlagen zur ursprünglichen öffentlichen Freigabe beiziehen.
**Ein Commit-Titel und eine größere Runtime sind kein selbständiger Nachweis
einer ursprünglichen Betreiberfreigabe.** Die ursprüngliche Freigabe aller
öffentlichen Einzelpfade ist damit noch nicht lückenlos belegt.

## R2 – 23 Zählsollwerte und vier Inventarfehler

Die Delta-Mengen sind exakt OPERA: +1 Provider, +3 interne und +3 öffentliche IDs,
keine gelöschten Alt-IDs. Physik: **199 numerisch / 84 nicht numerisch**;
der alte Sollwert 81 nicht numerisch erklärt sich durch die drei Metadatenobjekte.
Unabhängige Gegenproben hinter den historischen ersten Zählassertions bestätigen
weiterhin 3 Aviation-, 88 biologische und 33 Space-IDs, das aggregierte
Civil-Warning-Feed und Public-Safety-Hazard-Semantik.

P6-010-Inventar und Klassifikation fehlen dieselben drei öffentlichen IDs;
P6-020 fehlt Provider `opera` (verursacht auch das verbleibende `StopIteration`);
P6-030 fehlen die drei internen und öffentlichen Graphknoten. Das ist präziser
als bloß geänderte Summen. `nina_supplementary` ist ein Pythonmodul mit **drei**
Provideridentitäten (`nina_flood`, `nina_katwarn`, `nina_biwapp`), kein einzelner
Provider. Die Gegenprobe ermittelt deshalb tatsächliche Klassen-IDs.

**Vorschlag nach R1-Freigabe und eigener Dateifreigabe:** P6-Inventare,
Klassifikation, Graph, Machine-Audit und betroffene Zähltests um genau diese
dokumentierten Metadatenpfade ergänzen. Historische Baselinefelder in P5-Design-
und Inventardokumenten als historische Baseline erhalten; aktuelle Mengen über
eine explizite Delta-Bilanz prüfen. Nicht alle historischen Zahlen ersetzen.
Vollständige Knoten-/Kanten-/Semantikprüfungen behalten, keine Consumer-Annahme
über wissenschaftlich freigegebene OPERA-Niederschlagsraster hinzufügen.

## R3 – 14 Defaultprüfungen

Öffentliche Herkunft: Registry und `DEFAULT_ENABLED_PROVIDER_IDS` werden mit
`13d0bf1…` für **neue** 1.0-Installationen auf sämtliche 39 Standardprovider
gestellt. `providers/__init__.py` hängt Registry-Metadaten beim Laden an die
Providerinstanzen. Ältere Inventare/Tests verlangen an verschiedenen Stellen
Opt-in, unter anderem GloFAS, NINA, GDACS, Aviation, GBIF, Police, Pollen und
Met-Norway-Astronomy. Der GDACS-Tropical-Test scheitert ebenfalls am Default,
nicht an der geprüften Rolle „disaster awareness“.

Die vollständigen echten Funktionen `_options_with_defaults` und
`_validate_options` wurden mit synthetischem HA-Entity-ID-Prädikat ausgeführt:
explizit gespeicherte Providerlisten (auch leer), Domains, Router aus und Sidebar
aus bleiben erhalten; die Eingabe wird nicht verändert. Das beweist den Mergepfad,
keine reale Config-Entry-/Migrationsabnahme und keine Netzfreigabe aller Provider.
Die vorhandenen deny-only-/Fehlerisolationsprüfungen bleiben grün.

**Betreiberentscheidung erforderlich:** Soll die vorhandene 1.0-Neuinstallations-
Policy die früheren Opt-in-Vorgaben ablösen? Dann nur die fachlich belegten
Test-/Inventarvorgaben anpassen, mit Neu-/Bestands-/Leeroptionen-Gegenproben.
Falls spezielle Opt-in-Pflichten weiter gelten, zunächst getrennten minimalen
Runtime-/Migrationsvorschlag mit Betreiberfolgen erstellen. Kein pauschales
Deaktivieren von Providern und kein Überschreiben gespeicherter Entscheidungen.
Quellkommentar und Snapshot belegen die Änderung, nicht ihre ursprüngliche
vollständige fachliche Freigabe.

## R4 – zwei GVP-Prüfungen: URL, nicht verlorene Vulkanrolle

Die ursprüngliche Stufe-1-Kategorie „Default/Rollen“ war hier zu grob.
Die Prüfungen scheitern am erwarteten User-Agent-Link zu `weather-router-dev-pub`;
die unveränderte Runtime nennt `weather-router-dev`. Der Revisionsmarker
`wr-0.10.132-gvp-http-identification-1`, Wochenberichtsrolle, report_type und
report_categories sind vorhanden. Diese alte **Providerrevision** gehört nicht
zur reparierten Produktversionsprüfung und wurde unverändert erhalten.

**Vorschlag:** fachlich vorgesehenen öffentlichen HTTP-Identifikationslink
entscheiden; bei Änderung nur die betreffende Header-URL und gezielte
HTTP-Fixture/UA-Prüfung freigeben. Alternativ gültigen bestehenden Header
fachlich bestätigen und dann nur diese Testvorgabe korrigieren. Keine
Vulkanrollen oder Quellenklassen zur Testberuhigung verändern.

## R5 – zwei Aurora-Zeitprüfungen

Die Altprüfungen verlangen den Wortlaut `valid_time = _iso_time(...)`.
Tatsächlich verwendet die Consumer-Grenze `_provider_time` und die bestehende
registrierte UTC-Normalisierung. Der vollständige unveränderte SWPC-Adapter wurde
mit synthetischer HTTP-Antwort ausgeführt: Observation Time bleibt `data_time`,
Forecast Time bleibt `valid_time`; fehlende Pflichtquellzeiten werden abgewiesen.
Beide Rollen sind getrennt registriert (`observed_at` / `valid_at`). Echte
Consumer-Zeitfunktion und Normalisierung bestätigen Offsetäquivalenz, fehlende
optionale Zeit ohne Abrufzeitersatz und Ablehnung von naiven/ungültigen Zeiten.
Für Aurora ist kein `forecast_reference_time` registriert; fehlend bleibt fehlend.

**Vorschlag:** nach Dateifreigabe die zwei Quellwortlaut-Assertions durch
Verhaltensprüfungen der tatsächlichen Grenze ersetzen, übrige Rollenassertions
behalten. Keine Zeitfelder/Verträge/Prognosephysik ergänzen. Keine Live-SWPC- oder
Aurora-Consumer-Abnahme behauptet.

## R6 – explizite physikalische Pilotsemantik

Der Alt-Test fordert für jedes `candidate_semantics`-Objekt `numeric=True`.
Exakt die drei OPERA-Metadatenobjekte sind ausdrücklich **nicht numerisch** und
haben quantity null – in beiden vorhandenen Runtime-Tabellen konsistent.
**Vorschlag:** nach Dateifreigabe numerische Pilotmengen weiterhin streng auf
Gleichheit prüfen; bei nicht numerischen Metadaten Nullmenge/-einheit und
Metadatenmethode verlangen. Niemals die Runtime auf erfundene Niederschlagswerte
oder numerische Discovery-Objekte ändern.

## R7 – Diagnosebutton

Der Alt-Test sucht `✓ In Git`; Runtime zeigt `✓ Export2Git`. Die unveränderte
echte Headerfunktion wurde mit synthetischen DOM-Kontrollen ausgeführt:
bestätigter aktueller Trace wird markiert; ein anderer Trace verliert die
Markierung. **Vorschlag:** nach Dateifreigabe die alte Textassertion durch
aktuellen Text plus diese Verhaltensprüfung ersetzen. Tracebindung erhalten.

## R8 – eigenständiger Node-Export und zusätzliche unbekannte Capability

Die echte Runtime verwendet einen stabilen historischen Katalog. Radar ist dort
**206**, unabhängig von Discovery-Subset, Reihenfolge oder leeren Discovery-Daten.
Der ursprüngliche Test erwartet für ein Zwei-Element-Subset **001**. Die neue
Gegenprobe prüft Anzeige gleich Archiv, statt 206 nur als neue Zahl festzuschreiben.
Traceidentität und unveränderte Originaldaten bleiben erhalten; widersprüchliche
manuelle Auswahl blockiert den Export. Die ursprünglichen Datenschutzprüfungen
vor der fehlschlagenden Zeile laufen weiterhin; reale Exporte wurden nicht gesendet.

**Zusätzlicher Befund:** Bei unbekannter, im Subset enthaltener Capability zeigt
der Katalog `NEU`/`unregistered=true`; der Export schreibt auch `NEU` in
`capabilityUiNumber`. Ohne Discovery-Eintrag fehlt das Feld. Die danach im
Originaltest stehende Assertion erwartet `undefined` (Zeile 130). **In ihrer
originalen Fixture fehlt der unbekannte Discovery-Eintrag; diese Konstellation
bestätigt die Gegenprobe.** Erst die zusätzlich untersuchte Konstellation mit
unbekanntem Discovery-Eintrag zeigt den Platzhalterexport. Das ist ein weiterer
offener Randfall, kein nachgewiesener zweiter Fehler der Originalfixture und
**kein zusätzlicher Pythonfehler**. Der Originaltest bleibt unverändert rot.

**Getrennte Vorschläge:** (a) nach Testfreigabe Anzeige/Archiv anhand des echten
Katalogs vergleichen; (b) nach individueller **Runtime-/Exportfreigabe** keine
Platzhalter oder unregistrierten Nummern archivieren, bekannte historische
Nummern unverändert erhalten. Gegenproben für registriert, unregistriert,
fehlend, Subset-Reihenfolge, Tracewechsel und Archivziel-/Datenschutz beibehalten.

## Weitere Abnahme

Alle R1..R8 bleiben Vorschläge. Auch reine Sollwert-/Teständerungen aus S2-03..06
sind in dieser Freigabe noch nicht umgesetzt. Vor Umsetzung genaue Dateien,
Semantik, neue Blobausnahmen und Regression benennen. HA DEV VM109 benötigt
gesonderte reale Testfreigabe; PROD VM101 bleibt unangetastet. DWD 2a.2 bleibt
zurückgestellt. **STOPP zur Betreiberentscheidung.**
