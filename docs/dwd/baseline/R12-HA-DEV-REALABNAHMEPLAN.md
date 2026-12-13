# R12 – eigenständig ausführbare Realabnahme auf HA DEV VM109

Christian Köhler – ursprünglicher Schöpfer, Projektgründer und Auftraggeber.

**Plan, nicht ausgeführt. Tatsächliche Installation und Realabnahme benötigen
eine separate Betreiberfreigabe. PROD VM101 bleibt vollständig unangetastet.**
Die grüne lokale/öffentliche Quellprüfung ersetzt keine dieser Realprüfungen.

## 1. Privates Prüfprotokoll und Identität vorbereiten

Christian bestätigt vor Beginn anhand der tatsächlichen Verwaltungsoberfläche,
dass Zielinstanz und gegebenenfalls VM-Snapshot **VM109 DEV** sind. Keine Zieladresse
aus Chat-Erinnerung verwenden. Bei Unklarheit abbrechen, VM101 nicht öffnen.
Ein Wartungsfenster, Betreiberfreigabe und erreichbaren unabhängigen Rückfallzugang
festhalten. Alle folgenden Eingriffe sind ausschließlich die spätere freizugebende
DEV-Abnahme. Kein automatischer Wechsel auf ein anderes System bei Fehlern.

Privates Protokoll mit Prüf-ID, Uhrzeit, Tester, Ist-/Sollwert, Nachweisdatei,
Status `bestanden / fehlgeschlagen / nicht geprüft` führen. Reale Standorte,
Entities, Config-Entry-IDs, Zugangsdaten, Screenshots und Diagnoseexporte ausschließlich
privat beziehungsweise in `TheDaimos/Project-Log-And-Export@main` nach dessen
Schutzregeln ablegen, niemals im öffentlichen Quellrepository. In diesem Plan
keine realen IDs oder Messwerte vorgeben.

## 2. Tatsächlich installierte Basis sichern – vor jeder Änderung

1. Installierte HA-Core-/Supervisor-/OS-Version, Installationsart, Pythonversion,
   WeatherRouter-Integration, Manifest-, Backend-, Loader-/Frontendidentität und
   DRA-V1/V2-Versionen erfassen. Quell-/Dateihashes der **tatsächlich installierten**
   Runtime sichern; gleiche sichtbare Produktversion beweist keinen gleichen Code.
2. Installierte GewitterRadar-/Aurora-Versionen und Consumerprofile, Extensions,
   native HA-Seitenleiste, Integrations-/Entitätsidentitäten und aktuelle Startlogs
   erfassen. Operatoroptionen einschließlich ausdrücklicher AUS-Entscheidungen,
   leerer Listen, OPERA-Opt-ins, GBIF-Zustimmung und Sidebar-AUS privat exportieren.
3. Vollständiges natives HA-Backup erzeugen und herunterladen. Config Entries,
   Options-/Storagebestand, `custom_components`, Extensions, persistente Cache-/
   Ringpuffer-/DRA-Strukturen müssen abgedeckt sein. Backupumfang tatsächlich prüfen;
   fehlende externe Pfade separat sichern. Verschlüsselungs-/Wiederherstellungsschlüssel
   unabhängig privat sichern, ohne sie in Prüfprotokolle/Quellarchive zu schreiben.
4. Falls die Betreiberumgebung es unterstützt, zusätzlich einen ausdrücklich
   VM109 zugeordneten vollständigen VM-Snapshot mit Rückfallzugang vorbereiten.
   Ein Snapshot ersetzt das heruntergeladene HA-/Konfigurationsbackup nicht.
5. Exaktes installiertes Installationspaket und dessen Quellen/Hash sichern.
   Nicht aus einer ähnlichen Version rekonstruieren. DRA-Kanalzuordnung, Paket-
   Hash und gegebenenfalls bisherige private Erweiterungen dokumentieren.
6. Sicherungen auf ein physisch unabhängiges Medium kopieren und dort erneut
   hashen. Beispiel auf dem Betreiber-PC, mit tatsächlich vorhandenen privaten
   Dateipfaden, ohne Platzhalter als Nachweis auszugeben:

   ```powershell
   $wrDevBackup = Read-Host 'Vollständiger Pfad des heruntergeladenen DEV-Backups'
   Get-Item -LiteralPath $wrDevBackup | Select-Object Name, Length, LastWriteTime
   Get-FileHash -LiteralPath $wrDevBackup -Algorithm SHA256
   ```

