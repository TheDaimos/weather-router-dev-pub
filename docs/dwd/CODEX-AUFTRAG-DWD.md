# Codex-Auftrag: DWD-Kern für WeatherRouter (wiederverwendbar)

Auftraggeber: **Christian Köhler**. Erstellt am 12.12.2026 von Claude.
Repo: `TheDaimos/weather-router-dev-pub` · Branch: `feature/dwd-core` (ab `main`, 1.0.0)

Dieser Auftrag ist **dauerhaft**. Er besteht aus einem festen Rahmen (Teil A) und Phasen (Teil B).
Für jede neue Runde gibt Christian nur die Phase an, z. B. „Arbeite Phase 2a.1 ab“ oder „Setze fort“.
Der aktuelle Stand steht immer in [`STATUS.md`](STATUS.md). Zuerst lesen, zuletzt aktualisieren.

---

## Teil A – Fester Rahmen (gilt für jede Phase)

### A1. Ziel

Ein DWD-Kern, der **eine** Datenbasis für drei Nutzer liefert:

| Nutzer | Rolle | Wie |
|---|---|---|
| **WeatherRouter** | Eigentümer der Schnittstelle | Erweiterung des vorhandenen Providers `providers/dwd.py`. WeatherRouter bleibt allein zuständig für Quelle, Abdeckung, Aktualität und Fallback. |
| **GewitterRadar** | Nutznießer, bestimmt die **Abfragefälle** | Fragt nur WeatherRouter über den Consumer-Vertrag. Kein eigener DWD-Code in GewitterRadar. |
| **Weather Station Premium** | Eigenständiger Nutzer, einfachster Fall (Punkt) | Übernimmt den Kern als Kopie eines **getaggten** Stands dieses Repos. Keine Abhängigkeit von WeatherRouter zur Laufzeit. |

Fachlicher Umfang: amtliche Warnungen (Nebel, Glätte, Glatteis, Frost, Schnee, Gewitter …), Straßenverhältnisse (SWSMOS), offiziell gemessene Stationsdaten (CDC, inkl. 5 cm über Boden, Erdboden, Schneehöhe), Vorhersage (MOSMIX). Gebiete von Punkt über Landkreis, Region und Bundesland bis Deutschland.

### A2. Verbindliche Regeln

1. **Nur auf `feature/dwd-core` arbeiten.** Kein Commit auf `main`, kein Force-Push, kein Tag, kein Release, kein PR ohne Christians ausdrückliche Bestätigung.
2. **Kein Python-Code außerhalb des Kernordners ändern**, solange die Phase es nicht ausdrücklich erlaubt. Bestehende Provider, Verträge und Tests bleiben unberührt.
3. **Tests nie abschwächen.** Eine bestehende Prüfung zu ändern braucht Christians Freigabe.
4. **Vertragsänderungen** (neue öffentliche Capability, neue Gebietsart, geänderte Felder) nur als **Vorschlag**. Umsetzung erst nach Freigabe nach dem Breaking-Change-Gate.
5. **Keine privaten Daten:** keine echten Standorte, Adressen, Entity-IDs, Tokens. Öffentliche Fixtures nur künstlich oder aus öffentlichen DWD-Daten ohne Personen- oder Standortbezug. Echte Abrufe und Diagnosen mit Standortbezug gehören ausschließlich in das private `TheDaimos/Project-Log-And-Export` (`exports/weather-router/…`, Exportstandard V1). Dorthin wird nur nach Christians Bestätigung geschrieben.
6. **Keine fremden Bilder oder Marken.** Keine DWD-Logos.
7. **Christian Köhler steht als Autor immer zuerst.** Produktnamen exakt: „WeatherRouter“, „GewitterRadar“, „Weather Station Premium“.
8. **Keine erfundenen Ergebnisse.** Fehlenden Zugriff, nicht geprüfte Punkte und Annahmen ausdrücklich benennen.
9. **Stopp-Punkte einhalten:** An jedem „STOPP“ committen, pushen, `STATUS.md` aktualisieren und auf Christians Okay warten.
10. Commits mit `[skip ci]`, solange nur Dokumente geändert werden. Codecommits lösen `public-ci` aus. Sie müssen lokal grün sein, bevor sie gepusht werden.

### A3. Architektur-Leitplanken

