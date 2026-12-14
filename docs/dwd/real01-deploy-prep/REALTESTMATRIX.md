# REAL-01 – 33 Realtestschritte für den privaten deploy/dev-Kanal

Christian Köhler – ursprünglicher Schöpfer, Projektgründer und Auftraggeber.

**NICHT AUSGEFÜHRT. Installation und Neustarts benötigen eigene Freigabe.**
Ziel ausschließlich HA DEV VM109. Alle 33 Zeilen stehen auf **NICHT GEPRÜFT**.
Quelle ausschließlich das bestehende private Projekt `TheDaimos/weather-router-dev`,
Kanal `deploy/dev`, Manifest `deploy-relay.json`, Projekt-ID `weather_router`.
Der private Kanal enthält derzeit noch 0.10.330/Loader333. Erst nach separat
genehmigter Übertragung den neu verifizierten privaten Commit als
`PRIVATE_TRANSFER_SHA` eintragen. Platzhalter oder öffentlichen BUILD-SHA nicht
als bereits bereitgestellten privaten Commit verwenden.

V1: HA Einstellungen → Geräte & Dienste → Deploy Relay → bestehendes WeatherRouter-
Projekt → „Quelle und Version“ / „Vorschau“. V2: bestehendes DRA-DEV-Panel →
WeatherRouter → Quellstand aktualisieren → Vorschau. Genau einen Schreibweg wählen;
anderer bleibt gesperrt. Abweichende UI/Engineversionen erst klären. Keine Secrets
oder realen Ortsdaten im öffentlichen Prüfbericht. Privat pro Zeile Status, Zeit,
Beobachtung, Nachweisdatei und Folgeaktion protokollieren. Bei Regression stoppen.