**Gate vor Installation:** Originalbackup lesbar, Schlüssel vorhanden, Kopie
nachgewiesen und tatsächlicher Restore in einem isolierten, nicht öffentlich
erreichbaren DEV-Klon erfolgreich. Doppelte Automationen/Benachrichtigungen und
Produktionsnetzzugriffe im Klon vorher ausschließen. Nach Restore tatsächlich
Config Entries, Optionen und Dateihashes vergleichen; „Backup erstellt“ allein
ist kein Wiederherstellungsnachweis. Wenn kein isoliertes Restoreziel verfügbar
ist, hier `nicht geprüft` eintragen und Installation zunächst zurückstellen.

## 3. Installationskandidat und DRA vorab prüfen

Den im [R12-Prüfbericht](R12-PRUEFBERICHT.md) benannten exakten geprüften Codecommit
als Quelle verwenden. Bestehende Installations-/DRA-Spezifikation und Paketstruktur
prüfen; normale GitHub-Quellarchive oder Recovery-Transfer-ZIPs sind **keine**
installierbaren HA-Pakete. Dieser R12-Auftrag erzeugt keine neue Produktversion
oder Releasefreigabe. Ein späterer tatsächlicher Installationskandidat muss separat
eindeutig versioniert, gebaut, gehasht und freigegeben werden; alte Release-Tags
und Kanalmetadaten nicht überschreiben.

Vor Transfer: vollständiger Paketdateisatz, Manifest/Abhängigkeiten, Loader-/Frontend-
Identität, Branding/Legal, Datenschutz, keine privaten Konfigurationen, keine alten
Mischdateien. DRA V1 und V2 getrennt auf unterstützten vorhandenen DEV-Testpfaden
prüfen: Paket erkannt, Hash/Version korrekt, Zielpfad korrekt, atomarer Austausch,
Fehler bei ungültigem Paket ohne Beschädigung der bisherigen Installation.
Gibt es nur einen DRA-Pfad, den anderen ausdrücklich `nicht geprüft` lassen.
Keine unbestätigten DRA-Endpunkte oder Kommandos erfinden.

## 4. Native Integration, Start und Neustart

Nach separater Freigabe den geprüften vollständigen Kandidaten ausschließlich
über den bestehenden freigegebenen DEV-Installationsweg installieren. Integrations-
und Entitätsidentitäten erhalten; keine zweite Integration als scheinbare Migration
anlegen. Config Entries und gespeicherte Optionen vor/nach Installation vergleichen.

Einmal regulär HA neu starten, vollständiges Hochlaufen beobachten, anschließend
einen zweiten regulären Neustart durchführen. Prüfen: keine Import-/Dependencyfehler,
Integration geladen, keine wiederholten Konfigurationsdialoge, keine verlorenen
Optionswerte, keine ungefragte Provider-/Domain-/Sidebaraktivierung. Native HA-
Seitenleiste entsprechend gespeicherter Option vorhanden beziehungsweise verborgen.
Verhinderten DRA-Transfer und fehlgeschlagenen Start getrennt protokollieren.

## 5. Administrative und Consumer-Prüfungen

Im authentifizierten **DEV-Adminbrowser** die vorhandene WeatherRouter-Lab-
Routingseite öffnen und zunächst nur lesend Istzustände protokollieren. Für gezielte
WebSocket-Gegenproben kann im tatsächlich bestätigten DEV-Browserkontext das gleiche
`hass.callWS` verwendet werden, das auch die vorhandene Oberfläche nutzt. Keine
Tokens in die Konsole, keine fremden Codefragmente aus unbekannten Quellen:

```javascript
const wrDevHa = document.querySelector('home-assistant')?.hass;
if (!wrDevHa) throw new Error('Bestätigter HA-DEV-Browserkontext fehlt');
await wrDevHa.callWS({type:'weather_router/consumer/discovery'});
await wrDevHa.callWS({type:'weather_router/routing_settings'});
```

Antworten privat sichern. Discovery-Vertragsversion und tatsächlich angebotene
Capabilities prüfen. Einen normalen nicht administrativen Testbenutzer zusätzlich
verwenden: öffentliche erlaubte Consumeraufrufe zulässig, administrative Settings-
Updates/Taxonsuche abgelehnt. Keine Profile durch Weglassen vorgeschriebener
Consumeridentität umgehen. Vorherigen Profilbestand sichern und danach unverändert
wiederherstellen; nur temporäre eindeutig benannte Testprofile verwenden.

