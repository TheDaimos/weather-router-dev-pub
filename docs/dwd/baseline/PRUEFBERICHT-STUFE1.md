# WR-DWD-BASELINE-01 – Prüfbericht und Analyseübergabe Stufe 1

**Christian Köhler – ursprünglicher Schöpfer, Projektgründer und Auftraggeber.**

Stand: 13.12.2026. **Stufe 1 zur Betreiberprüfung; Stufe 2 gesperrt, DWD 2a.2
zurückgestellt.** Keine Runtime-/Vertragsreparatur, kein neuer Provider/Kern,
keine Produktversionsänderung oder Installation.

## Ausgangsbasis und unveränderter Bestand

Eigener Worktree `C:\Git\weather-router-dwd-baseline-repair`, Branch
`feature/dwd-baseline-repair`, exakt ab
`4cd553e0140fe61e32a18b1802db6d46ce06f2ce` (1.0.3, Loader 333).
Das ältere DWD-Konzept ist kein Runtime-Ausgangspunkt dieser Arbeit.
[REFERENCES.json](REFERENCES.json) hält sämtliche vollständigen Referenzen fest.

Gelesen: README, bestehende Workflows, betroffene Runtime-/Testquellen, beide
privaten verpflichtenden Schutzdokumente und der Partner-Regressionsschutz von
GewitterRadar. Private Quellen wurden nur verglichen: alle 183 Komponentenblobs
des privaten Kandidaten `c88b95a…` und des öffentlichen FINAL-Stands `0cc6974…`
stimmen mit der öffentlichen Arbeitsbasis überein. Keine privaten Quellen,
Diagnosen, Standorte oder Konfigurationen in den öffentlichen Index übernommen.

Die historische WR-Referenz wurde aus ihrem Manifest als 0.10.320 gelesen,
der damalige Loaderausdruck ergibt 323. GR-Referenz: HA 0.25.102,
Frontend 4.11.195 / `411195r1` / `E411-195A1`. Commitobjekte und die damals
abgenommene Referenz bleiben erhalten; keine neue Realabnahme behauptet.

[PRE-CHANGE.json](PRE-CHANGE.json) friert **451 vorhandene Dateien** mit
Git-Blob-/Mode-/SHA-256- und LFS-Identität ein. Ausnahmen: **keine**.
Der Gatecode verankert zusätzlich den SHA-256 dieses Inventars und prüft
Arbeitsdateien **und Index**. Text-CRLF wird ausschließlich bei originalen
LF-Textblobs kanonisiert; binäre Assets werden bytegenau geprüft. LFS-Zeiger
oder passender OID-Inhalt sind erlaubt. Neue Runtime-/Providerdateien,
veränderte alte Tests, Vertragskopien oder Workflows schlagen fehl.

Ergänzt wurden nur neue Gate-/Recoverywerkzeuge, 24 additive Tests,
Dokumentation/Evidenz und ein eigener branchgebundener Prüfworkflow. Die
bestehenden 451 Dateien, einschließlich ursprünglichem public-ci, bleiben
unverändert. Kein Eingriff in geschützte Branches, Releases, Tags oder HA.

## Tatsächlich ausgeführte Prüfungen

Windows, Python 3.12.10, Git 2.55.0.windows.5, Node 24.20.0, PowerShell 7.6.9.
Isolierte venv mit vorhandenen CI-Pins `astronomy-engine==2.1.19`,
`timezonefinder==8.2.0`; kompletter tatsächlich verwendeter Satz im
gesicherten `environment-windows-py312.txt` und Wheelhouse. Manifest unverändert.

