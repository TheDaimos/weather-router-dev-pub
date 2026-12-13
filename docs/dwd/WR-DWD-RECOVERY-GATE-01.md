# DAIMOS – WR-DWD-RECOVERY-GATE-01

**Christian Köhler – Auftraggeber und Projektinhaber.**

Der vollständige Detailauftrag stammt aus der Abstimmung zwischen Christian,
ChatGPT und Claude. Betreibertext vom 13.12.2026; dauerhaft hinterlegt in
`TheDaimos/weather-router-dev-pub`, Branch `feature/dwd-baseline-repair`.

## 1. Zielsetzung

Die bisherige, gemeinsam mit ChatGPT entwickelte WeatherRouter-Integration muss
vollständig erhalten und jederzeit wiederherstellbar bleiben. Christian und
ChatGPT müssen die Entwicklung unabhängig von Claude und Codex übernehmen und
bei Bedarf auf einen nachweislich funktionierenden Ausgangsstand zurückführen
können. Das Recovery-Gate ist Bestandteil der bereits freigegebenen Stufe 1
von WR-DWD-BASELINE-01.

## 2. Geschützte Referenzstände

| Referenz | Commit |
|---|---|
| WR 1.0.2 FINAL | `11ef4633` |
| WR 1.0.3 FINAL-Quellstand | `0cc6974341ca27d3fc59da145a9508e4af505855` |
| Privater Releasekandidat | `c88b95aae186fd518deeb87d7d3dd90a97b218d9` |
| Verbindliche öffentliche Arbeitsbasis | `4cd553e0140fe61e32a18b1802db6d46ce06f2ce` |
| DWD-Konzept vor Implementierung | `ef72976` |
| Historisches Referenzpaar | WR 0.10.320 / Loader 323 und GR 4.11.195 |

Alle Referenzen sind vor Beginn zu verifizieren und vollständig zu dokumentieren.
Private Referenzen dienen ausschließlich dem lesenden Vergleich. Keine
Übernahme privater Quelltexte in öffentliche Repositories.

## 3. RECOVERY-01 – Unabhängige Quellsicherung

- Vollständige PRE-CHANGE-Sicherung der Entwicklungsbasis.
- Git-Bundle einschließlich relevanter Historie und Referenzen erzeugen.
- Separates Quellcode-ZIP erstellen.
- SHA256-Prüfsummen für sämtliche Sicherungsartefakte erzeugen.
- Archivinhalt, Dateianzahl und Commit-Identität überprüfen.
- Verfügbare bisherige Installationspakete inventarisieren.
- Unabhängigen Sicherungsort dokumentieren.
- Sicherungsartefakte nicht ausschließlich im bearbeiteten Arbeitsbranch aufbewahren.
- Private Sicherungen niemals öffentlich ablegen.

Keine Zugangsdaten, Tokens, privaten Standortinformationen oder Diagnoseexporte
in öffentliche Sicherungsarchive aufnehmen.

## 4. RECOVERY-02 – Tatsächliche Wiederherstellungsprüfung

Die Wiederherstellbarkeit muss praktisch nachgewiesen werden.

- Separaten temporären Checkout erstellen.
- Wiederherstellung aus dem Git-Bundle durchführen.
- Quellcode-ZIP separat entpacken und überprüfen.
- Commit-, Tree- und Blob-Identitäten vergleichen.
- SHA256-Prüfsummen verifizieren.
- Alle 183 Runtime-Komponentenblobs mit der geschützten 1.0.3-Referenz vergleichen.
- Manifest, Loader, Providerregistrierung und Consumer-Verträge kontrollieren.
- Prüfen, ob die ursprüngliche Entwicklungs- und Testumgebung wiederhergestellt werden kann.
- Historische Testbaseline reproduzieren.

Die Wiederherstellungsprüfung benötigt noch keine grüne historische
Gesamtregression. Sie muss den ursprünglichen Zustand einschließlich der
bekannten 107 Testprobleme reproduzieren können. Keine Wiederherstellung auf
einem produktiv genutzten Branch oder Home-Assistant-System durchführen.

## 5. RECOVERY-03 – Wiederherstellungsleitfaden

Erstelle einen vollständigen, eigenständig nachvollziehbaren Recovery-Leitfaden.
Dieser muss mindestens enthalten:

- Repository- und Branch-Zuordnung.
- Vollständige Commit-Identitäten.
- Sicherungsdateien und SHA256-Prüfsummen.
- Sicherungsorte.
- Konkrete Git-Befehle zur Wiederherstellung.
- Wiederherstellung aus Git-Bundle und ZIP.
- Wiederherstellung eines einzelnen Moduls.
- Kontrollierte Rücknahme einzelner Entwicklungscommits.
- Vollständige Rückkehr zur geschützten Ausgangsbasis.
- Installations- und DRA-Rückfallverfahren.
- Nachgelagerte Integritäts- und Regressionstests.
- Bekannte Einschränkungen.

Die Dokumentation muss so vollständig sein, dass Christian und ChatGPT ohne
weitere Unterstützung von Claude oder Codex damit arbeiten können.

## 6. RECOVERY-04 – Schutz während der Entwicklung

- Kleine, eindeutig abgegrenzte und reversible Commits.
- Keine destruktiven Git-Operationen.
- Keine Force-Pushes auf geschützte Branches.
- Keine Löschung geschützter Referenzen.
- Keine Änderungen bestehender Releases oder Release-Tags.
- Separate Wiederherstellungspunkte vor größeren Arbeitspaketen.
- Kontinuierliche Ausführung des Preservation-Gates.
- Keine Vermischung von Baseline-Reparatur und DWD-Implementierung.
- Keine ungefragten Architekturänderungen oder Refactorings.

