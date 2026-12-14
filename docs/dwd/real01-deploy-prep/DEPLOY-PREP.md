# WR-DWD-REAL-01-DEPLOY-PREP – kontrollierte Bereitstellung vorbereitet

Christian Köhler – ursprünglicher Schöpfer, Projektgründer und Auftraggeber.

**VERBINDLICHER STOPP. Private Übertragung und HA-Installation nicht ausgeführt.**

Abgenommener BUILD: Code `d93a4c1e77453d1340f0330cba9dbe18577abeef`,
Übergabe `aa7a5156ea572ca21bf14eff72d8c73c0a927f21`.
DEV-Kandidat **1.0.4.dev1 / 1.0-loader-334** bleibt unverändert.
SHA256 des Installations-ZIP:
`a239564b9cd2c048d28e984dea6d25de62fbb7ba01d97324e8b65e81e553e664`.
Geschützte R12-Referenzen bleiben erhalten. Keine erneute Baseline-Reparatur.

## Erneut gelesene private Quelle

`TheDaimos/weather-router-dev@deploy/dev`:
`850c3542a8b3b181edc5837205bbeb374ed72eab`, Version 0.10.330 / Loader333.
Defaultbranch `main`: `b3150ac3da235b8bafb700603d24f5cef13aedf7`.
Die unveränderte Kanalempfehlung auf Defaultbranch und DEV-Branch bezeichnet
`dev`, Typ `branch`, Referenz `deploy/dev`. Nur Remote-Tracking gelesen/abgerufen;
kein privater Checkout, Commit, Branch-Push, Tag oder Action.

Die ältere lokale private Arbeitskopie bleibt ebenfalls unverändert. Ihre vorhandenen
429 ungetrackten Dateien wurden separat privat gesichert. Diese sind kein Bestandteil
des Remote-Deployments und werden nicht ungeprüft zum Installationskandidaten hinzugefügt.

## Vollständiger Vergleich und Bestandsschutz

Verglichen wurden alle 1.455 privaten Git-Dateien mit allen 570 Dateien des exakten
BUILD-Codecommits, nicht mit einem beweglichen öffentlichen HEAD:

| Dateikategorie | Anzahl |
|---|---:|
| In beiden Bäumen identisch | 305 |
| In beiden Bäumen unterschiedlich | 83 |
| Nur privat vorhanden | 1.067 |
| Nur im BUILD-Baum vorhanden | 182 |
| Private Runtime | 183 |
| Geprüfte Kandidaten-Runtime | 184 |
| Runtime identisch / unterschiedlich / nur privat / nur Kandidat | 163 / 20 / 0 / 1 |

Das vollständige pfadweise Inventar mit Modus, Git-Blob, SHA256 und Größe sowie der
Runtime-Diff liegen **ausschließlich lokal im privaten Sicherungsdossier**.
Keine privaten Quelltexte, Patches, Konfigurationen oder Diagnosen werden öffentlich
abgelegt. [Datensparsame Prüfzusammenfassung](PREP-RESULTS.json).

Der geprüfte Übertragungsentwurf übernimmt ausschließlich die 184 Runtime-Dateien
bytegenau aus dem unveränderten Installations-ZIP. Das ergibt 20 Ersetzungen,
eine Ergänzung (`gbif_consent.py`) und 163 identische Dateien, keine Löschung.
Alle 1.272 privaten Dateien außerhalb der Runtime bleiben exakt erhalten, darunter
private Entwicklungsunterlagen, Tests, Werkzeuge, Assets, Konfigurationen,
Deploymentmanifest und Kanaldatei. Keine pauschale Repositoryübernahme.

Die 20 Differenzen wurden gegen den gespeicherten Voll-Diff geprüft. Sie betreffen
die bereits akzeptierte FINAL-Basis (u.a. native Sidebar, OPERA-Defaults und
Aktualität), freigegebene GBIF-/GVP-/Export2Git-Korrekturen und BUILD-Identität.
Keine nur privat vorhandene Runtime-Datei und keine entfernte benannte
Python-Funktion/Klasse festgestellt. DWD, NASA, Mond, Providerregistrierung und
Extension-Loader sind im Vergleich identisch. Dies ist Quellprüfung, kein Beweis
für die unbekannte tatsächlich installierte VM109-Konfiguration oder private Extensions.