| Prüfung | Ergebnis / Beleg |
|---|---|
| Originale 1.0.3-Gesamtregression | **1.126: 1.019 bestanden, 99 Fehlschläge, 8 Fehler, 0 übersprungen** vor Ergänzung eigener Tests. |
| Wiederhergestelltes Bundle | Identischer kompletter Lauf **1.126/1.019/99/8/0**, alle 107 Identitäten samt Ergebnisart gleich; [JSON](restored103-regression.json). |
| Separat extrahiertes Quell-ZIP mit offline neu installierter zweiter venv | Identischer kompletter Lauf **1.126/1.019/99/8/0**; [JSON](restored-zip-offline-regression.json). |
| Gesamtlauf mit additiven Stufe-1-Tests | **1.150: 1.043 bestanden, dieselben 99 Fehlschläge und 8 Fehler, 0 übersprungen**; keine neue Fehleridentität; [JSON](stage1-regression-final.json). |
| Additive Preservation-Tests | **24 bestanden**, u. a. manipulierte Quelle/Index, unzulässige Ergänzung, Registry-/Capabilitybestand, Optionspersistenz, Extension-Vertrag/-Fehlerisolation, echte DWD-Cache-/CAP-Funktionen und V2-Orchestrierung mit künstlichem I/O. |
| Bestehende Mondtests | **18 bestanden**; reale Engine und WebSocket-Handler mit minimalem HA-Adapter, kein installierter HA-Test. |
| Bestehende OPERA-Defaults | **6 bestanden**, 1650/1651/3600, explizite Einstellungen und unabhängige wissenschaftliche Schranken. |
| Bestehende Consumer-Routingpolicy | **15 bestanden**, insbesondere deny-only, providerneutrale Auswahl, getrennte Messsemantik. |
| Bestehender Export2Git-Backend-/Datenschutztest | **11 bestanden**, keine echte Nachricht/kein Export versandt. |
| Gezieltes Preservation-Gate insgesamt | **74 Tests bestanden** plus 451-Dateien-/Indexschutz. Kein Ersatz der roten Gesamtregression. |
| Wiederhergestelltes 1.0.2 | **209 Git-/ZIP-Dateien, 181 Runtime-Blobs geprüft**, sechs vorhandene OPERA-Tests bestanden. Keine Moon Engine in 1.0.2. |
| Originales 1.0.3-Installations-ZIP | CRC/Hash und **alle 183 Runtime-Blobs** stimmen; ursprüngliches CI-Artefakt zusätzlich gesichert. |
| Verteilungsschutz | Bestanden; keine Veröffentlichungsfreigabe daraus abgeleitet. |
| Struktur-/Vertragsprüfung | Weiterhin rot: Runtime-Map ungleich Vertragskopie. Unverändert belassen. |
| Alter Node-Git-Exporttest | Weiterhin rot: `206 != 001`. Nicht als grüner Datenschutz-/UI-Gesamtbefund ausgegeben. |

Die neuen V2-Tests benutzen den tatsächlichen unveränderten
`raster_mosaic_service` mit synthetischen Fetchern: DWD, OPERA und NASA fallen
jeweils durch Timeout, HTTP-Fehler, fehlende oder alte Daten aus; die anderen
bleiben verfügbar. Deaktivierte Quelle wird nicht kontaktiert, parallele
Requests hinterlassen keine Fetch-Tasks. Das ist keine echte Provider-Netzprobe.

Unveränderte DWD-Funktionen werden aus ihrem echten AST kompiliert: kalte
Coverage plant Hintergrundarbeit ohne Netzwerk-Warten, warme Coverage bleibt
bis zum harten Ende gültig, Fehler des echten CAP-Abrufpfads verändert den
Radar-Coveragecache nicht. Kein nachgebauter DWD-Algorithmus als Runtimebeleg.
Der eigentliche HA-Resolver/Browser-End-to-End-Pfad bleibt reale Abnahme.

Extension-Prüfung: echtes Manifest `weather_router.extension.v1`, falsche
Version fail-closed, Fehler eines Routinghooks blockiert den nächsten nicht.
Keine private Extension geladen. Neue DWD-Produkte SWSMOS/CDC/MOSMIX und
WSP-Kernkopie sind noch nicht implementiert und deshalb **nicht** funktional
als geprüft markiert; diese Szenarien bleiben spätere Kern-/Hostgates.

## Recovery-Abnahmematrix