- **Kernordner:** `custom_components/weather_router/dwd_core/` (Name in Phase 2a.1 bestätigen oder begründet ändern).
- **Keine Home-Assistant-Imports im Kern.** HTTP-Zugriff wird hineingereicht (Session/Fetcher-Interface). Damit lässt sich der Kern in WSP kopieren.
- **Keine eigenen Timer, Poller oder globalen Caches im Kern.** Zeitsteuerung, Cache und Lebenszyklus gehören dem Host: WeatherRouter bzw. WSP. Der Kern bietet reine Funktionen: holen → entschlüsseln → normalisieren → filtern.
- **Bundesweit einmal laden, lokal filtern:** CAP-Warnungen, SWSMOS und MOSMIX sind bundesweite Pakete. Stationsmesswerte nur für Stationen im Gebiet.
- **Ausgabe im WeatherRouter-Format:**
  - Datenart `observation` / `model` / `warning`
  - Warnungen nach `contracts/consumer_v1/hazard-event-types.v1.json`
  - Datenzeit, Abdeckungsstatus
  - Quellenvermerk an jedem Element
- **Netzziele** meldet der Kern wie `network_targets` der bestehenden Provider (Host, Zweck, Pflicht/optional).
- **Lizenz DWD (CC BY 4.0):** „Quelle: Deutscher Wetterdienst“ für unveränderte Daten, „Datenbasis: Deutscher Wetterdienst, eigene Bearbeitung“ für Abgeleitetes. Für Glättemeldeanlagen (BUFR) gilt zusätzlich der Vermerk zu BMVBS und Straßenbauverwaltungen der Länder. Amtliche Warnungen immer unverändert im Originaltext.
- **Evidenzgrenze:** kein „Glatteis“ oder „Blitzeis“ als Tatsache allein aus Luft-, Boden- oder Modellwerten.

### A4. Pflichtlektüre (nur lesend)

| Quelle | Was |
|---|---|
| dieses Repo | `README.md`, `docs/CONSUMER_API_V1.md` (v. a. §5 Capabilities, §7 Resolve, §8 Räumlicher Kontext, §9 Zeitkontext, §11 Event-Filter, §13 `hazard_feed`), `contracts/consumer_v1/*`, `custom_components/weather_router/providers/dwd.py`, `providers/hazard_common.py`, `consumer_api.py`, `consumer_capability_map.json` |
| `TheDaimos/gewitterradar` Branch `deploy/dev` | `custom_components/gewitterradar/frontend/modules/weather/consumer-client.js` (Discovery, Kontexte, `weather.warning.official`), Warnungsdarstellung im Frontend. **Daraus die Abfragefälle ableiten.** |
| `TheDaimos/EcoWitt_WS90_WeatherStation_Pub` Branch `review/v3.8-dwd-konzept` | `docs/dwd/KONZEPT-V3.8.md`, `docs/dwd/ENTSCHEIDUNGEN-V3.8.md`, `docs/dwd/LIVE-CHECK-2026-12-12.json`, `docs/dwd/PRUEFBERICHT-PHASE1.md` (Quellen, URLs, Lizenzprüfung, Live-Belege) |

Private Repos (`weather-router-dev`, `Project-Log-And-Export`) nur, wenn Zugriff besteht. Sonst den fehlenden Zugriff benennen.

---

## Teil B – Phasen

| Phase | Inhalt | Ende |
|---|---|---|
| **2a.1** | Schnittstellenpapier | **STOPP** – Christian gibt frei |
| **2a.2** | Kern: CAP-Warnungen + Gebietsfilter | **STOPP** |
| **2a.3** | Kern: SWSMOS, Stationswerte (CDC), MOSMIX | **STOPP** |
| 2b | WeatherRouter-Provider-Erweiterung + neue Capabilities | erst nach Vertragsfreigabe; eigener Auftragsteil folgt |
| 2c | WSP-Einbindung (Pop-up, Kachel, Ansicht) im WSP-Repo auf `develop/v3.8` | eigener Auftrag im WSP-Repo |
| 2d | GewitterRadar-Darstellung über WeatherRouter | eigener Auftrag im GR-Repo |

### Phase 2a.1 – Schnittstellenpapier (aktiv)

Datei: `docs/dwd/SCHNITTSTELLE-DWD-KERN.md`. Inhalt:

1. **Abfragefälle aus GewitterRadar:**
   - Was wird gefragt (Nebel, Glätte, Glatteis, Blitzeis, Frost, Schnee, Gewitter, Straßenzustand, Fahrbahntemperatur …)?
   - Für welches Gebiet (Kartenausschnitt, Punkt, Landkreis, Region, Bundesland, Deutschland)?
   - In welchem Zeitbezug (aktuell, gültig ab/bis, Vorhersagezeitpunkt, Zeitleiste)?
   - Jeder Fall wird mit Belegstelle aus dem GR-Code oder als „neu gewünscht“ gekennzeichnet.
