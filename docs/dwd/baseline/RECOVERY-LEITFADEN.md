# WeatherRouter – eigenständiger Recovery-Leitfaden

**Christian Köhler – ursprünglicher Schöpfer und Projektgründer.**

Stand: 13.12.2026, WR-DWD-RECOVERY-GATE-01/Stufe 1. Dieser Leitfaden ist ohne
Claude/Codex benutzbar. Er installiert nichts auf Home Assistant. Ausführung
auf neuen lokalen Zielverzeichnissen, anschließend Betreiberprüfung auf DEV
VM109 nach gesonderter Freigabe. PROD VM101 bleibt unangetastet.

## 1. Identitäten und Sicherungen

Vollständige Referenzen: [REFERENCES.json](REFERENCES.json). Arbeitsbasis
`TheDaimos/weather-router-dev-pub`, `feature/dwd-baseline-repair` ab
`4cd553e0140fe61e32a18b1802db6d46ce06f2ce`, Tree
`41d6339c0e96699eb547cc1458bea6464538b3b2`. Das ist WeatherRouter 1.0.3,
Loader `1.0-loader-333`, 451 Quelldateien und 183 Runtime-Komponentenblobs.
Öffentlicher FINAL-Quellcommit `0cc6974341ca27d3fc59da145a9508e4af505855`
besitzt dieselben 183 Komponentenblobs. Private Referenzen werden nicht kopiert.

Rückfall: `TheDaimos/weather-router-pub`, Tag `v1.0.2` →
`11ef4633f02b77198f0c065cdba09cb76c72b943`, Tree
`8ae094c80724937ff5c1d893d2b04e70a7c0a655`, 209 Quelldateien und 181
Runtime-Komponentenblobs. Diese Version hat noch keine neue Moon Engine.

Alle Dateipfade, Längen und SHA-256 stehen in [ARTIFACTS.json](ARTIFACTS.json).
Sicherungen liegen außerhalb beider Worktrees; zusätzlich wird eine beständige
Kopie unter `C:\Git\Recovery\WR-DWD-BASELINE-01\2026-12-13` abgelegt.
Es handelt sich um getrennte Verzeichnisse auf demselben Rechner, nicht um
einen nachgewiesenen externen/off-device Sicherungsort. Christian kann diesen
gesamten Sicherungsordner auf ein eigenes Sicherungsmedium kopieren und dort
die Hashes erneut prüfen. Keine Zugangsdaten/Standortdiagnosen enthalten.

Je Version:

- `source.bundle`: Git-Historie und explizite geschützte Referenz.
- `source.zip`: alle originalen Git-Blobs (einschließlich LFS-Zeiger).
- `lfs.zip`: separat anhand ihrer SHA-256-OIDs geprüfte LFS-Inhalte; 38 bei 1.0.3,
  keine bei 1.0.2. Ohne diese Datei wäre der wissenschaftliche Fixturebestand
  aus einem Git-Bundle allein nicht unabhängig wiederherstellbar.
- `inventory.json`: Commit/Tree/Blob-/SHA-256- und LFS-Identitäten.
- `restore-result.json`: tatsächlich ausgeführte Quell-Restoreprüfung.

Zusätzlich: gesichertes originales 1.0.3-CI-Artefakt und enthaltenes
`WeatherRouter-1.0.3-FINAL.zip`, Hash
`9d9482a741bc85e2ca008c0855321334fa27b8618b8a05dde2625e57afc69042`.
Alle 183 Runtime-Blobs darin wurden geprüft. Für 1.0.2 hatte der Release keine
separaten Assets, die abgefragte alte CI keine verfügbaren Artefakte. Deshalb
liegt ein ausdrücklich **neu rekonstruiertes**
`WeatherRouter-1.0.2-RECOVERY-reconstructed.zip` aus den exakten Tag-Blobs bei.
Es ist kein behauptetes originales historisches Installations-ZIP.

## 2. Integrität zuerst

PowerShell 7, Git und Python 3.12 verwenden. Vor jedem Entpacken Datei-SHA-256
mit `ARTIFACTS.json`/`inventory.json` vergleichen:

```powershell
Get-FileHash -Algorithm SHA256 'C:\Git\Recovery\WR-DWD-BASELINE-01\2026-12-13\recovery103-complete\source.bundle'
git bundle verify 'C:\Git\Recovery\WR-DWD-BASELINE-01\2026-12-13\recovery103-complete\source.bundle'
```

`bundle verify` braucht ein Git-Repository als Arbeitsverzeichnis. Bei einer
vollständigen Sicherung meldet es keine extern benötigten Voraussetzungskommitte.
Die Sicherung ist kein inkrementelles Bundle. Hashabweichung, fehlendes Archiv
oder beschädigte CRC → STOPP; keine Wiederherstellung auf einem HA-System.

## 3. Getrennte Wiederherstellung aus Bundle und ZIP

