# DWD-Ausbau – Verkehrsoptionen, Warnprofile und Standortumkreis

**Stand:** 15.12.2026 · **Betreiberentscheidungen:** Christian Köhler. **Status:** UI-/Konfigurationsvorgabe dokumentiert; keine Runtime-Implementierung, kein Vertragsmerge.
**Technischer Bezug:** veröffentlichte WeatherRouter FINAL **v1.0.4**, bisheriger DWD-Kernauftrag in diesem Branch, WSP `review/v3.8-dwd-konzept/docs/dwd/MASTER-HANDOFF-DWD.md` und `ENTSCHEIDUNGEN-V3.8.md`. Frühere Konzeptteile gelten nur soweit sie dieser expliziten neueren Betreiberentscheidung nicht widersprechen.

## 1. Neue bestätigte Produktentscheidung

Der Betreiber möchte **Verkehrs-/Straßenwetteroptionen ausdrücklich von Natur-/Allgemeinwetteroptionen trennen** und sie **in den WeatherRouter-Providereinstellungen als eigene zusammengehörige Gruppe** anzeigen. **Jede Verkehrs-Datenart wird einzeln an- und abwählbar, sowohl in den Providereinstellungen als auch im künftigen DWD-Modul.** Beide Ansichten steuern ein und dieselben persistierten Fachbereichs-/Produktfreigaben, nicht voneinander abweichende Kopien. Bestehende Provider- und Router-Hauptfreigaben bleiben übergeordnet.

Weather Station Premium (WSP) soll auf Grundlage des **persönlichen Standorts oder konfigurierbaren Wohnorts** eine **einstellbare Entfernung/Umkreis** bieten. Amtliche DWD-Warnarten und Datenprodukte sollen einzeln wählbar sein, damit Nutzer individuell bestimmen können, worüber sie benachrichtigt bzw. informiert werden.

## 2. UI-Informationsarchitektur – WeatherRouter

- **Providereinstellungen → DWD → Gruppen**: (a) **Verkehr & Straßenwetter**, (b) **Amtliche Wetterwarnungen & Naturgefahren**, (c) **Messstationen & Umweltbeobachtung**, (d) **Vorhersagen & Modelle**, (e) bestehende **Radar-/Niederschlagsdaten** in der passenden bisherigen Gruppe, ohne Umklassifizierung der vorhandenen DWD-WMS-/OPERA-Logik.
- **Verkehr & Straßenwetter** bündelt einzeln auswählbare, tatsächlich verfügbare Produkte: **Fahrbahnzustandsprognose (SWSMOS)**, **Fahrbahntemperaturprognose (SWSMOS)**, später nach eigenem Gate **echte Glättemeldeanlagen-Messungen (GMA/BUFR)**. Weitere Straßenprodukte erst nach Nachweis, nicht als fiktive aktive Quelle anzeigen.
- In der neuen **DWD-Modulansicht** dieselben Schalter einschließlich Status „Verfügbar“, „Noch nicht unterstützt“ oder „Quelle deaktiviert“, Originaldaten-/Modell-/Warnungslabel und Quellnachweis. Ausführliche Details optional einklappbar; keine doppelte globale Providerkonfiguration. Ein-/Ausschalten in Ansicht A muss nach Reload in Ansicht B identisch erscheinen.
- **Hierarchische Freigaben:** Router aktiv ∧ DWD-Provider aktiv ∧ Produktgruppe/Fachprodukt aktiv ∧ ggf. Host-/Netzfreigabe. Nie durch die zweite UI eine übergeordnete Abschaltung umgehen. Bei laufendem Abruf: gültige Quelle/Cacheentscheidung weiterhin durch Host/Provider; kein eigener Poller pro Schalter im DWD-Kern.
- Eine Produktfreigabe ist **nicht** automatisch eine wissenschaftliche Freigabe und **nicht** bereits eine aktive Benutzerwarnung. Insbesondere keine Ersetzung der OPERA-Originaldaten-/TEST69-Zulassungen.
- **Bestehende gespeicherte Einstellungen behalten Vorrang**. Neue Schlüssel brauchen explizite Migrationsregel; ein fehlender neuer Schlüssel darf nicht unbemerkt bisher deaktivierte Benutzerentscheidungen aktivieren. Vor Runtimeänderung gegen v1.0.4 FINAL reproduzierbar prüfen.