2. **Abbildung auf den bestehenden WeatherRouter-Vertrag:** welche Fälle `weather.warning.official` mit `point`/`bbox`/`global` und Event-Filter schon heute abdeckt.
3. **Lücken und Vertragsvorschläge, getrennt markiert:**
   - neue Gebietsart (Landkreis/Region/Bundesland über Warnzellen bzw. Ländergrenzen)
   - neue Capabilities (Namensvorschläge im Schema `weather.<bereich>.<…>`)
   - neue oder präzisierte Gefahrenarten
   - Für jeden Vorschlag: Auswirkung auf GewitterRadar und Aurora sowie ein Migrationsweg.
4. **Kern-API:**
   - Funktionen mit Signaturen und Fehlerklassen
   - Fetcher-Interface
   - Gebietsobjekt
   - Ausgabeobjekte je Datenart (Felder, Einheiten, Zeitzone, Quellenvermerk, Abdeckungsstatus)
   - Grenzen (Bytes, Zeit, Anzahl)
5. **Host-Verantwortung:** was WeatherRouter bzw. WSP für Takt, Cache, Lebenszyklus, Opt-in und Netzziele übernehmen. Dazu der Punktfall für WSP.
6. **Teststrategie:**
   - Fixtures (künstlich/öffentlich), deterministische Tests ohne Netz
   - getrennter, optionaler Live-Smoke
   - Wohin echte Exporte gehen
7. **Offene Fragen an Christian**, nummeriert.

**STOPP:** Commit + Push auf `feature/dwd-core`, `STATUS.md` aktualisieren, kurze Zusammenfassung an Christian. Nicht weiterbauen.

### Phase 2a.2 – CAP-Warnungen (erst nach Freigabe von 2a.1)

- Die Warnungslogik aus `providers/dwd.py` (CAP `COMMUNEUNION_CELLS_STAT`, `EXCLUDE_POLYGON`, Nulltreffer ≠ Abdeckung) in den Kern überführen. Der bestehende Provider bleibt in dieser Phase **unverändert**, der Kern läuft daneben.
- Gebietsfilter nach freigegebenem Papier umsetzen.
- Tests mit Fixtures, darunter heute fehlende Warnarten synthetisch.
- **Vergleichstest:** Kern und bestehender Provider liefern für dieselben Fixtures dieselben Ereignisse.
- **STOPP.**

### Phase 2a.3 – SWSMOS, CDC, MOSMIX (erst nach Freigabe von 2a.2)

- SWSMOS: Straßenpunkte, Fahrbahnzustand und -temperatur, Datenart `model`.
- CDC: 10-Minuten-, Stunden- und Tageswerte der Stationen im Gebiet, Fehlwerte, Einheiten. Datenart `observation`, mit ehrlichem Alter (Erdboden/Schnee: Stand Vortag).
- MOSMIX: Stationsvorhersage im Gebiet, Kelvin→°C.
- BUFR-Glättemeldeanlagen **nicht** umsetzen. Nur den Stand der Dekodierung dokumentieren.
- **STOPP.**

---

## Teil C – Wiederaufnahme nach Abbruch

Bei Kapazitätsende, Absturz oder neuer Sitzung:
1. `git fetch` und `feature/dwd-core` auschecken.
2. [`STATUS.md`](STATUS.md) lesen: Phase, letzter Commit, erledigt, offen, nächster Schritt.
3. Exakt dort weitermachen. Nichts wiederholen, was laut STATUS mit Beleg erledigt ist.
4. **Vor jedem Abbruch, auch einem absehbaren:** Zwischenstand committen und pushen und `STATUS.md` aktualisieren, mit Phase, Stand, offenen Punkten und dem nächsten konkreten Schritt.

## Teil D – Abschlussbericht je Phase

Jede Phase endet mit einem Eintrag in `STATUS.md`:
- Phase, Branch, Commit(s)
- erledigt, jeweils mit Beleg (Datei, Test, Befehl, Ergebnis)
- nicht erledigt oder bewusst ausgelassen, mit Grund
- offene Fragen an Christian
- verwendete Tool- und Python-Versionen, Testbefehle und Ergebnisse (Anzahl bestanden/fehlgeschlagen)
