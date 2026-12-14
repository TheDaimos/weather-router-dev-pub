# Kontrollierte Übertragung und Rückfall – noch nicht ausführen

Christian Köhler – ursprünglicher Schöpfer, Projektgründer und Auftraggeber.

**Plan, keine Übertragungsfreigabe.** Separat genehmigen lassen: den folgenden
exakten Runtime-Transfer in den privaten DEV-Kanal; HA-Installation und Neustart
bleiben zusätzlich gesondert freizugeben. Keine automatische Freigabe aus grüner CI.

## Vor der später genehmigten Übertragung

1. Privaten Remote erneut lesen:

   ```powershell
   git -C C:/Git/weather-router-dev ls-remote origin refs/heads/deploy/dev refs/heads/main
   ```

   Erwarteter DEV-HEAD `850c3542a8b3b181edc5837205bbeb374ed72eab`.
   Bei Drift nichts übertragen: neuen Stand sichern und vollständiges Delta prüfen.
   Niemals die ältere lokale private Branchspitze als Ausgangsbasis verwenden.
2. Privates Bundle/ZIP/Extras und vollständigen BUILD-Recoverytransfer einschließlich
   Prüfsummen auf unabhängigem Medium tatsächlich sichern. Private Inhalte privat
   halten. [Anleitung](EXTERNAL-RECOVERY.md). Alte Sicherungen nicht überschreiben.
3. Kandidaten-ZIP gegen `a239564b9cd2c048d28e984dea6d25de62fbb7ba01d97324e8b65e81e553e664`
   prüfen. BUILD `d93a4c1…`, 184 Runtime-Dateien und vollständige Dateiliste mit
   CANDIDATE.json vergleichen. Kein neuer Build und keine Versionsänderung nötig.
4. Nach separater Freigabe einen neuen isolierten privaten Arbeitsbaum vom exakten
   Remote-HEAD erstellen. Kein Überschreiben des bestehenden lokalen Arbeitsbaums;
   seine ungetrackten Dateien bleiben erhalten. Keine privaten Actions ausführen.
5. Ausschließlich die pfadweise Allowlist aus dem privaten Dossier anwenden:
   `PROPOSED-ALLOWLIST-PRIVATE.json`. Alle 184 Runtime-Dateien aus dem Kandidaten-ZIP
   lesen und SHA256/Git-Blob prüfen. 163 identisch, 20 ersetzen, 1 ergänzen, 0 löschen.
   Keine Rootdatei des öffentlichen ZIP übernehmen. Insbesondere das vorhandene
   private `deploy-relay.json` und `deploy-relay-channel.json` unverändert lassen.
6. Vor einem Commit volle Bäume vergleichen: 184 Runtime-Dateien exakt BUILD;
   alle 1.272 anderen privaten Dateien exakt Ausgangsblob. Vertrag, private Features,
   Konfigurationen, Assets, Dokumentation und DRA-Dateien unangetastet. Bei jeder
   zusätzlichen Änderung STOPP und Einzelfreigabe. Auch keine Test-/Vertragskopien
   zur stillen Angleichung kopieren. Der 1.456-Dateien-Zielbaum ist bislang nur
   rechnerisch geprüft, noch kein veröffentlichter privater Commit.
7. Geprüfte Runtime über das bestehende öffentliche Regression-/Preservation-Gate
   abgleichen und DRA-V1/V2-Probe mit privatem Manifest und dem **neuen privaten
   Commit** wiederholen. Keine alte öffentliche Commit-ID als privaten Deployment-
   commit ausgeben. Private Zusatztests separat berichten, nicht als grün behaupten.
8. Reversiblen privaten Transfercommit erstellen und genau dessen Diff abnehmen.
   Nur nach zugehöriger Freigabe normales Fast-Forward-Push auf `deploy/dev`,
   kein Merge, Force-Push, Tag oder Release. Remote-HEAD erneut lesen; Kanal
   weiterhin `deploy/dev`, Runtimehashes weiterhin identisch zum Installations-ZIP.
   Den neuen SHA als `PRIVATE_TRANSFER_SHA` in der Realabnahme festhalten.

## Spätere DRA-/HA-Installation

