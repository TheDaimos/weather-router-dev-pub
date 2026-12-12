# DWD-Kern – Prüfbericht und Analyseübergabe 2a.1

**Christian Köhler – ursprünglicher Schöpfer und Projektgründer.**

Stand: 12.12.2026. Nur Schnittstellenpapier, keine Implementierung/Freigabe des
Kerns oder Änderung eines bestehenden Vertrags. Branch `feature/dwd-core`.
Eingangscommit: `7bce350e6a4f3d69eaf9e271eaa7305346600503`.

## Lieferung und Quellen

- [Schnittstellenpapier](SCHNITTSTELLE-DWD-KERN.md): belegte GR-Abfragefälle,
  heutiges Vertragsmapping, vier getrennte Änderungsvorschläge, interne API und
  Fetcher, Gebiete/Einheiten/Zeiten/Fehler/Budgets, Hostpflichten, Teststrategie
  und sechs nummerierte Freigabefragen.
- [Status](STATUS.md): Übergabe am STOPP-Punkt mit Arbeitscommit und nächstem
  Schritt. Der spätere Statuscommit referenziert den Papiercommit; keine
  unmögliche Selbstreferenz auf den eigenen Commit-Hash.
- Quellenstände und genaue Module stehen im Papier §1; GR und WSP wurden nur
  gelesen. Private Konfigurationen, Quelltexte und Ortsdiagnosen sind nicht Teil
  der Lieferung. Kein Export nach `Project-Log-And-Export`.

Der vorhandene WR-Checkout war sauber auf `main`; erst nach Fetch wurde der
autorisierte Feature-Branch ausgecheckt. Keine Änderung/kein Commit auf `main`.
Der erste Netzwerkversuch scheiterte an lokaler DNS-Auflösung. Connector-Lesen
funktionierte, danach auch nativer Git-Fetch mit Netzwerkfreigabe. Kein
GitHub-Berechtigungsfehler wurde daraus abgeleitet.

## Tatsächlich ausgeführte QA

Umgebung: Windows PowerShell, Git `2.55.0.windows.5`, Python `3.12.10`.
Die folgenden Ergebnisse sind Dokumentations-/Quellprüfungen, keine neue
DWD-Implementierung, simulierte UI oder echte HA-/Geräteabnahme.

| Prüfung | Befehl / Ergebnis |
|---|---|
| Bestehende Consumer-Routingtests | `python -B -X utf8 -m unittest discover -s tests -p test_consumer_routing_policy.py -v`: **15 bestanden, 0 fehlgeschlagen**. Tests unverändert, darunter deny-only Profile, Providerneutralität und getrennte physikalische Semantik. |
| Dokument-/Quellenprüfung | Python-Block unten: **8 Prüfgruppen bestanden, 0 fehlgeschlagen**; UTF-8/Whitespace, Codefences, relative Links, Pflichtabschnitte, gepinnte Quellen, API-Bestandteile, Vertragsevidenz und Änderungsscope. |
| Patchformat | `git diff --check` sowie nach Staging `git diff --cached --check`: ohne Befund. |
| Bestandsschutz | Diff gegen Eingangscommit ausschließlich drei Markdown-Dateien unter `docs/dwd/`; keine Änderung an Python, Runtime, Assets, Verträgen, Tests, Workflows oder Lizenzen. |
| Private Daten | Neue Dokumente manuell auf echte Standorte, Adressen, Entity-IDs, Credentials und private Anhänge geprüft: keine eingefügt. Verlinkte Projekt-/Commit-IDs sind Quellenreferenzen, keine Standortdaten. |

Reproduzierbare Dokumentationsprüfung, im Repositoryverzeichnis mit Python
ausführen; prüft Arbeitsbaum und spätere Commits gegen denselben Eingangsstand:

```python
from pathlib import Path
import json, os, re, subprocess

base = "7bce350e6a4f3d69eaf9e271eaa7305346600503"
root = Path.cwd()
paper = root / "docs/dwd/SCHNITTSTELLE-DWD-KERN.md"
files = [paper, root / "docs/dwd/PRUEFBERICHT-2a.1.md", root / "docs/dwd/STATUS.md"]
texts = [p.read_bytes().decode("utf-8-sig") for p in files]
checks = []
checks.append(all("\ufffd" not in t and all(s == s.rstrip() for s in t.splitlines()) for t in texts))
checks.append(all(sum(s.startswith("```") for s in t.splitlines()) % 2 == 0 for t in texts))
links = [(p.parent / u.split("#")[0]).resolve() for p,t in zip(files,texts)
         for u in re.findall(r"\]\(([^)]+)\)", t)
         if not re.match(r"[a-z]+://", u) and not u.startswith("#")]
