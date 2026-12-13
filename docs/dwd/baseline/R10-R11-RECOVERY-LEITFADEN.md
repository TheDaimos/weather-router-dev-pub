# R10/R11 – Rückfall für GBIF-Zustimmung und Optionspersistenz

Christian Köhler – ursprünglicher Schöpfer, Projektgründer und Auftraggeber.

Ausschließlich `TheDaimos/weather-router-dev-pub@feature/dwd-baseline-repair`.
Voriger abgenommener HEAD: `37ef07a5c99e742703a971ec06468731000eb81d`.
Die [allgemeine Recovery-Anleitung](RECOVERY-LEITFADEN.md) bleibt zusätzlich gültig.

## Tatsächlich geprüfte Quellwiederherstellung

Vor Implementierung neuen vollständigen Checkpoint erstellt:
`C:/Git/Recovery/WR-DWD-BASELINE-01/R10-R11-prechange-37ef07a`.
Bundle, Quell-ZIP und LFS separat in neue Verzeichnisse wiederhergestellt,
524 Quelldateien, 183 Runtimekomponenten und 38 LFS-Payloads anhand Commit,
Tree `72745e248216bc3d3d7654e7dce79eaf858379fe`, Blob und SHA256 geprüft.
Alle früheren Sicherungen bleiben erhalten. Aktuelle Artefakte/Prüfsummen stehen
im Abschlussnachweis `R10-R11-RECOVERY.json`.

Nach Kopie auf ein eigenes Sicherungsmedium zunächst dessen SHA256 prüfen.
Quellsicherung in **neues** Verzeichnis entpacken; der mitgesicherte Helfer verweigert
bestehende Restoreziele und benötigt keine GitHub-/HA-Verbindung:

```powershell
python -B scripts/dwd_baseline/recovery.py --output C:/Git/Recovery/WR-DWD-BASELINE-01/R10-R11-prechange-37ef07a --restore-only --suffix=-operator
```

Git-Checkout, ZIP und echte LFS-Payloads werden getrennt geprüft und anschließend
in die Restoreverzeichnisse eingebracht. Dieses Verfahren installiert nichts.
Einzelne Module nie ungeprüft gegen einen anderen Runtime-/Optionsstand austauschen.
Ein vollständiger Rückfall erfolgt über ein neues isoliertes Checkout und ein
vom Betreiber geprüftes vollständiges Paket, ohne main oder geschützte Branches
zurückzusetzen. Kontrollierte Rücknahme eines Entwicklungscommits ausschließlich
als neuer Revertcommit auf einem autorisierten Arbeitsbranch, vorher isoliert testen;
kein reset, force-push oder Überschreiben alter Archive.

## Additiver Schlüssel

`gbif_domain_consent`: ausschließlich boolesch `true` oder `false`, Default/fehlend
`false`. `true` ist die ausdrückliche GBIF-Zustimmung; `false` widerruft sie.
Andere gespeicherte Einstellungen bleiben unverändert. Allgemeine Provider- oder
Domainlisten erteilen niemals automatisch Zustimmung. Kein Umbenennen von Entitäten,
kein Löschen alter Optionen, keine irreversible Migration.

Zustimmung allein aktiviert nichts: Router, biologischer Fachbereich, GBIF-Provider
und gegebenenfalls Consumerprofil müssen zusätzlich zulässig sein. Erteilen und
Widerrufen erfolgt in der bestehenden administrativen Routingoberfläche über
„GBIF ausdrücklich erlauben“. Nur die administrativen Settings werden ergänzt;
öffentliche Consumer-V1/V2-Verträge bleiben unverändert. Fehlende Zustimmung nutzt
die vorhandene `provider_disabled`-/Unavailable-Semantik.

## Konfigurations- und Installationsrückfall

Vor einer separat freizugebenden DEV-Installation vollständiges privates HA-Backup
einschließlich Config Entries, Optionen, Extensions und Cache-/DRA-Strukturen
erstellen. Dieses Backup enthält private Daten und gehört niemals in das öffentliche
Repository oder Quell-Transferpaket. Keine `.storage`-Dateien im laufenden HA von Hand
ändern. Originales 1.0.3-Installationspaket und frühere DRA-V1/V2-Verfahren bleiben
separat erhalten; dieses Entwicklungsarchiv ist kein neues Installationspaket.

Die neue Option kann beim Quellrollback bestehen bleiben: sie ist additiv und
löscht keine alten Felder. Bei vollständigem HA-Konfigurationsrückfall nur das
passende private Backup in einer isolierten DEV-Umgebung verwenden; danach
Provider-/Domainlisten, explizite AUS-Entscheidungen, Sidebar-/Router-AUS und
Consumerprofile vergleichen. Keine Zustimmung aus altem Backup neu ableiten.

**Ein Code-Rückfall auf 37ef07a entfernt auch die reparierte GBIF-Schutzschranke.**
Deshalb zunächst GBIF gezielt deaktivieren und diese bewusste Betreiberentscheidung
sichern, anschließend Rückfall auf DEV prüfen. Andere Provider nicht deaktivieren.
Alte bereits ausgegebene öffentliche GBIF-Kachel-URLs können extern nicht technisch
zurückgerufen werden. Bereits gestartete HTTP-Anfragen lassen sich durch späteren
Widerruf nicht ungeschehen machen; nach Rückkehr wird vor Deskriptorausgabe erneut
geprüft, und spätere Abrufe bleiben gesperrt.

## Nachkontrolle und Grenzen

Preservation, vollständige Regression, GBIF-Matrix, Strukturprüfung, Node/JS,
Verteilungsschutz, 18 Mondtests und OPERA-Prüfungen erneut ausführen. Quellenhashes,
Manifest/Loader und tatsächliche Betreiberoptionen getrennt vergleichen. Bei
unerwarteter Regression sofort stoppen und isolierten Rückfall vorbereiten.

Tatsächlich geprüft sind Quellwiederherstellung und synthetische HA-/HTTP-/DOM-
Verhaltenstests. **Keine reale HA-/DRA-Wiederherstellung, keine Installation auf
VM109 oder VM101 und keine physisch externe Kopie durchgeführt.** Private fremde
Extensions mit eigener HTTP-Implementierung sind nicht überprüfbar; Aufrufe der
ausgelieferten originalen GBIF-Klasse unterliegen ihrer zentralen Schranke.