Erst nach eigener Installationsfreigabe die [Realtestmatrix](REALTESTMATRIX.md)
ausführen. Bestehendes Projekt und private Repositorybindung beibehalten, nur einen
DRA-Schreiber benutzen. V1: Einstellungen → Geräte & Dienste → Deploy Relay →
bestehendes Projekt → „Quelle und Version“ / „Vorschau“. V2: vorhandenes DRA-DEV-
Panel → WeatherRouter → Quellstand aktualisieren / neue Vorschau. Bezeichnungen
können mit dem tatsächlich installierten DRA-Stand variieren; bei abweichenden
Sicherheits-/Quellschritten stoppen und Iststand prüfen.

Authentifizierung nur im bereits vorgesehenen privaten Projekt-Lesezugang:
V1 gespeicherter Projektlesetoken; V2 eigener bestehender Read-Auth-/Projektzugang,
keine Übernahme des V1- oder Diagnoseexporttokens. Keine Secrets in Bericht/Chat.
Leserechte auf privates Repository/Contents genügen für die Quellprüfung; keine
Pauschalausweitung von Rechten. Funktionierenden Zugang auf VM109 erst real prüfen.

Empfehlung `deploy/dev` auf `PRIVATE_TRANSFER_SHA` auflösen lassen. Vorschau muss
1.0.4.dev1 / Loader334, exakten SHA und nur den vorgesehenen Integrationsordner
zeigen. Falls Commit-Auswahl verwendet wird, dieselbe private Repo-/Kanalherkunft
nachweisen; keine Auswahl eines alten öffentlichen SHA im privaten Projekt.

`replace_directory` ersetzt den gesamten Zielordner. Unbekannte lokale Ergänzungen
im installierten Integrationsordner sind deshalb **vorher** zu inventarisieren,
privat zu sichern und fachlich zu klären. Nicht ungeprüft zurückkopieren.
Der unveränderte Extension-Loader nutzt `/config/.weather-router/extensions`;
dieses Verzeichnis und `.storage` liegen außerhalb des Deploymentziels, müssen
aber im vollständigen privaten Systembackup enthalten sein. Kein tatsächlicher
Bestand auf VM109 wurde hier gelesen.

## Kontrollierter Rückfall

1. Bei Regression sofort keine weitere Installation; DRA-Status/Transaction-ID und
   private Logs sichern. Kein eigenmächtiges Zurücksetzen geschützter Branches.
2. Vorherigen **tatsächlich installierten** SHA, dessen Dateisatz und vollständiges
   natives HA-/VM109-Backup verwenden. Remote850c3542 ist nicht automatisch der
   installierte Ausgangsstand. Quellbundle allein stellt keine Config Entries her.
3. V2: vorhandenes passendes Projektbackup mit unveränderter privater Repository-
   bindung wiederherstellen, Sicherheitssnapshot und Integritätsprüfung abwarten.
   V1: interner Transaktionsrollback ist geprüft; kein separater manueller Restore-
   knopf behauptet. Bewusster Rückfall über exaktes altes Paket/alten genehmigten
   Commit oder vollständige native Sicherung. Kein Umgehen von Versionsschutz.
4. Der ältere Code kann die GBIF-Schranke noch nicht haben. Vor Rückfall GBIF
   gezielt sperren und diese Betreiberentscheidung sichern; keine globale
   Providerabschaltung. Alte Consentoption nicht als automatische Freigabe auslegen.
5. Bei Rückfallkonflikt von Code/Config vollständige zugehörige Konfiguration im
   isolierten DEV-Klon restaurieren. HA stoppen bzw. native Restoreoberfläche
   benutzen, keine manuellen Live-Schreibzugriffe in `.storage`. Danach kontrolliert
   starten, Dateihashes, Optionswerte, Sidebar, Profile, Extensions und Consumer prüfen.
6. Soll später der private Kanal zurückgeführt werden, separaten reversiblen
   Rücknahmecommit auf neuer Spitze prüfen; kein `reset`, Force-Push oder Tagwechsel.
   Installationsrückfall und Git-Kanalrücknahme sind getrennte Vorgänge.

Der vorliegende synthetische Rückfall hat die 183 Remote-Dateien tatsächlich
wiederhergestellt. **Reale Config-/HA-/DRA-Wiederherstellung ist weiterhin offen.**
