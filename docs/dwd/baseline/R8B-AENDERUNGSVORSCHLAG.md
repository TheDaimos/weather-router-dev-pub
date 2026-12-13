# R8b – unbekannte Capability: Untersuchung und minimaler Vorschlag

**Christian Köhler – ursprünglicher Schöpfer und Projektgründer.**

**Keine Runtime-Reparatur umgesetzt oder freigegeben.** Unverändert sind das
gesamte Routing-Diagnosefrontend, der gemeinsame Exporter und das Backend-
Archivformat. Die einzige Runtimeänderung dieser Iteration ist separat R4.

## Tatsächlich ausgeführte Gegenproben

`node scripts/dwd_baseline/r8b_counterprobe.cjs` lädt die echte, unveränderte
Frontendfunktion in einer isolierten VM mit synthetischen Kontrollen und einem
lokalen Exportfänger. Keine Git-Nachricht, kein WebSocket und kein reales Archiv
wird geschrieben. [R8B-COUNTERPROBES.json](R8B-COUNTERPROBES.json) enthält acht
Fälle mit unveränderter Originaltrace und unveränderter `meta.trace_id`:

| Fall | Beobachtung der bestehenden Runtime |
|---|---|
| Bekannte registrierte Capability | Archivnummer entspricht dem echten Katalog |
| Unbekannt, kein Discovery-Eintrag, keine alte Testnummer | Feld fehlt |
| Unbekannt im Discovery-Subset | UI-Platzhalter `NEU` wird archiviert |
| Unbekannt ohne Discovery, vorhandene alte numerische Testnummer | Alte Testnummer bleibt im kopierten Objekt erhalten |
| Unbekannt ohne Discovery, alte Testnummer `NEU` | `NEU` bleibt erhalten |
| Unbekannt mit Discovery und alter Testnummer | `NEU` überschreibt die alte Nummer |
| Bekannt mit alter Testnummer `NEU` | Aktuelle registrierte Nummer ersetzt den alten Wert |
| Manuelle Auswahl passt nicht zur Trace-Capability | Kein Export |

Die Untersuchung geht damit über die frühere Unknown-Fixture hinaus. Die
Originalfixture ohne unbekannten Discovery-Eintrag und ohne alte Testmetadaten
besteht weiterhin. R8a ändert nur den Vergleich der bekannten Katalognummer.

## Minimaler frontendseitiger Vorschlag – nicht implementiert

Nur in `_rdGitExport` des vorhandenen Diagnosemoduls:

1. Wie bisher nach der Übereinstimmung von manueller Auswahl und Trace-Capability
   die aktuelle Katalogzeile bestimmen.
2. `state.trace.test` wie bisher in ein **neues** Objekt kopieren. Alle sonstigen
   Testmetadaten erhalten; Originaltrace und `meta` niemals verändern.
3. Nur `capabilityUiNumber` im neuen Objekt löschen. Dies verhindert auch das
   Durchreichen einer alten Nummer, falls kein aktueller Katalogeintrag existiert.
4. Die Eigenschaft nur dann aus dem aktuellen Katalog setzen, wenn die Zeile
   registriert ist (`!unregistered`) und eine gültige dreistellige historische
   Nummer besitzt. Keine Capability-Nummer neu berechnen oder umnummerieren.
5. Den bestehenden Snapshot mit diesem Testobjekt an denselben Archivexporter
   übergeben. Sämtliche Trace-, Auswahl-, Status- und Archivzielschranken erhalten.

Dies wäre ein kleiner Eingriff in **eine Funktion**, keine neue Registry, kein
globaler Fallback und keine öffentliche Wetter-Consumer-Felderweiterung.
Eine konkrete Umsetzung benötigt weiterhin Christians Runtime-/Exportfreigabe.

## Grenzen und Kompatibilitätsentscheidung

- Das Feld fehlt bereits heute in zulässigen Exportfällen. Der Vorschlag
  verwendet diesen vorhandenen optionalen Zustand; keine neue Schema-ID oder
  ersatzweise erfundene Nummer. Bekannte historische Nummern bleiben unverändert.
- Bereits existierende Archive bleiben unverändert; **keine Migration und kein
  nachträgliches Umschreiben** alter `NEU`-/Nummernwerte. Auswertungen müssen
  historische Platzhalter als solche erkennen, nicht als Mess-/Capabilitynummer.
- Der Backend-Exporter übernimmt die Nummer zudem aus mehreren Metadatenquellen:
  `test.capabilityUiNumber`, numerischer `snapshot.test_id` oder
  `request.capability_ui_number` (`log_git_export.py`). Ein frontendseitiger Fix
  kann daher **keine universelle Garantie für sämtliche fremden Exportaufrufer**
  geben. Eine backendseitige Registry-/Formatvalidierung wäre ein eigener,
  weitergehender Vertrags-/Kompatibilitätsentscheid und ist nicht Teil dieses
  minimalen Vorschlags.
- Bestehende Wetter-Consumer-V1/V2-Verträge werden vom Vorschlag nicht verändert.
  Ob externe Diagnosewerkzeuge das optionale Nummernfeld anders voraussetzen,
  ist ohne deren gesonderte Prüfung nicht vollständig belegt. Keine pauschale
  Cross-Consumer-Realabnahme behaupten.

Vor einer Freigabe: bekannte/unbekannte/fehlende Zeile, Discovery-Reihenfolge,
alte numerische und nicht numerische Testmetadaten, Tracewechsel, Auswahlkonflikt,
Archivziel/Datenschutz und unveränderte Rohtrace prüfen. Im aktuellen Auftrag
bleibt R8b bei diesen Belegen und diesem Änderungsvorschlag.
