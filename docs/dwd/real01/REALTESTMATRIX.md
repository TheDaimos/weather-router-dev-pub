# REAL-01 – nummerierte Bedienmatrix für Christian

Christian Köhler – ursprünglicher Schöpfer, Projektgründer und Auftraggeber.

**Noch nicht ausführen: HA-/Versions-/Installationsfreigabe fehlt.** Vorbereitete
synthetische Prüfungen sind gesondert im PREP-Bericht ausgewiesen. Für jede folgende
Realzeile Status, Zeit, Ergebnis und privaten Nachweis eintragen. Defaultstatus
sämtlicher Zeilen: **NICHT GEPRÜFT**. Normale Bedienung über bestehendes WeatherRouter
Lab; zusätzliche gültige WebSocket-Beispiele stehen im R12-Plan. Nicht bei jeder
Zeile neu installieren oder neu starten; eine gebündelte Sitzung plus gezielte
Persistenz-/Rückfallneustarts. Bei Regression sofort abbrechen.

| Nr. | Bedienung durch Christian nach separater Freigabe | Erwartung / privater Nachweis |
|---|---|---|
| 01 | Ziel in Verwaltungsoberfläche prüfen; VM-ID und HA-URL privat notieren | Ausschließlich DEV VM109, VM101 nicht öffnen |
| 02 | HA-Systeminformationen und DRA-V1/V2-Versionen lesen | HA/Python/CPU-Architektur passen zum geprüften Kandidaten; sonst STOPP |
| 03 | Installierten WR-Stand, Loader und Dateihashes sichern | Tatsächlicher Iststand, nicht nur Versionslabel, vollständig inventarisiert |
| 04 | Native vollständige HA-Sicherung erstellen, herunterladen; Schlüssel separat sichern | Config Entries, Optionen, Extensions, Cache/Ringpuffer/DRA und Dateien vollständig enthalten |
| 05 | Backup auf unabhängiges Medium kopieren, SHA256 vergleichen und isoliert wiederherstellen | Tatsächlicher Konfigurationsrestore bestanden, nicht bloß Backup vorhanden |
| 06 | Vorherige Provider-/Domain-/Profil-/Sidebar-/GBIF-/OPERA-Einstellungen privat speichern | Explizites AUS und leere Listen dokumentiert, keine Zugangsdaten öffentlich |
| 07 | Kandidaten-ZIP und CANDIDATE.json gegen SHA256SUMS prüfen | Geschützter Runtimecommit a93d1a8, alle 184 Komponenten identisch; später freigegebene DEV-Identität separat bestätigt |
| 08 | Bestehendes DRA-Projekt prüfen, `weather_router` beibehalten, passende öffentliche Quelle und exakten PREP-Commit wählen | Manifest aus genau diesem Commit, kein main, keine zweite konkurrierende Installation |
| 09 | DRA schreibgeschützt Vorschau erstellen, jede Zieländerung prüfen | Nur `/config/custom_components/weather_router`, keine fremden Providerprojekte/Storagepfade |
| 10 | Exaktes installiertes Rückfallpaket und dessen DRA-/Repositorybindung prüfen | Restore-ID, Paketquelle und unabhängiges Backup tatsächlich nutzbar; kein Umgehen von Repositoryprüfungen |
| 11 | Erst nach Betreiberfreigabe genau einen DRA-Weg entsperren und installieren | Backup vor Schreiben, Transaction-ID und vollständige Nachprüfung; anderer DRA-Weg bleibt gesperrt |
| 12 | Erforderlichen HA-Neustart bewusst bestätigen | Kein automatischer Neustart; Integration fehlerfrei geladen, kein Dependencyfehler |
| 13 | WR Lab und native HA-Seitenleiste öffnen, Istoptionen vergleichen | Richtiger Loader/Build, keine Mischinstallation, Sidebar-AUS bleibt AUS |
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
| 27 | Export2Git einmal mit bekannter und unbekannter Capability prüfen, Trace wechseln | Nummer nur registriert/historisch gültig; Rohtrace erhalten, Markierung nur am exportierten Trace, privates Archivziel korrekt |
| 28 | Einzelnen GBIF-, DWD-, NASA- und OPERA-Ausfall separat auf DEV simulieren | Unabhängige Quellen/Pollen/Mond funktionieren weiter; keine globale Abschaltung, HTTP/Timeout/Stale getrennt |
| 29 | Consumer-Reconnect und Cache-/Refresh-Handover beobachten, vorhandene Extensions prüfen | Unabhängige Datenwege/Optionen erhalten; unbekannte private Extensions ausdrücklich ungeprüft lassen |
| 30 | Weather Station Premium mit und ohne WR-Anbindung prüfen | Eigenständige Lauffähigkeit erhalten, keine WSP-/GR-/Aurora-Dateien verändern |
| 31 | Kontrollierten Paket-/Konfigurationsrückfall im isolierten DEV-Klon tatsächlich ausführen | Exakte vorherige Dateien und private Config Entries/Optionen nachweislich wiederhergestellt |
| 32 | Rückfallstand starten und erneut starten, Kernfunktionen erneut prüfen | Gleiche Identitäten/Optionen, DRA-Sicherungen intakt; kein bloß behaupteter Restore |
| 33 | Prüfprotokoll mit Restpunkten und privaten Nachweisen abnehmen | Kein PROD-/Merge-/Release-/DWD-Recht aus erfolgreicher DEV-Abnahme ableiten |

Privates Ergebnisformular pro Zeile: `Nr. / Datum-Zeit / bestanden-fehlgeschlagen-
nicht geprüft / beobachtetes Ergebnis / Nachweisdatei / notwendige Folgeaktion`.
Bei fehlender Abdeckung oder Live-Daten keinen Messwerttest als bestanden ausgeben;
Unavailable-Semantik getrennt und mit geeigneter kontrollierter Fixture prüfen.