| Kriterium aus Detailauftrag §11 | Status | Konkreter Nachweis |
|---|---|---|
| RECOVERY-01 unabhängige Artefakte | Bestanden | Bundle, Quell-ZIP, LFS-ZIP, Inventare, originales CI-Paket, rekonstruierter 1.0.2-Rückfall, Tools und Offline-Wheels außerhalb der Worktrees, zusätzliche dauerhafte Kopie. |
| RECOVERY-02 SHA-256 | Bestanden | Alle ausgewählten Artefakte in [ARTIFACTS.json](ARTIFACTS.json); zweite Kopie gegen Hashes geprüft. |
| RECOVERY-03 Bundle tatsächlich wiederhergestellt | Bestanden | Neue Repositories für beide Versionen, expliziter Ref-Fetch, detached Checkout, `fsck --full`, Commit/Tree/alle Blobinhalte geprüft. |
| RECOVERY-04 Quell-ZIP tatsächlich wiederhergestellt | Bestanden | Separate ZIP-Verzeichnisse, CRC und alle Dateihashes; 451 Git-Blob-IDs für 1.0.3 zusätzlich errechnet/verglichen. |
| RECOVERY-05 Runtime identisch | Bestanden | 183 Blobs Arbeitsbasis/öffentlicher FINAL/privater Kandidat/originales Installations-ZIP; keine private Quelle übertragen. |
| RECOVERY-06 historische Baseline reproduzierbar | Bestanden | Beide unabhängigen 1.0.3-Restorewege liefern exakt dieselben 107 Fehleridentitäten; Umgebung offline wiederhergestellt. |
| RECOVERY-07 Leitfaden | Bestanden | [RECOVERY-LEITFADEN.md](RECOVERY-LEITFADEN.md), konkrete Git-/ZIP-/Umgebungs-/Modul-/Commit-/Installations-/DRA-Verfahren und Grenzen. |
| RECOVERY-08 geschützte Branches unverändert | Bestanden | Erneute Remoteabfrage nach Code-Push bestätigt DWD-Konzept, Release-Check, main und sämtliche FINAL-Tags unverändert. Abschluss-HEAD wird nach Dokumentationspush erneut gelesen. |
| RECOVERY-09 keine privaten Inhalte veröffentlicht | Bestanden im geprüften Lieferumfang | Öffentliche Gitblobs und synthetische Tests; keine privaten Quelltexte, Diagnosen, Config Entries oder Schlüssel. Public-Verteilungsschutz geprüft. |
| RECOVERY-10 Laufzeit-Rückfallverfahren und Prüfstatus | Bestanden als Dokumentationskriterium | Verfahren vollständig dokumentiert; **tatsächlicher HA-/DRA-/Daten-Rollback noch nicht geprüft**. Kein Erfolg für nicht erreichbare Systeme behauptet. |

Die Versions-/Quelldatensicherung ist nachgewiesen. Ein tatsächlich funktionierender
HA-/Companion-/DRA-Wiederanlauf, private Config-Entry-/Cache-/Extensionsicherung
und externe physische Sicherung wurden nicht geprüft. Keine der beiden VMs
wurde angesprochen. Gleicher Rechner mit separatem Sicherungsordner ist kein
off-device Backup. Diese Grenzen bleiben für spätere reale Freigabe sichtbar.

Frühe Probeversuche machten zwei Voraussetzungen sichtbar: ein Bundle mit nur
Remote-Referenz benötigt expliziten Fetch; Git-LFS-Inhalte liegen außerhalb der
Gitobjekte. Der endgültige Restore deaktiviert externe Filter nur pro Befehl,
stellt verifizierte LFS-Inhalte aus dem Sidecar wieder her und benötigt dafür
keinen LFS-Server. Keine vorhandene Quelle wurde zum Erzwingen eines Restores
gelöscht oder zurückgesetzt. Die fehlgeschlagenen Probeordner blieben separat.

## Klassifikation, Reparaturgrenze und CI

**107/107 klassifiziert:** 33 Kategorie 1, 23 Kategorie 2, vier Kategorie 6,
47 Kategorie 7. Kategorien 3/4/5 sind nicht ohne Beleg vergeben.
[Reparaturplan](REPARATURPLAN-STUFE2.md) ordnet Änderungen nach Freigabe,
Gegenproben und erforderlichen Ausnahmen. Keine historische Identität wird
wegen ihres Alters als unbedenklich oder überspringbar eingestuft.

`scripts/dwd_baseline/regression.py` führt alle Tests aus und behält Exit 1 bei
Fehlern. Er legt keine xfail-/Skip-Liste an. Der neue öffentliche
`dwd-baseline-stage1.yml` prüft Python 3.12/3.13 und archiviert Preservation und
**weiterhin rote** Gesamtregression. Der bestehende public-ci-Workflow ist
unverändert. [CI-RESULTS.json](CI-RESULTS.json) enthält die tatsächlich gelesenen
Run-/Job-/Artefaktidentitäten und Checkout-SHAs.