checks.append(all(p.is_file() for p in links))
checks.append(all(f"## {n}. " in texts[0] for n in range(1,9)))
sources = [(root, base), (Path("C:/Git/gewitterradar"), "5798b534dd35f69fc0ba2bf7d8a0d5f0df6b4897"),
           (Path(os.environ["DWD_WSP_REFERENCE"]),
            "1e2a2600949aa698a09d5c29f200cbfd71b52533")]
checks.append(all(subprocess.run(["git", "cat-file", "-e", sha + "^{commit}"], cwd=p).returncode == 0
                  and sha in texts[0] for p,sha in sources))
checks.append(all(s in texts[0] for s in ("Fetcher", "FetchResult", "InvalidAreaError", "network_targets",
              "coverage", "observation", "model", "warning", "issued_at", "valid_at", "MiB", "STOPP")))
component = root / "custom_components/weather_router"
request = json.loads((root / "contracts/consumer_v1/resolve.request.schema.json").read_text(encoding="utf-8-sig"))
policy = json.loads((component / "consumer_event_time_policies.v1.json").read_text(encoding="utf-8-sig"))
mapping = json.loads((component / "consumer_capability_map.json").read_text(encoding="utf-8-sig"))
checks.append(request["properties"]["time"]["properties"]["mode"]["const"] == "latest"
              and "weather.warning.official" in policy["public_capabilities"]
              and mapping["public_capabilities"]["weather.warning.official"]["strategy"] == "aggregate")
changed = set(subprocess.check_output(["git", "diff", "--name-only", base], encoding="utf-8").splitlines())
changed.update(subprocess.check_output(["git", "ls-files", "--others", "--exclude-standard"], encoding="utf-8").splitlines())
allowed = {str(p.relative_to(root)).replace("\\", "/") for p in files}
checks.append(changed <= allowed and bool(changed)
              and subprocess.check_output(["git", "branch", "--show-current"], encoding="utf-8").strip() == "feature/dwd-core")
print(f"Dokumentation: {sum(checks)}/{len(checks)} Prüfgruppen bestanden")
assert all(checks), checks
```

`DWD_WSP_REFERENCE` vor dem Lauf auf den lokalen WSP-Referenzcheckout setzen;
den GR-Arbeitspfad gegebenenfalls ebenfalls anpassen. Das sind reine
Quellreferenzen; die Prüfung verändert sie nicht.

## Grenzen und Entscheidungen vor Weiterarbeit

Wesentliche Befunde: Winterwarnungen sind heute grob klassifiziert; GR hat einen
generischen Warnfeed-/Diagnoseweg, keinen hier nachgewiesenen vollständigen
DWD-Originalrenderer. Runtime-Ereigniszeitfenster sind weiter als das vorhandene
`latest`-JSON-Schema; diese Abweichung wird nur dokumentiert. Originaltexte,
Rechte, Höhen und Coverage brauchen eine bewusst getrennte Projektion.
Nationales MOSMIX ist beschlossen, aber der große Gesamtdownload noch nicht
vollständig dekodiert/geprüft; Budget und konkrete Variante bleiben offen.

Keine bestehenden Tests abgeschwächt. Kein DWD-Live-Smoke, kein Kern-Code,
kein vollständiger public-ci-Lauf, kein Browser, keine Installation und keine
HA-/Companion-Abnahme in dieser Dokumentationsphase. Aurora-Quellcode wurde nicht
auditiert; die Migrationsfolgen sind Vorschläge, keine getestete Kompatibilitätszusage.
Frühere WSP-Rechercheprüfungen wurden gelesen und nicht als neue Ergebnisse gezählt.

Keine installierbare Version, ZIP, private PKG oder Standalone-Demo erzeugt: Es
gibt keine Runtimeänderung. Installation ist nicht erforderlich. Alle späteren
Produkt-/Vertragslieferungen benötigen ihre eigenen Prüfungen und Artefakte.

## Synchronisation und STOPP

Dokumentcommits enthalten `[skip ci]` gemäß Auftrag A2.10. Nur
`feature/dwd-core` wird ohne Force-Push aktualisiert. Danach tatsächlichen
Remote-HEAD erneut fetchen/lesen, mit lokalem HEAD vergleichen und den
vollständigen Änderungsumfang gegen den Eingangscommit prüfen. Endgültige
Commit- und SHA-256-Nachweise werden im abschließenden Chat verlinkt; kein
Selbsthash dieses Berichts. Keine Veröffentlichung auf main, kein Tag/Release/PR.

Nach erfolgreichem Push **STOPP**: Christian prüft die sechs Fragen im Papier.
Erst nach seinem Okay Phase 2a.2 beginnen. Vertragsvorschläge V01–V04 bleiben
auch durch eine bloße Fortsetzungsfreigabe unimplementiert bis zum eigenen Gate.