### GBIF: Zustimmung und Netzwerknachweis

- Bestehender Entry ohne ausdrückliche Zustimmung sowie frischer isolierter
  Testentry: allgemeine Provider-/Domainlisten dürfen GBIF nicht autorisieren.
  Vorhandene Adminfunktion und V1-Resolve blockiert; keine GBIF-Netzanfrage.
- „GBIF ausdrücklich erlauben“ aktivieren, speichern, Seite neu öffnen und HA
  regulär neu starten. Zustimmung bleibt erhalten. Router, biologischen Fachbereich
  und GBIF zusätzlich gezielt aktivieren; erst jetzt zulässigen Abruf auslösen.
- Beispiel nach ausdrücklicher Freigabe, ohne private Koordinaten:

  ```javascript
  await wrDevHa.callWS({type:'weather_router/consumer/resolve',contract_version:1,
    capability:'biological_hazards.occurrence.lion.density',
    context:{type:'global'},time:{mode:'latest'}});
  await wrDevHa.callWS({type:'weather_router/biological_taxon_layer',scientific_name:'Panthera leo'});
  ```

- Zustimmung widerrufen, erneut abrufen, erneut starten: keine neue GBIF-Anfrage
  und kein neuer zulässiger Deskriptor. Router-AUS, Provider-AUS, Fachbereich-AUS,
  leere Listen und restriktives Profil jeweils separat prüfen, dann exakt alte
  Entscheidungen wiederherstellen. Profil darf fehlende globale Freigabe oder
  Zustimmung nicht ergänzen. Ungültiger Zustimmungswert wird ohne Optionsverlust
  abgelehnt; keine `.storage`-Manipulation auf laufendem HA.
- Netzwerkbeleg mit DEV-Diagnose-/Proxyprotokoll getrennt von bereits laufenden
  Browserkachelrequests erfassen. Bereits ausgegebene öffentliche GBIF-URLs sind
  extern nicht widerrufbar. Ein gesperrter neuer Quellenabruf muss null neue
  GBIF-Matchrequests erzeugen. Fremde private Direktimplementierungen gesondert
  inventarisieren; keine universelle Garantie für deren eigene HTTP-Aufrufe.

### Andere Provider, Mond und Consumer

| Prüfgebiet | Tatsächliche Realprüfung und Annahmekriterium |
|---|---|
| DWD | Bestehendes Radar, Satellit/WMS, Warnungen und Coverage/Masken abrufen; Cache-first/Refresh und progressive unabhängige Bereitstellung wie vor Installation |
| OPERA | RATE/DBZH/ACRR nur bei bestehender wissenschaftlicher Freigabe; gespeicherte Opt-ins unverändert, Ringpuffer/Masken/authentifizierte Kacheln erhalten; Metadatenobjekte verleihen keine neue Rasterautorität |
| OPERA-Zeitgrenzen | 1650 s gültig, 1651 s stale, maximal 3600 s Weiterbereitstellung anhand kontrollierter DEV-Fixtures prüfen; keine echten Zeiten oder Ressourcen für einen grünen Test umetikettieren |
| NASA | GIBS/IMERG/Moon Trek entsprechend vorhandener Freigabe und Abdeckung; unabhängige Kachel-/Refreshpfade erhalten |
| Mond | Moon-WebSocket V1 mit tatsächlichen DEV-Koordinaten privat prüfen: Phase/Beleuchtung/Alter/Zyklus, Auf-/Untergang, IANA-Zeitzone/DST, topozentrische Entfernung; Kontrollwerte/Referenzzeit dokumentieren |
| GewitterRadar | Bestehende WR-V1/V2-Anbindung, Radar-/Wind-/Temperatur-/Synoptikfunktionen, Eye/Menü/Touch, vorhandene Kacheln und nahtloser Austausch; kein neuer 900-s-Freshnessfilter |
| Aurora | Vorhandene Beobachtungs-/Prognosepfade, Mess-/Gültigkeitszeit und Darstellung unverändert; Quellenfehler isoliert |
| Weather Station Premium | Bestehende Consumeranbindung prüfen; eigenständige Nutzung ohne WR bleibt erhalten, kein WSP-Code ändern |
| Extensions | Vorhandene registrierte Erweiterungen laden, Routingbenachrichtigung, eigene Optionen und Namespace erhalten; nicht erreichbare private Erweiterungen als ungeprüft ausweisen |
| Export2Git | Tatsächlicher Trace, manuelle Auswahl und Capability stimmen überein; Diagnosebutton markiert nur exportierten Trace. Bekannte historische Nummer korrekt, unbekannte Capability ohne erfundene Nummer; privates Archivziel/Datenschutz und unveränderter Rohtrace nachweisen |

