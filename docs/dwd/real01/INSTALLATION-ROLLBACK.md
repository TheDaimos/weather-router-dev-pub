# REAL-01 – vorbereiteter Installations- und Rückfallweg

Christian Köhler – ursprünglicher Schöpfer, Projektgründer und Auftraggeber.

**Nicht ausgeführt. Separate Freigabe für DEV-Version und HA-Installation erforderlich.**

1. R12-Code-/Übergabereferenzen und PREP-Kandidat/Hash sichern. Produkt bleibt jetzt
   1.0.3 / Loader333. Erst nach Freigabe vorgeschlagene DEV-Identität zusammenhängend
   umsetzen, neu prüfen und neuen Kandidaten erzeugen. Dieses PREP-ZIP nicht still
   als bereits versionierten DEV-Build installieren.
2. Tatsächlichen VM109-Iststand und vollständige private HA-/Options-/DRA-Sicherungen
   erfassen, auf unabhängiges Medium kopieren und in isoliertem Klon tatsächlich
   wiederherstellen. Genaues altes Installationspaket separat aufbewahren. Nicht
   annehmen, dass installiertes WR bereits R12 entspricht.
3. Im bestehenden DRA-Projekt `weather_router` die Repositorybindung kontrollieren.
   Neue Quelle `TheDaimos/weather-router-dev-pub`, freigegebener PREP-Metadatencommit
   mit `deploy-relay.json`; beweglichen Branch zuerst auf SHA auflösen. Nicht allein
   die gleiche Produktversion als „up to date“ werten; Dateihashes vergleichen.
   Keine parallelen V1/V2-Schreiber und kein zweites Projekt auf demselben Ziel.
4. Vor Quellenwechsel alte Projekt-/Repository-/Backupbindung sichern. DRA-Restore
   prüft die ursprüngliche Repositoryzuordnung; alte Backups nicht durch Änderungen
   an Metadaten oder Schutzausnahmen passend machen. Für den Rückfall ursprüngliche
   passende Projektbindung beziehungsweise vollständigen privaten HA-Restore nutzen.
5. Vorschau im gesperrten DRA prüfen: nur Integration unter
   `/config/custom_components/weather_router`, kompletter konsistenter Dateisatz,
   kein `.storage`, keine anderen Integrationen, kein privates Extensionverzeichnis.
   Unbekannte lokal ergänzte Dateien vor `replace_directory` privat sichern und
   klären; nicht ungeprüft löschen oder in die neue Runtime zurückkopieren.
6. Erst nach ausdrücklicher Freigabe Installation in DRA bewusst bestätigen.
   Kontrolliertes Backup, Staging, Dateiprüfung und Transaction-ID abwarten.
   `home_assistant_restart` beschreibt die nötige Folgeaktion, autorisiert sie nicht.
   Neustart nur bewusst durch Christian und danach Versions-/Hashprüfung.
7. Ein gebündelter Realtest nach Matrix. Bei Fehler keine Folgeinstallation auf
   beschädigtem Stand; Logs privat sichern und DRA-Status unterscheiden:
   erfolgreich, zurückgerollt oder Wiederherstellung erforderlich.
8. V1: automatischen/internen Rollback nicht mit einem vorhandenen manuellen
   Restoreknopf verwechseln. Im geprüften V1-Stand ist keine separate manuelle
   Restore-API nachgewiesen. Für bewussten Rückfall exaktes altes Paket über den
   ursprünglichen freigegebenen Weg oder vollständiges HA-Backup verwenden.
9. V2: vorhandenen Projektbackup-Restore mit passender Repositorybindung wählen;
   Sicherheitssnapshot und Integritätsprüfung abwarten. Bei nicht erreichbarer UI
   unabhängigen nativen HA-/VM109-Rückfall nutzen. Keine direkten Storagewrites.
10. Nach Rückfall vollständige Dateihashes, Config Entries, Optionen, Profiles,
    Sidebar, Extensions, Cache/DRA, GR/Aurora/Mond und Provider prüfen. Reale
    Konfigurationswiederherstellung im isolierten Klon tatsächlich beweisen.
    Falls alter Code keine GBIF-Schranke besitzt, GBIF zuvor gezielt deaktivieren
    und diese Betreiberentscheidung sichern; andere Provider unverändert lassen.

Quell-Recovery unabhängig von HA/DRA: äußeren Operatortransfer auf unabhängiges
Medium kopieren, SHA256 prüfen, in neues Verzeichnis entpacken. Interne Dateihashes
gegen Manifest prüfen. Mit dem beigefügten Standardbibliothekshelfer:

```powershell
python -B tools/recovery.py --output protected-r12-code --restore-only --suffix=-operator
```

Dies erzeugt getrennte neue Git-/ZIP-/LFS-Restoreverzeichnisse, prüft Commit/Tree/
Blobs/Hashes und installiert nichts auf HA. Der Transfer enthält außerdem den
vollständigen vorherigen R12-Operatortransfer, ursprüngliche Installations-ZIPs,
Offline-Prüfumgebung, Rollbacks und den aktuellen Kandidaten. Private HA-Konfiguration
ist absichtlich nicht enthalten und muss vom tatsächlichen System separat gesichert
werden. Physisch externe Kopie und tatsächlicher HA-Restore sind hier nicht erfolgt.