Die private historische Vertragskopie und alte Testdateien außerhalb der Runtime
bleiben unverändert. Ein Runtime-Transfer macht deren ältere Assertions nicht
automatisch grün; ihre separate Angleichung ist hier nicht freigegeben. Keine
öffentliche Consumer-Vertragsänderung und kein fachlicher Runtime-Eingriff.
Übernommene alte Hilfeseiten/Branding enthalten historische FINAL-Beschriftungen;
maßgeblich sind Manifest, Backend, Loader, Build-SHA und Runtimehashes. Keine
unfreigegebene kosmetische Nachbearbeitung des geprüften Kandidaten.

## Tatsächlich ausgeführte Nachweise

- Vollständiges privates Git-Bundle mit vorhandenen lokalen Referenzen und
  erreichbarer DEV-Historie; gesondertes Quell-ZIP des Remote-HEADs.
- Bundle in neues isoliertes Repository restauriert, `git fsck --full`, Commit,
  Tree und alle 1.455 Dateiblobs geprüft. ZIP getrennt entpackt, alle Bytes gleich.
  Dieser private Quellstand enthält keine LFS-Pointer; BUILD-LFS-Recovery bleibt
  im abgenommenen vollständigen Recovery-Paket enthalten.
- Lokale ungetrackte Dateien separat gesichert, ZIP-CRC und Inhalt geprüft.
- Reine In-Memory-Projektion: exakt 184 BUILD-Payloads, alle 1.272 anderen
  privaten Dateien unverändert, null Löschungen. Kein zukünftiger privater Commit
  erzeugt und kein privater Branch verändert.
- Unverändertes **privates** Deploymentmanifest mit beiden tatsächlichen lokalen
  DRA-Referenzengines geprüft: Inventar, Staging, Backup, Installation aller
  184 Payloads und Rückfall auf die tatsächlichen 183 privaten Runtime-Dateien.
  Repository-Identitätskonflikt und drei unsichere Zielpfade wurden abgelehnt.
  Transport synthetisch; Dateiziele ausschließlich neue lokale Testverzeichnisse.
- V1-Kanalparser akzeptiert die tatsächliche DEV-Empfehlung auf beiden Quellrefs.
  V2-eigenen Nur-Lese-Preflight zusätzlich mit dem gesamten projizierten
  Repositorybaum geprüft: 1.521 Baumeinträge, exakt 184 verwaltete Dateien;
  wirksame Grenzen 1.000 Dateien / 32 MiB eingehalten, Repositorykonflikt abgelehnt.
  V2-Manifest-/Installationsengine geprüft; vollständige V2-UI, privater GitHub-
  Zugang und die tatsächlich installierten Engineversionen sind offen.
- Alle 184 aktuellen Runtimeblobs und sämtliche öffentlichen Verträge unverändert
  gegenüber BUILD. Preservation einschließlich aller 167 Prüfungen erneut grün.
  Die akzeptierte 1.243er-Gesamtregression und öffentliche Python3.12/3.13-CI gelten
  weiterhin für exakt denselben Runtime-/Testquellstand; keine erneute Reparaturrunde.

## DRA-Bindung und noch offene Freigabe

Projekt-ID `weather_router`, Manifest `deploy-relay.json`, private Repositorybindung,
Quelle `deploy/dev`, Ziel `/config/custom_components/weather_router`, bestehendes
`replace_directory` und bewusster Neustart bleiben erhalten. Die private Policy
erlaubt 5.000 Dateien und 100 MiB; Kandidat 184 Dateien / 4.780.062 Bytes liegt darin.
Das öffentliche Paketmanifest verweist dagegen auf das öffentliche Repository:
**dieses Manifest nicht ins private Repository kopieren**. DRA erhält das vorhandene
private Manifest; die 184 Runtimebytes sind davon unabhängig exakt identisch.

Ein zukünftiger privater Übertragungscommit existiert noch nicht. Erst nach Freigabe
erzeugen, prüfen und als neue exakte DRA-Quellidentität dokumentieren. Solange der
Kanal auf 850c3542 steht, darf DRA **nicht** behaupten, dort sei bereits dev1 verfügbar.

[Übertragung/Rückfall](TRANSFER-ROLLBACK.md), [33 Realtestschritte](REALTESTMATRIX.md),
[unabhängige Sicherung](EXTERNAL-RECOVERY.md),
[späterer eigenständiger DRA-Versionsauftrag](DRA-VERSION-FOLLOWUP.md).

Keine HA-Verbindung, Installation, externe physische Kopie, reale HA-/DRA-
Wiederherstellung, private Action, Veröffentlichung oder Merge durchgeführt.
PROD VM101 unangetastet. DWD-Kern weiterhin gesperrt.