Der mitgelieferte Standardbibliothekshelfer
`scripts/dwd_baseline/recovery.py` erzeugt ausschließlich **neue** Zielordner und
prüft alle Artefakthashes, Git-Tree-/Dateiidentitäten, ZIP-CRC und LFS-OIDs.
Er löscht oder überschreibt keine alten Restoreziele. Er ist auch im gesonderten
`recovery-tools-v2.zip` gesichert. Eine neue Endung je Durchlauf wählen:

```powershell
python -B scripts/dwd_baseline/recovery.py --restore-only --suffix=-operator1 --output C:/Git/Recovery/WR-DWD-BASELINE-01/2026-12-13/recovery103-complete
python -B scripts/dwd_baseline/recovery.py --restore-only --suffix=-operator1 --output C:/Git/Recovery/WR-DWD-BASELINE-01/2026-12-13/recovery102-complete
```

Ergebnis sind unabhängig `restore-git-operator1`, `restore-zip-operator1` und
`restore-lfs-operator1`. Der ZIP-Weg ist ein Quellbaum, kein Git-Repository;
Commit-/Treezuordnung stammen aus dem geprüften Inventar. Sein Inhalt wurde
zusätzlich gegen die Git-Blob-IDs geprüft. Git-/ZIP-Bäume enthalten nach der
Prüfung die verifizierten echten LFS-Inhalte.

Manueller Bundleweg für 1.0.3, ebenfalls nur in einem neuen Verzeichnis:

```powershell
git init C:/Git/Recovery/WR103-manual-new
git -C C:/Git/Recovery/WR103-manual-new fetch C:/Git/Recovery/WR-DWD-BASELINE-01/2026-12-13/recovery103-complete/source.bundle refs/remotes/origin/feature/wr103-release-check
git -C C:/Git/Recovery/WR103-manual-new -c core.autocrlf=false -c filter.lfs.process= -c filter.lfs.smudge= -c filter.lfs.required=false checkout --detach 4cd553e0140fe61e32a18b1802db6d46ce06f2ce
git -C C:/Git/Recovery/WR103-manual-new fsck --full
git -C C:/Git/Recovery/WR103-manual-new rev-parse HEAD
git -C C:/Git/Recovery/WR103-manual-new rev-parse 'HEAD^{tree}'
```

Das Bundle enthält eine Remote-Referenz, daher explizit `fetch`, nicht allein
auf den automatischen HEAD eines Klons vertrauen. Externe LFS-Filter bleiben
beim Checkout aus; danach mit dem Helfer oder nach OID-Prüfung die separaten
LFS-Daten bereitstellen. Die ersten Probeversuche ohne expliziten Ref-Fetch
bzw. mit externem LFS-Smudge scheiterten; nichts wurde dabei auf einem
geschützten Branch zurückgesetzt. Der oben beschriebene geprüfte Weg korrigiert
beide Voraussetzungen.

Manuell für 1.0.2 entsprechend die Bundle-Referenz `refs/tags/v1.0.2` und Commit
`11ef4633f02b77198f0c065cdba09cb76c72b943` verwenden. Bestehende Remote-Tags
werden weder neu erstellt noch verändert.

## 4. Prüfungsumgebung und Regression wiederherstellen

`environment-windows-py312.txt` und `wheelhouse/` sichern die tatsächlich
benutzten neun Pythonpakete. Dieser Satz wurde in einem zweiten neuen venv
**ohne Netz** installiert und gegen den getrennten ZIP-Restore geprüft:

```powershell
python -m venv C:/Git/Recovery/wr-stage1-env-new
C:/Git/Recovery/wr-stage1-env-new/Scripts/python.exe -m pip install --no-index --only-binary=:all: --find-links C:/Git/Recovery/WR-DWD-BASELINE-01/2026-12-13/wheelhouse -r C:/Git/Recovery/WR-DWD-BASELINE-01/2026-12-13/environment-windows-py312.txt
```

Die Wheels sind für Windows x64/Python 3.12, keine Behauptung plattformneutraler
Binärpakete. Linux/Python 3.13 wird in der öffentlichen CI mit den vorhandenen
Mond-Pins geprüft. Python-/Git-/Node-Installationsprogramme selbst sind nicht
Teil dieses Backups. Dies ist die Standalone-Testumgebung, kein vollständiger
Home-Assistant-/GDAL-/Betriebssystem-Restore.

Im wiederhergestellten 1.0.3-Quellbaum:

```powershell
C:/Git/Recovery/wr-stage1-env-new/Scripts/python.exe -B -X utf8 -m unittest discover -s tests -p 'test_*.py' -v
python tests/wr_public_distribution_guard.py
python scripts/verify_m2_structure.py
node tests/test_git_export_frontend.cjs
```