## 3. Persönliche Filter in Weather Station Premium

- **Standortquelle**: Home-Assistant-Zone/Home als vorgeschlagener Startpunkt; optional manuell definierter privater Standort, getrennt von frei konfigurierbarem Wohnort. Der tatsächlich verwendete Standort muss im UI ersichtlich und änderbar sein; kein Rückschluss aus IP.
- **Umkreis**: konfigurierbarer Radius in Kilometern mit einem initialen Vorschlag von **50 km** aus dem bisherigen DWD-Entscheidungsstand; später belegte sinnvolle Min-/Max-Grenzen festlegen. Entfernung nach Geometrie, nicht nach Ort-Namensähnlichkeit. Standort/Radius nicht in öffentliche Diagnosen oder GitHub-Repositories schreiben.
- **Warnarten einzeln wählen**: Gewitter, Wind/Sturm, Starkregen/Dauerregen, Schnee, Glätte, Glatteis, gefrierender Regen, Frost/Kälte, Hitze, Nebel, ggf. amtlich belegte weitere DWD-Kategorien. Für Winterarten ausschließlich gesicherte offizielle DWD-Ereigniscodes; bestehendes `snow_ice`/`cold`-Mapping bis zum freigegebenen Vertragsgate beibehalten.
- **Informationspräferenzen getrennt:** (1) Datenquelle aktivieren, (2) Kategorie anzeigen, (3) aktiv benachrichtigen (falls später implementiert). WSP-Opt-ins bleiben die **vier zuvor beschlossenen, adminbestätigten** Kategorien **amtliche Warnungen / SWSMOS / CDC / MOSMIX**, vorausgewählt, aber ohne bestätigtes Pop-up erfolgt **kein DWD-Abruf**. Die neu gewünschten Unterkategorien liegen innerhalb dieser expliziten Produktfreigaben; bei deaktivierter Obergruppe bleiben Unterkategorien inaktiv, nicht gelöscht.
- **Unterschiedliche Umkreissemantik:** DWD-CAP-Warnungen beziehen sich auf *amtliche Warnzellen/Polygone*. Für benachbarte Hinweise im Radius nur echte geometrische Schnittmengen auswerten, nicht alle Warnungen aus einem Umkreis pauschal als am eigenen Wohnort gültig darstellen. Fahrbahnprognosen beziehen sich auf **Straßenpunkte**, CDC-Messungen auf **Stationen**, MOSMIX auf **Prognosepunkte**. Standortrelevanz und Distanz getrennt von DWD-Gültigkeit darstellen.
- **Anzeige und Schwellen**: amtliche Schwere, gültig von/bis, Originalwarntext, Quelle, Daten-/Abrufalter, Messung vs Prognose vs Warnung und lokale Bezugslage. Unklare Verfügbarkeit niemals als „keine Gefahr“ ausgeben. Wetterstationseigene Hinweise/Intelligence-Kategorien später gesondert kennzeichnen, nicht als amtliche DWD-Warnung ausgeben.

## 4. Wiederverwendung des bestehenden DWD-Kerns

