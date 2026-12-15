# DWD-Kern – Status und Übergabe

Wird von jedem Bearbeiter (Codex, Claude, ChatGPT) **vor einem Abbruch und an jedem Stopp-Punkt** aktualisiert.
Auftrag: [CODEX-AUFTRAG-DWD.md](CODEX-AUFTRAG-DWD.md)

## Aktuell

| Feld | Wert |
|---|---|
| Aktive Phase | **2a.2 – freigegeben; Vorprüfung am bestehenden Gesamttestgate blockiert, nicht abgeschlossen** |
| Branch | `feature/dwd-core` |
| Basis | `main` @ d98a6c1 (WeatherRouter 1.0.0) |
| Letzter Arbeitscommit | `b0be0d6e1948305f43fef385ed1f92488811b4f5` – Baseline-Blockerbericht und 107 Testbefunde; dieser Status separat committed |
| Zustand | Unveränderter Eingang: 1.108 Tests, 99 Fehlschläge, 8 Fehler; kein Kerncode angelegt/importiert/registriert |
| Nächster Schritt | Gesonderten Baseline-Reparaturauftrag freigeben oder grüne korrigierte Basis bereitstellen; anschließend volle Suite erneut, dann 2a.2 fortsetzen |
| Wartet auf Christian | **ja – Entscheidung zur bereits roten Baseline; 2a.2-Freigabe bleibt erhalten** |

## Verlauf

### 15.12.2026 – Architekturpräferenz des Betreibers (WR zuerst)

Christian bestätigt: DWD-Entwicklung und Datenbeschaffung möglichst vollständig in WeatherRouter belassen, um bei DWD-Änderungen nur ein Produkt pflegen zu müssen. Die Entwicklung hat Vorrang; die endgültige WSP-Einbindung wird anhand des tatsächlichen Funktionsumfangs später entschieden.