## 7. RECOVERY-05 – Home-Assistant-Bestandsschutz

Der Schutzumfang beschränkt sich nicht auf den Programmcode. Zu berücksichtigen
sind zusätzlich Config Entries, persistierte Einstellungen, Provider- und
Consumer-Konfigurationen, Cache- und Ringpufferstrukturen, lokale Extensions,
Datenformate, mögliche Migrationen, DRA-V1/V2-Installationsfähigkeit und
Rückfallfähigkeit auf vorherige Versionen.

Keine irreversible Datenmigration ohne eigenständigen Sicherungs- und
Rückfallmechanismus. Reale Tests ausschließlich auf HA DEV VM109 nach
entsprechender Freigabe. PROD VM101 bleibt vollständig unangetastet.
Nicht erreichbare Systeme oder nicht überprüfbare Laufzeitbereiche ausdrücklich
dokumentieren. Keine erfolgreiche Wiederherstellung behaupten, wenn sie nicht
tatsächlich geprüft wurde.

## 8. RECOVERY-06 – Notfallregel

Bei einer neu verursachten Regression, einer unerwarteten Vertragsänderung,
einer Beschädigung eines bestehenden Moduls oder einem nicht mehr zuverlässig
isolierbaren Fehler: **SOFORTIGER STOPP.**

- Keine weiteren Änderungen auf der beschädigten Grundlage.
- Ursache und betroffene Komponenten identifizieren.
- Letzten nachweislich funktionierenden Stand ermitteln.
- Kontrollierten Rückfall vorbereiten.
- Betreiber informieren.
- Rückfall zunächst in einer isolierten Umgebung prüfen.
- Geschützte Branches nicht eigenmächtig zurücksetzen.

## 9. Geschützte Funktionen

Sämtliche bisherigen Bestandsschutzregeln bleiben uneingeschränkt wirksam,
insbesondere OPERA einschließlich wissenschaftlicher Freigaben, RATE, DBZH,
ACRR und Ringpuffer; bestehender DWD-Provider; NASA GIBS, IMERG und Moon Trek;
Moon Engine einschließlich topozentrischer Mondentfernung; sämtliche übrigen
Provider; Consumer API V1/V2; GewitterRadar; Aurora; Weather Station Premium;
DRA V1/V2; Export2Git; Extensions; native Home-Assistant-Einstellungen;
persistierte Betreiberentscheidungen; Cache-, Routing-, Fallback- und
Fehlerisolationsmechanismen.

## 10. Repository-Grenzen

Ausschließlich `feature/dwd-baseline-repair` ist für diesen Auftrag vorgesehen.
Verbindliche Ausgangsbasis: `4cd553e0140fe61e32a18b1802db6d46ce06f2ce`.
Unverändert bleiben `feature/dwd-core`, `feature/wr103-release-check`, `main`,
bestehende Tags und Releases, private Entwicklungsbranches und PROD VM101.
Keine privaten GitHub Actions. Öffentliche CI ausschließlich in
`TheDaimos/weather-router-dev-pub`.

## 11. Verbindliche Abnahmematrix

| Prüfung | Abnahmekriterium |
|---|---|
| RECOVERY-01 | Unabhängige Sicherungsartefakte vorhanden |
| RECOVERY-02 | SHA256-Prüfsummen stimmen |
| RECOVERY-03 | Git-Bundle tatsächlich wiederhergestellt |
| RECOVERY-04 | Quellcode-ZIP tatsächlich wiederhergestellt |
| RECOVERY-05 | Geschützte Runtime vollständig identisch |
| RECOVERY-06 | Historische Testbaseline reproduzierbar |
| RECOVERY-07 | Recovery-Leitfaden vollständig |
| RECOVERY-08 | Geschützte Branches unverändert |
| RECOVERY-09 | Keine privaten Inhalte veröffentlicht |
| RECOVERY-10 | Laufzeit-Rückfallverfahren dokumentiert, tatsächlicher Prüfstatus eindeutig ausgewiesen |

Jeder Prüfpunkt erhält einen konkreten Nachweis und einen eindeutigen Status:
bestanden, fehlgeschlagen oder noch nicht geprüft.

## 12. Freigabestatus

Das Recovery-Gate ergänzt sämtliche bisherigen Aufträge. Es ersetzt weder das
Preservation-Gate noch das Regression-Gate.

**Stufe 1 von WR-DWD-BASELINE-01 ist freigegeben. Stufe 2 bleibt gesperrt.**

Nach Abschluss von Stufe 1 erfolgt der verbindliche STOPP mit vollständiger
Klassifikation der 107 historischen Testprobleme, Preservation-Gate,
Recovery-Nachweisen, Sicherungsreferenzen, SHA256-Prüfsummen, Reparaturplan und
abschließendem Prüfbericht. Erst nach ausdrücklicher Betreiberfreigabe darf
Stufe 2 beginnen. Die DWD-Kernimplementierung bleibt bis dahin zurückgestellt.

Bestandsschutz und Wiederherstellbarkeit haben Vorrang vor einer möglichst
schnellen grünen CI. Bitte jetzt mit der tatsächlichen Umsetzung von Stufe 1
einschließlich dieses Recovery-Gates fortfahren.

Christian Köhler – Auftraggeber und Projektinhaber

C.K. – Eine Idee weiter gedacht.