- Kein neuer zweiter DWD-Provider in WeatherRouter: **fachlich getrennte, sichtbare DWD-Konfigurationsmodule**, darunter ein neuer Straßenwetter-Bereich, die **denselben bestehenden DWD-Provider und später den gemeinsamen reinen `dwd_core/`** verwenden.
- Gemeinsamer reiner Python-DWD-Kern weiterhin ohne HA-Imports, Parser/Geometrie/Normalisierung und Quellmetadaten. Hostseitig WSP/WR jeweils eigene persisted options, Cache, Takt, Standortdatenschutz. Nicht beide Installationen gegenseitig zur Laufzeit verpflichten.
- Bestehendes DWD-Radar und OPERA nicht umschreiben. WSP kann deren Daten **optional über spätere freigegebene Consumer-Fähigkeiten** beziehen, kein eigener Radarstack.
- Neues Straßenwetter-UI erst produktiv einschaltbar, sobald SWSMOS-Quelle, Einheiten, Raum-/Zeitbezug, Modellhinweis und Fehlerzustände verifiziert sind. BUFR-GMA bleibt vor gesondertem Decoder-/Qualitätsgate deaktiviert.
- Consumer V1/V2, Aurora, GewitterRadar und V1.0.4 FINAL unverändert, bis der jeweilige separate Integrations-/Vertrags- und Regressionsgate freigegeben ist.

## 5. Umsetzungs- und Testgates

1. **Bestehende Tests/Featurebaselines neu prüfen.** `feature/dwd-core` dokumentierte am 13.12.2026 eine rote Ausgangssuite (1108 Tests, 99 FAIL/8 ERROR); parallel liegt `feature/dwd-baseline-repair` mit eigener Versions-/DRA-Historie. Keine pauschale Übernahme veralteter Branches in die veröffentlichte V1.0.4.
2. **Phase 2a.2**: CAP-Parser und Geometrie im reinen Kern, inklusive originales CAP / Legacy-Projektion, Polygon-Aussparungen, amtlicher Warnzellen und kontrollierter Nulltreffer. Private HA-Geräte und Final unberührt.
3. **Phase 2a.3**: SWSMOS, CDC, MOSMIX in getrennten fachlichen Produktmodulen; reale Quell-/Zeit-/Lizenzbelege, keine BUFR-Dekodierung ohne Freigabe.
4. **WR-UI/Provider-Gate**: Wiederverwendbare Schalter für alle Straßenprodukte und Warnarten im Providerbereich und im DWD-Detailmodul; zentrale Persistenz, Reload, Migration, Hauptschalter- und Netzfreigaben, mobile und Desktopansicht. Bei ausgeschaltetem Produkt keine neuen DWD-Abrufe.
5. **WSP-UI/Host-Gate**: Standort/Umkreis, Warnartwahl, vier Opt-ins und detaillierte persönliche Hinweise, datenschutzgerechte Persistenz, aufgelöste Warnzellen-/Stations-/Straßenpunktlage; Desktop/iPad/Android und HA DEV.
6. **Prüfungen**: A/B-Schalter-Parität, Wiederanlauf, Radiusgrenzen, Geo-Ausnahmeflächen, Warnung innerhalb/außerhalb, Nutzer deaktiviert, Datenalt/Netzausfall/Nulltreffer, Warnung vs Vorhersage, Rechte- und Zeitkennzeichen, DWD-/OPERA-Latenzbestandsschutz, Consumer-Regression, rollbackfähige kleine Commits.
7. Keine automatische Runtime-, Verbraucher- oder Veröffentlichungsgenehmigung durch diese Dokumentation.

## 6. Status und Nächster Schritt

**Festgelegt:** Verkehrsoptionen als eigene Gruppe; dort und im DWD-Modul einzeln wählbar mit einheitlicher Konfiguration; WSP Standort-/Radius- und Warnartfilter. Diese Festlegung ist keine neue Lizenzänderung oder zweite DWD-Implementierung.

**Nicht implementiert:** UI-Schalter, Kern, neue HA-Entitäten, Pushbenachrichtigungen oder Radiusfilter. Erst bestehende Branchbaselines sowie aktuellen `STATUS.md` / Recovery-Gates prüfen und danach streng getrennt realisieren.