- Bevorzugt eine zentrale DWD-Implementierung in WR, einschließlich Parsern, Cache, Qualitätsprüfung, Gebietsauflösung und Provenienz. GR und ggf. WSP nutzen freigegebene Consumer-Fähigkeiten; keine parallele WSP-Datenbeschaffung als gegenwärtige Aufgabe.
- WSP bleibt für lokale Sensorik und bisherige AIE ohne WR funktionsfähig. Eine spätere versionierte Kernkopie bleibt als reversible Alternative offen. Den Kern weiterhin modular und hostarm halten.
- Bestehende Schutzregeln, Phasenfreigaben, Baseline-Blocker und Vertragsgates unverändert. Kein neuer Codeauftrag, keine Freigabe zur Baseline-Reparatur oder FINAL-Promotion durch diese Notiz. Die separate WR-1.0.4.x-Finalisierungspriorität bleibt bestehen.
- Vollständige Projektplanung: [MASTER-HANDOFF-DWD.md, §9](https://github.com/TheDaimos/EcoWitt_WS90_WeatherStation_Pub/blob/review/v3.8-dwd-konzept/docs/dwd/MASTER-HANDOFF-DWD.md).

### 13.12.2026 – Vorprüfung 2a.2: bestehendes Testgate blockiert (Codex)

- Eingang `e471ed871125757fa7935b11dc02dfd06962a80d` sauber vom Remote
  `feature/dwd-core` übernommen; Freigabe und Schutzvorgaben zuerst gelesen.
  Vor jeder Produkt-/Teständerung vollständige bestehende Suite ausgeführt.
- **Nicht abgeschlossen:** Der Kern wurde noch nicht implementiert, importiert
  oder registriert; keine neuen Kerntests. Kein Code-Push bei rotem lokalen Gate.
  Der gesonderte Dokumentationscommit ist die vorgeschriebene Übergabe vor
  Unterbrechung, keine Behauptung einer fertigen Phase 2a.2.
- Ergebnis: `python -B -X utf8 -m unittest discover -s tests -p 'test_*.py' -v`
  lieferte **1.108 Tests: 1.001 bestanden, 99 Fehlschläge, 8 Fehler, 0 übersprungen**.
  Strukturierte Wiederholung identisch. Keine fehlenden Python-Pakete unter den
  acht Fehlern; sieben Versions-RegEx-Fehler, ein fehlender Provider-Inventareintrag.
- Weitere vorhandene Gates: Verteilungsschutz bestanden; Strukturprüfung rot
  (`runtime consumer capability map differs from contract draft`); Node-Git-Export
  rot (`206 != 001`). Werkzeugstände: Python 3.12.10, Git 2.55.0.windows.5,
  Node 24.20.0, PowerShell 7.6.9 unter Windows. Keine Abhängigkeiten geändert.
- Belege: [BASELINE-BLOCKER-2a.2.md](BASELINE-BLOCKER-2a.2.md),
  [BASELINE-2a.2.json](BASELINE-2a.2.json) mit allen 107 betroffenen Test-IDs.
  Arbeitscommit `b0be0d6e1948305f43fef385ed1f92488811b4f5` (`[skip ci]`).
- Ursachen: Runtime/Vertragskopie 39/38 Provider, 283/280 interne und 230/227
  öffentliche Fähigkeiten (OPERA); Tests erwarten teilweise alte `0.10.*`-
  Versionsliterale statt vorhandener 1.0-Manifestauswertung; weitere Inventar-,
  Default-/Opt-in-, Zeitsemantik- und Diagnostik-/Exportabweichungen. Nicht blind
  als veraltete Tests abtun; Reparaturumfang im Bericht getrennt beschrieben.
- GitHub-Nachweis: vorhandener [public-ci-Lauf 1411](https://github.com/TheDaimos/weather-router-dev-pub/actions/runs/45457051318)
  der identischen Runtimebasis `d98a6c1dcf722e79a1480336582b6fadd13ac84b` ist
  unter Python 3.12 und 3.13 rot. Tatsächlich gelesener 3.12-Joblog meldet ebenfalls
  1.108/99/8 und dieselben Struktur-/Exportfehler. Kein neuer grüner Featurelauf;
  für Eingangs-Dokumentcommit kein Push-Lauf gefunden (`[skip ci]`).
- Bestandsschutz: Diff zwischen Runtimebasis und Eingang für `custom_components`,
  `contracts`, `tests`, `scripts`, `.github` leer. Auch durch diese Runde keine
  Änderung an diesen Bereichen oder Lizenzen. Neue Belege nur unter `docs/dwd/`;
  JSON-Zahlen/IDs, UTF-8, relative Links, Codefences, Whitespace und geschützte
  Dateiunverändertheit geprüft. Keine privaten Daten, Exporte, Live-/HA-Tests,
  ZIP/Demo oder installierbare Version entstanden.
- Offene Entscheidung: **separater Baseline-Reparaturauftrag** mit ausdrücklicher
  Freigabe betroffener bestehender Tests/Vertragskopien oder Bereitstellung einer
  grünen Basis. Keine Testabschwächung oder Gate-Ausnahme vorgeschlagen. Die sechs
  Entscheidungen der Freigabe unten bleiben verbindlich.
- Übergabe gemäß Teil C: ausschließlich Dokumentcommits mit `[skip ci]` auf
  `feature/dwd-core`; nach Push Remote-HEAD erneut lesen und lokal vergleichen.
  Endgültiger Synchronisationsnachweis im Chat. Kein main-Commit, Merge,
  Force-Push, Tag, Release oder PR. **Wartet auf Christian.**

### 13.12.2026 – Freigabe 2a.1 durch Christian Köhler (eingetragen von Claude)

Antworten auf Schnittstellenpapier §8. Sie gelten verbindlich und gehen bei Widerspruch dem Papier vor.

1. **2a.2 freigegeben.** Kernordner `custom_components/weather_router/dwd_core/`, Trennung aus Legacy-Projektion, unverändertem CAP-Originalbereich und strenger atomarer Übernahme akzeptiert. Bestehender Provider und Consumervertrag bleiben in 2a.2 unverändert.
2. **Gebiete (V01):** als späteren Vertragsentwurf weiterverfolgen. Für **Warnungen** den amtlichen DWD-Warnzellenkatalog (Gemeinde-/Kreiszellen) als Gebietsbasis prüfen. Grenzgeometrien (z. B. BKG, eigene Lizenz/Attribution prüfen) erst für Stationen und Straßenpunkte. Bis zur Freigabe keine Rechteck-Näherung als Landkreis und keine erfundene Coverage.
3. **Winter (V03):** als additive Präzisierung ausarbeiten (Glätte, Glatteis, gefrierender Regen/Blitzeis usw.), **ausschließlich** aus amtlichen DWD-Warncodes; vollständiges Codeverzeichnis prüfen. `snow_ice`/`cold` bleiben als Altprojektion erhalten. Eigene Ableitungen aus Mess- oder Modellwerten bleiben gesperrt. In 2a.2 nur intern (Metadaten + Tests), keine öffentliche Vertragsänderung.
4. **Budgets aus §5.5, 50-km-Suche und max. drei Kandidaten: akzeptiert.** MOSMIX: In 2a.3 beide Varianten messen und belegen: (a) MOSMIX_L-Einzelstationsdatei für den Punktfall (WSP), (b) bundesweites Sammelprodukt für WR-Gebiete. Entscheidung danach; kein stiller Rückfall.
5. **WSP-Opt-in: vier Schalter**, alle vorausgewählt, jeder einzeln abwählbar, jeweils mit „★ empfohlen“: (1) Amtliche Warnungen, (2) Straßenverhältnisse (SWSMOS), (3) Offiziell gemessene Daten (CDC), (4) DWD-Vorhersage (MOSMIX). Abruf erst nach bestätigtem Pop-up (Admin, installationsweit). Gilt für 2c; der Kern liefert je Produkt getrennt schaltbar.
6. **Vertragsgate 2b:** V02/V04 inkl. Zeit-Schema-Abweichung und Original-/Lizenzdurchreichung separat und später. Dieses Okay erteilt keine Vertragsfreigabe.

**Schutz der anderen Integrationen (verbindlich für 2a.2 und folgende Phasen):**
- Unverändert bleiben: alle bestehenden Provider (inkl. `providers/dwd.py`), `consumer_api.py`, `consumer_*.json`, `contracts/**`, Extension-Loader und -Vertrag, Workflows, Lizenzen.
- Nutzer, die nicht brechen dürfen: GewitterRadar (Consumer V1/V2), Aurora, Weather Station Premium (spätere Kopie), private Extensions (`weather_router.extension.v1`), DRA-Auslieferung.
- Der Kern wird in 2a.2 **nirgends registriert oder importiert** (kein Provider-, Registry- oder Manifesteintrag). Er ist nur über eigene Tests erreichbar.
- Vor jedem Code-Push: vollständige bestehende Testsuite lokal unverändert grün **plus** neue Kerntests. Danach muss `public-ci` auf `feature/dwd-core` grün sein. Ergebnis mit Zahlen im Abschlussbericht.
- Keine neuen Laufzeitabhängigkeiten in `manifest.json`; Kern nur mit Standardbibliothek.

### 12.12.2026 – Phase 2a.1: Schnittstellenpapier (Codex)

- Arbeitscommit: `5449b1101886f3c38a865fa5fee70bae65610fe6` auf
  `feature/dwd-core`, Nachricht mit `[skip ci]`; Status separat als Dokumentcommit.
  Eingangsstand: `7bce350e6a4f3d69eaf9e271eaa7305346600503`.
- Erledigt: Pflichtquellen aus Teil A4 gelesen, öffentliche WR-/GR-/WSP-Stände
  gepinnt; [SCHNITTSTELLE-DWD-KERN.md](SCHNITTSTELLE-DWD-KERN.md) mit belegten
  Abfragefällen, Istvertrag, getrennten Vorschlägen V01–V04, Kern-API, Gebieten,
  Ausgabe/Einheiten/Zeiten/Fehlern/Limits, Hostzuständigkeit und Teststrategie.
- Belege und Reproduktion: [PRUEFBERICHT-2a.1.md](PRUEFBERICHT-2a.1.md).
  `python -B -X utf8 -m unittest discover -s tests -p test_consumer_routing_policy.py -v`:
  **15 bestanden, 0 fehlgeschlagen**; Dokumentationsblock im Bericht:
  **8/8 Prüfgruppen bestanden, 0 fehlgeschlagen**; `git diff --check` und
  `git diff --cached --check` ohne Befund. Python `3.12.10`, Git `2.55.0.windows.5`,
  Windows PowerShell. Bestandsschutzdiff für Runtime/Verträge/Tests/Workflows/
  Lizenzen leer; ausschließlich drei Markdown-Dateien unter `docs/dwd/` geändert.
- Befunde: bestehendes `snow_ice` ist grob; Runtime unterstützt bereits beworbene
  Ereigniszeitfenster, während das Request-Schema nur `latest` beschreibt.
  CAP-Original-/Rechte-/Höhenmetadaten werden bisher nicht vollständig garantiert.
  Diese Abweichungen wurden dokumentiert, kein bestehender Vertrag geändert.
- Offen für Christian: sechs nummerierte Fragen in Papier §8, insbesondere
  2a.2-Freigabe/Legacy-Projektion, Gebietsgrenzen, Winterpräzisierung,
  MOSMIX-Sammelvariante/Budgets, MOSMIX-Opt-in und eigenes Vertragsgate vor 2b.
- Bewusst nicht umgesetzt: kein Python/Kernordner angelegt, keine Provider-,
  Consumer-, Test-, Workflow- oder Produktänderung; keine Phase 2a.2 begonnen.
  Kein neuer DWD-Live-Smoke, vollständiger CI-/Browser-/HA-/Companiontest,
  Installations-ZIP oder Demo, da reine Dokumentationsphase. Aurora nicht auditiert;
  Kompatibilitätsfolgen sind Vorschläge. Private Exportablage nicht geöffnet,
  Zugriff dort nicht geprüft, kein Export beauftragt. Privater WR nur lokaler
  lesender Blobvergleich, keine Behauptung über dessen aktuellen Remote-HEAD.
- Synchronisation: Papier- und Statuscommit werden gemeinsam ausschließlich auf
  `feature/dwd-core` gepusht; danach erneut fetchen und lokale/Remote-HEADs sowie
  Dateiumfang vergleichen. Die endgültige Commit-ID und SHA-256-Nachweise stehen
  im abschließenden Chat, nicht als Selbstreferenz in diesem Statuscommit.
  Kein main-Commit, Merge, Force-Push, Tag, Release oder PR.
- **STOPP: Wartet auf Christians Okay.** Keine Vertragsänderungen durch bloße
  Fortsetzung; V01–V04 benötigen ausdrücklich das eigene Gate.

### 12.12.2026 – Auftrag angelegt (Claude)
- Auftrag und Status angelegt. Entscheidungen von Christian siehe WSP-Repo, Branch `review/v3.8-dwd-konzept`, `docs/dwd/ENTSCHEIDUNGEN-V3.8.md`.
- Befund: `providers/dwd.py` auf `main` ist identisch mit dem privaten `weather-router-dev` `deploy/dev` (0.10.330).