Der erste öffentliche Lauf auf `36bac74bba43681df325a3eada1db6e58d4b5453`
([Preservation](https://github.com/TheDaimos/weather-router-dev-pub/actions/runs/49092129933),
[public-ci](https://github.com/TheDaimos/weather-router-dev-pub/actions/runs/49092129843))
fand zusätzlich `frozen_inventory_changed`: Der neue Inventaranker war lokal
aus CRLF-Bytes berechnet, während Git denselben Text als LF speichert.
Der direkte Bytevergleich bestätigte ausschließlich diese Zeilenendendifferenz;
keine Runtime-/Test-/Vertragsdatei war geändert. Vor der Korrektur wurde ein
separates Bundle des Stufe-1-Stands gesichert. Nur die neue Inventar-Hashprüfung
wurde auf kanonische LF-Bytes korrigiert, mit zusätzlicher negativer Prüfung,
dass echte Inhaltsänderungen weiterhin erkannt werden. Die historischen
Prüfungen wurden dafür nicht geändert. Der korrigierte öffentliche Lauf ist
separat geprüft; der fehlgeschlagene erste Versuch wird nicht ausgeblendet.

**Endgültiger geprüfter Codecommit:**
`4aa0c68d0f3d0501f7822dbbc3261cc5fd77b707`.
Im [Stufe-1-Lauf](https://github.com/TheDaimos/weather-router-dev-pub/actions/runs/49092489432)
bestand der Preservation-Schritt unter **Python 3.12 und 3.13 mit je 74 Tests**
(24 neue, 18 Mond, 6 OPERA, 15 Routing, 11 Export2Git). Die nachfolgende
Gesamtregression desselben Workflows bleibt bewusst rot.
Der unveränderte [public-ci-Lauf](https://github.com/TheDaimos/weather-router-dev-pub/actions/runs/49092489523)
meldet unter beiden Python-Versionen **1.150 Tests: 1.043 bestanden, 99
Fehlschläge und 8 Fehler, 0 übersprungen**. Die beiden neuen CI-Artefakte wurden
heruntergeladen, deren SHA-256 und tatsächlicher Quellcommit geprüft und alle
107 Problemidentitäten samt FAIL/ERROR mit der historischen Liste verglichen:
**keine zusätzlichen, keine fehlenden**. Distribution-/Mond-/JS-Schritte
bestanden; Struktur und alter Node-Export bleiben historisch rot.
Beide Workflow-Gesamtstatus sind deshalb `failure`, kein grüner Gesamtlauf wird
behauptet. Nachfolgende Abschlussänderungen betreffen nur Dokumentation/Evidenz.

Die in Stufe 1 ausdrücklich geforderte Reproduktion der bekannten 107 Probleme
ist erreicht. Das ist keine Ausnahme für einen späteren Reparaturabschluss:
Stufe 2 muss alle genehmigten Korrekturen und die volle grüne Gesamtregression
liefern. Ohne Christians gesonderte Freigabe keine dieser Reparaturen beginnen.

## Wiederholungsbefehle und Übergabe

```powershell
python -B scripts/dwd_baseline/preservation.py --functional
python -B scripts/dwd_baseline/regression.py --output C:/Git/Work/WR-DWD-BASELINE-01/stage1-local/repeat-full.json
python -B scripts/dwd_baseline/recovery.py --restore-only --suffix=-new-check --output C:/Git/Recovery/WR-DWD-BASELINE-01/2026-12-13/recovery103-complete
```

Python jeweils aus der dokumentierten venv verwenden; der volle historische
Lauf liefert korrekt Exit 1. Kein GitHub-Quellarchiv als Installations-ZIP
ausgeben. Sicherungs-/Installationspfade und SHA-256 sind im Artefaktinventar
dauerhaft benannt. Endgültiger Branch-/Remote-HEAD und CI-Quellcommit werden
nach Push erneut gelesen und im Status/Chat referenziert.

**STOPP Stufe 1:** wartet auf Christians Prüfung/Freigabe. Keine Stufe 2,
keine Übernahme nach `feature/dwd-core`, keine DWD-Kernimplementierung,
kein main-Merge, Release, Tag oder unautorisierter PR.
