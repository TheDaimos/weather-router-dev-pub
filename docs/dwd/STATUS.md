# DWD-Kern – Status und Übergabe

Wird von jedem Bearbeiter (Codex, Claude, ChatGPT) **vor einem Abbruch und an jedem Stopp-Punkt** aktualisiert.
Auftrag: [CODEX-AUFTRAG-DWD.md](CODEX-AUFTRAG-DWD.md)

## Aktuell

| Feld | Wert |
|---|---|
| Aktive Phase | 2a.1 – Schnittstellenpapier |
| Branch | `feature/dwd-core` |
| Basis | `main` @ d98a6c1 (WeatherRouter 1.0.0) |
| Letzter Arbeitscommit | – |
| Zustand | Auftrag angelegt, noch nicht begonnen |
| Nächster Schritt | Pflichtlektüre (Teil A4), dann `docs/dwd/SCHNITTSTELLE-DWD-KERN.md` erstellen |
| Wartet auf Christian | nein |

## Verlauf

### 12.12.2026 – Auftrag angelegt (Claude)
- Auftrag und Status angelegt. Entscheidungen von Christian siehe WSP-Repo, Branch `review/v3.8-dwd-konzept`, `docs/dwd/ENTSCHEIDUNGEN-V3.8.md`.
- Befund: `providers/dwd.py` auf `main` ist identisch mit dem privaten `weather-router-dev` `deploy/dev` (0.10.330).