| Nr. | Bedienung durch Christian nach separater Freigabe | Erwartung / privater Nachweis |
|---|---|---|
| 01 | Ziel in Verwaltungsoberfläche prüfen; VM-ID und HA-URL privat notieren | Ausschließlich DEV VM109, VM101 nicht öffnen |
| 02 | HA-Systeminformationen und tatsächlich installierte DRA-V1/V2-Versionen lesen; Python/CPU/HA-Version privat notieren | Kandidatenabhängigkeiten und native OptionsFlowWithReload-Unterstützung auf diesem System prüfen; synthetische Engineversion ist kein Beweis für VM109 |
| 03 | Installierten WR-Stand, Loader, DRA-Quell-SHA und vollständige Integrationsdateiliste mit Hashes exportieren; lokale Ergänzungen markieren | Tatsächlicher Iststand gesichert; nicht annehmen, dass installiertes WR dem privaten Remote850c3542 entspricht |
| 04 | Native vollständige HA-Sicherung erstellen, herunterladen; Schlüssel separat sichern | Config Entries, Optionen, Extensions, Cache/Ringpuffer/DRA und Dateien vollständig enthalten |
| 05 | Backup auf unabhängiges Medium kopieren, SHA256 vergleichen und isoliert wiederherstellen | Tatsächlicher Konfigurationsrestore bestanden, nicht bloß Backup vorhanden |
| 06 | Vorherige Provider-/Domain-/Profil-/Sidebar-/GBIF-/OPERA-Einstellungen privat speichern | Explizites AUS und leere Listen dokumentiert, keine Zugangsdaten öffentlich |
| 07 | DEV-ZIP, CANDIDATE.json und SHA256SUMS aus BUILD vergleichen; jeden Runtimehash gegen den freigegebenen privaten Transfer prüfen | 1.0.4.dev1 / Loader334, ZIP-SHA a239564b9cd2c048d28e984dea6d25de62fbb7ba01d97324e8b65e81e553e664; exakt 184 BUILD-Dateien, kein Rebuild |
| 08 | Bestehendes DRA-Projekt öffnen, private Repositorybindung und gespeicherten privaten Lesezugang kontrollieren; Quelle deploy/dev aktualisieren | TheDaimos/weather-router-dev, weather_router, deploy-relay.json, auf PRIVATE_TRANSFER_SHA aufgelöst; keine öffentliche Quelle, kein main, kein zweites Projekt |
| 09 | DRA gesperrt lassen und frische Nur-Lese-Vorschau öffnen; Version, Loader, SHA und jede Zieländerung prüfen | Nur /config/custom_components/weather_router; 184 Kandidatendateien; keine .storage-/Extension-/fremden Integrationspfade, lokale Zusatzdateien vorher geklärt |
| 10 | Exaktes altes Installationspaket, alte private Repository-/Projektbindung, DRA-Backup-ID und natives vollständiges HA-Backup prüfen | Rückfall auf tatsächlich installierten Stand vorbereitet; V1 interner Rollback ist kein manueller Restoreknopf, V2 Backups repo-gebunden |
| 11 | Erst nach gesonderter Installationsfreigabe genau einen DRA-Weg bewusst entsperren; Vorschau erneut lesen und Installation bestätigen | PRIVATE_TRANSFER_SHA und 1.0.4.dev1/Loader334; Backup vor Schreiben, Transaction-ID und vollständige Nachprüfung abwarten; keine automatische Folgeinstallation |
| 12 | Nach erfolgreicher Datei-Nachprüfung den von DRA verlangten HA-Neustart bewusst über HA Einstellungen → System bestätigen | Keine automatische Neustartfreigabe; nach Start keine Abhängigkeits-/Integrationsfehler, alle 184 Runtimehashes richtig |
| 13 | WR Lab öffnen, Browser bei Bedarf kontrolliert neu laden; Backend/Manifest/Loader und native HA-Seitenleiste vergleichen | 1.0.4.dev1/1.0-loader-334 und Cache real01-dev1-loader334; historische FINAL-Texte in mitgelieferten Hilfeseiten sind keine Buildidentität; Sidebar-AUS bleibt AUS |
| 14 | Consumer-Discovery und Capabilityinventar abfragen | Vertragsversionen unverändert, 39/283/230 genehmigte Identitäten, OPERA-Metadaten nicht numerisch |
| 15 | DWD-Radar, WMS/Satellit und Warnungen in bestehendem Consumer öffnen | Bestehende Masken/Coverage, Cache-first und progressive unabhängige Bereitstellung erhalten |
| 16 | OPERA entsprechend bisheriger Freigabe öffnen | RATE/DBZH/ACRR/Ringpuffer nur genehmigt; keine neue Wissenschaftsfreigabe, Masken/authentifizierte Kacheln erhalten |
| 17 | OPERA-Zeitgrenzen mit kontrollierten DEV-Fällen prüfen | 1650 s gültig, 1651 s stale, maximal 3600 s Weiterbereitstellung; keine manipulierten Livezeiten |
| 18 | NASA GIBS/IMERG/Moon Trek entsprechend vorhandener Freigabe öffnen | Bestehende Layer/Freigaben unabhängig von DWD/OPERA verfügbar |
| 19 | GewitterRadar bestehend benutzen: Radar, Wind, Temperatur, Synoptik, Eye/Menü/Touch | Vorhandene Kacheln bleiben bis gültigem Ersatz, kein neuer 900-s-Filter |
| 20 | Aurora öffnen, Beobachtungs- und Prognosezeiten vergleichen | Mess-/Gültigkeitszeiten und Darstellung unverändert, keine Zeitvermischung |
| 21 | Mondanzeige und Moon-WebSocket V1 mit privatem DEV-Ort prüfen | Phase/Beleuchtung/Alter/Zyklus, Auf-/Untergang, IANA/DST und topozentrische Entfernung plausibel gegen Referenz |
| 22 | Ohne GBIF-Zustimmung allgemeinen Provider/Domain aktiv lassen, Adminsuche und Consumerabruf versuchen | Unavailable/Eligibility-Sperre, null neue GBIF-Quellenabrufe; alte Listen gewähren keine Zustimmung |
| 23 | „GBIF ausdrücklich erlauben“ speichern; zulässigen Admin- und Consumerabruf durchführen | Nur bei Router+Fachbereich+Provider+Zustimmung+Profil zulässig; echte Quellennutzung privat protokolliert |
| 24 | Zustimmung widerrufen, erneut abrufen; Provider-/Domain-/Router-AUS und Leerlisten getrennt prüfen | Keine neuen GBIF-Requests; andere Dienste unverändert; alte bereits ausgegebene öffentliche URLs nicht als neue Quellenabrufe zählen |
| 25 | Restriktives Profil und Profil ohne globale GBIF-Freigabe verwenden; nicht administrativen Benutzer prüfen | Profil kann nichts aktivieren; Adminoperationen für Nichtadmin abgelehnt |
| 26 | Regulär neu starten und Einstellungen erneut lesen | Consent/Widerruf, AUS-/Leerlistenentscheidungen, Profile und Sidebar unverändert persistent |
| 27 | Export2Git mit bekannter und unbekannter Capability prüfen, Trace wechseln; vor Export den bestehenden privaten Zielort kontrollieren | Markierung nur am tatsächlich exportierten Trace, keine erfundene Nummer; reale Diagnose ausschließlich TheDaimos/Project-Log-And-Export@main, keine Standortdaten öffentlich |
| 28 | Einzelnen GBIF-, DWD-, NASA- und OPERA-Ausfall separat auf DEV simulieren | Unabhängige Quellen/Pollen/Mond funktionieren weiter; keine globale Abschaltung, HTTP/Timeout/Stale getrennt |
| 29 | Consumer-Reconnect und Cache-/Refresh-Handover beobachten, vorhandene Extensions prüfen | Unabhängige Datenwege/Optionen erhalten; unbekannte private Extensions ausdrücklich ungeprüft lassen |
| 30 | Weather Station Premium mit und ohne WR-Anbindung prüfen | Eigenständige Lauffähigkeit erhalten, keine WSP-/GR-/Aurora-Dateien verändern |
| 31 | Im isolierten VM109-Testklon genehmigten Rückfall tatsächlich durchführen: passende V2-Projektsicherung oder V1 altes Paket/native Sicherung; zugehörige Config Entries/Optionen nativ restaurieren | Tatsächliche vorherige Dateihashes und gespeicherte Einstellungen wiederhergestellt; GBIF vor Rückkehr zu Code ohne Consent-Schranke gezielt gesperrt; keine Live-.storage-Handänderung |
| 32 | Rückfallstand bewusst starten und erneut starten; Loader, Optionen, Sidebar, Extensions, Provider und Consumer vergleichen | Identitäten/Optionen entsprechen gesichertem Iststand, DRA-Sicherungen intakt; privaten Kanal nicht automatisch zurücksetzen und dev1 nicht ungefragt erneut installieren |
| 33 | Prüfprotokoll mit Restpunkten und privaten Nachweisen abnehmen | Kein PROD-/Merge-/Release-/DWD-Recht aus erfolgreicher DEV-Abnahme ableiten |

Privates Ergebnisformular pro Zeile: `Nr. / Datum-Zeit / bestanden-fehlgeschlagen-
nicht geprüft / beobachtetes Ergebnis / Nachweisdatei / notwendige Folgeaktion`.
Bei fehlender Abdeckung oder Live-Daten keinen Messwerttest als bestanden ausgeben;
Unavailable-Semantik getrennt und mit geeigneter kontrollierter Fixture prüfen.
