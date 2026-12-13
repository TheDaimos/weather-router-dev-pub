# DWD-Kern – Status und Übergabe

Wird von jedem Bearbeiter (Codex, Claude, ChatGPT) **vor einem Abbruch und an jedem Stopp-Punkt** aktualisiert.
Auftrag: [CODEX-AUFTRAG-DWD.md](CODEX-AUFTRAG-DWD.md)

## Aktuell

| Feld | Wert |
|---|---|
| Aktive Phase | **2a.2 – Kern: CAP-Warnungen + Gebietsfilter (freigegeben 13.12.2026)** |
| Branch | `feature/dwd-core` |
| Basis | `main` @ d98a6c1 (WeatherRouter 1.0.0) |
| Letzter Arbeitscommit | `5449b1101886f3c38a865fa5fee70bae65610fe6` – Schnittstellenpapier und Prüfbericht; dieser Status wird separat committed |
| Zustand | 2a.1 abgenommen; Christians Entscheidungen siehe Verlauf „Freigabe 2a.1“ |
| Nächster Schritt | Phase 2a.2 gemäß Auftrag Teil B und Freigabe unten umsetzen, danach STOPP |
| Wartet auf Christian | nein |

## Verlauf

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