Consumer V2 nur für dort tatsächlich unterstützte Produkte aufrufen; keine
GBIF-V2-Capability erfinden. Prüffälle aus den unveränderten Consumer-Verträgen
und tatsächlicher Discovery übernehmen. Fehlende Live-Daten sind kein bestandener
Messwerttest; Abdeckung/Unavailable korrekt ausweisen und mit geeigneter separater
kontrollierter Fixture die Fehlerbehandlung testen.

## 6. Fehlerisolation und Erhaltung des laufenden Bestands

Nur in der freigegebenen isolierten DEV-Prüfumgebung einzelne Quellen kontrolliert
mit Timeout, HTTP-Fehler, fehlenden und veralteten Daten prüfen. Keine globale
Internetblockade als angeblicher einzelner Providertest. Jeweils die anderen
Provider gleichzeitig weiter abrufen und deren Antwortzeiten mit der privaten
Vorhermessung vergleichen: GBIF-Ausfall darf Pollen/DWD/OPERA/NASA/Mond nicht
blockieren; DWD-, NASA- und OPERA-Ausfall dürfen die jeweils unabhängigen Quellen
nicht deaktivieren. Vorhandene Fault-Injection ausschließlich in dokumentiertem
DEV-Umfang einsetzen und anschließend entfernen.

Cachetreffer, Refresh, Reconnect, bestehende Kacheln während Ersatzbeschaffung,
Wind/Temperatur/Synoptik und Mondfehler getrennt prüfen. Keine gemeinsame
Cacheinvalidierung oder Optionsänderung als Nebenwirkung zulassen. Fehlgeschlagene
unabhängige Funktion → sofortiger fachlicher STOPP, Diagnose sichern, Rückfall starten.

## 7. Tatsächlicher Rückfall und Konfigurationsrestore

Den Rückfall nicht nur beschreiben: in isoliertem DEV-Klon das exakte vorher
gesicherte Paket samt vollständig gesicherter Konfiguration wiederherstellen.
Bestehenden DRA-Rückfallweg beziehungsweise natives HA-Backup verwenden, keine
ungeprüfte Mischung einzelner Dateien. Danach HA starten und erneut starten.

Config-Entry-/Entitätsidentitäten, sämtliche persistierten Optionen einschließlich
AUS/Leerlisten/Sidebar/Profile, Extensions, Cache-/DRA-Daten sowie installierte
Dateihashes mit der privaten Vorherinventur vergleichen. Provider-/Consumer- und
GR-/Aurora-/Mond-Smoketests erneut ausführen. **Erst tatsächliche Übereinstimmung
als Restore bestanden markieren.** Falls ältere Rückfallruntime keine GBIF-Schranke
hat, GBIF vorher gezielt deaktivieren und diese bewusste Entscheidung separat
sichern; andere Provider unverändert lassen. Keine automatische Zustimmungsmigration.

## 8. Abschlussprotokoll und STOPP

Für jeden Abschnitt Nachweis und Status ausfüllen. Zusammenstellen: explizite
DEV-Freigabe, installierter Ausgangs-/Kandidaten-/Rückfallstand mit hashes,
HA-/DRA-Versionen, private Backup-/Restorebelege, Optionenvergleich, Fehlerfälle,
Consumer-/Providerergebnisse und offene Einschränkungen. Redigierte öffentliche
Zusammenfassung enthält keine privaten IDs, Koordinaten, Tokens oder Exporte.

Christian bewertet die tatsächlichen Realergebnisse. Auch erfolgreiche DEV-Abnahme
autorisiert noch keine PROD-Installation, keinen Merge/Release oder DWD-Kern.
**Aktueller Ausführungsstatus aller Realprüfungen: NICHT GEPRÜFT / NICHT INSTALLIERT.**