Die historische Suite muss **1.126 Tests: 1.019 bestanden, 99 Fehlschläge und
8 Fehler** reproduzieren; die genauen 107 Identitäten stehen in der
Klassifikation. Sie wird durch Wiederherstellung nicht grün. Struktur-/Node-
Fehler sind ebenfalls bekannte Baselinebefunde. Neue zusätzliche Fehler → STOPP.
Im 1.0.2-Restore bestanden die vorhandenen sechs OPERA-Tests; es gibt dort keine
1.0.3-Mondtests. Die wiederhergestellte 1.0.2-Version nicht als neue Vollabnahme
von GR/HA oder als Rückfall mit Moon-Engine-Unterstützung ausgeben.

## 5. Einzelnes Modul und Entwicklungscommit kontrolliert zurücknehmen

Nur auf einem **neuen Recovery-/Reviewbranch**, mit sauberem Arbeitsbaum und
Betreiberentscheidung; niemals auf main oder einem geschützten Branch.
Beispiel für einen verdächtigen Provider im neuen lokalen 1.0.3-Restore:

```powershell
git switch -c recovery/module-review
git diff --exit-code
git diff --cached --exit-code
git restore --source=4cd553e0140fe61e32a18b1802db6d46ce06f2ce -- custom_components/weather_router/providers/dwd.py
git diff -- custom_components/weather_router/providers/dwd.py
```

Änderung nur nach konkreter Diff-/Regressionprüfung committen. Eine spätere
einzelne genehmigte Entwicklungsänderung kann in einem solchen neuen Reviewbranch
mit `git revert --no-commit <genau-geprüfter-Entwicklungscommit>` als sichtbarer
Gegenpatch vorbereitet werden; Konflikte nicht durch pauschales Überschreiben
auflösen. Dieser Auftrag führt keinen solchen Revert aus. Keine `reset --hard`,
`clean`, Force-Pushes oder Tag-Neuschreibungen. Vollständige Rückkehr bedeutet
einen **neuen** Restore auf dem geprüften Commit, kein Zurücksetzen des
bestehenden Entwicklungsbranches.

## 6. Installation/DRA und HA-Daten: Betreiberverfahren, nicht ausgeführt

Vor jeder Installation auf DEV VM109 vollständiges privates HA-Backup inklusive
Config Entries, Optionen, Provider-/Consumerfreigaben, Cache/Ringpuffer,
lokalen Extensions und DRA-Konfiguration sichern; Zugangsdaten/Standorte bleiben
privat. Kompatible HA-/Python-Version und die Anforderungen des Zielmanifests
prüfen. Keine irreversible Formatmigration ohne gesondertes Rückfallverfahren.

Den letzten installierten Stand und sein wirkliches Paket inventarisieren.
Wiederherstellungs-ZIP CRC/Hash und innere Pfade prüfen. Integration über den
etablierten Installationsweg auf DEV vollständig ersetzen; alte zusätzliche
Dateien nicht versehentlich als Mischversion stehen lassen. Vor einem Rückfall
auf 1.0.2 besonders die zusätzlichen 1.0.3-Monddateien und Abhängigkeiten prüfen.
Private Config Entries nicht öffentlich exportieren oder blind per Hand editieren.

DRA V1/V2: nur den bestehenden freigegebenen Kanal-/Paketweg verwenden, exakt
gesichertes Paket/Version/Hash auswählen, keine veralteten Kanalmetadaten
überschreiben, keine neue Produktversion vortäuschen. Installation/Neustart
und gemeldete Runtime-/Loader-/Frontendversion kontrollieren; persistierte
Betreiberentscheidungen, OPERA 1650/1651/3600, Extensions, Routing/Quellen,
Cache-first und GR-/Aurora-Verhalten testen. Bei Fehler keine PROD-Installation;
isolierten letzten nachweislich funktionierenden Stand für Christian vorbereiten.

**Nicht ausgeführt:** Zugriff auf HA DEV/PROD, echte Config-Entry-/Cache-/Extension-
Sicherung, DRA-Transfer, Serverneustart, HA-/Companion-/Browserabnahme oder
echter Laufzeit-Rollback. Hier nachgewiesen sind Quellen, Pakete, lokale
Offline-Funktionen und reproduzierbare historische Tests. Ein Quell-Restore
beweist keine erfolgreiche HA-Wiederherstellung.

## 7. Notfall und Übergabe

Neue Regression, beschädigter Bestand oder unerwartete Vertragsänderung →
sofortiger STOPP, Ursache/Quellcommit und betroffene Komponenten sichern,
Christian informieren, Rückfall nur isoliert prüfen. Geschützte Branches nicht
eigenmächtig zurücksetzen. Bestehende private Diagnoseziele nur nach Freigabe
verwenden. Vor größeren späteren Arbeitspaketen neue unabhängige Sicherung und
Restoreprüfung durchführen. Die Abnahmematrix und Grenzen stehen im
[Prüfbericht](PRUEFBERICHT-STUFE1.md).
