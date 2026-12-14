# Eigenständiger Folgeauftrag – DRA-Versionsvergleich

Christian Köhler – ursprünglicher Schöpfer, Projektgründer und Auftraggeber.

**Backlog / nicht zur Umsetzung freigegeben.** Kein Bestandteil der aktuellen
Bereitstellungsvorbereitung. Keine DRA-V1-/V2-Änderung vorgenommen.

Der in BUILD nachgewiesene bestehende numerische DRA-V2-Vergleich erkennt
1.0.4.dev1 gegenüber 1.0.3 bzw. 0.10.330 als Upgrade, kann aber
1.0.4.dev1 → 1.0.4 FINAL fälschlich als Downgrade behandeln. Ein Zahlenvergleich
ist kein ausreichender Vergleich einer PEP440-DEV-/FINAL-Folge. V1 und V2 samt
Produkt-, Loader- und Commitguards sind vor einem späteren Fix getrennt zu prüfen;
aus einem V2-Befund keinen ungeprüften identischen V1-Fehler ableiten.

Vorgeschlagener separater Auftrag: alle Vergleichs-/Update-/Installationspfade
inventarisieren; freigegebene Versionssemantik für stable, devN, alpha, beta, rc,
post und historische Projektversionen festlegen; Produktversion strikt von
Loaderrevision und Consumer-Vertragsversion trennen. Gleiche Version mit anderem
SHA oder Loader nicht still als identischer installierter Dateisatz behandeln.

Abnahmefälle mindestens: 1.0.3 < 1.0.4.dev1 < 1.0.4.dev2 < 1.0.4rc1 < 1.0.4;
abweichende 0.10.x-Historie, Gleichstand, ungültige/fehlende Werte, widersprüchliche
Produkt-/Loaderangaben, expliziter Rückfall und Repository-/Commitbindung.
Keine Abschwächung von Downgrade-, Quell-, Bestätigungs- oder Rollbackschutz.
Vorher Recovery; danach beide Engines, UI/Vorschau, Backup/Rückfall und bestehende
Projektkataloge prüfen. Auswirkungen auf andere DRA-Projekte gesondert abnehmen.

Bis dahin bei späterer FINAL-Promotion STOPP und bewusste Betreiberentscheidung,
wenn der bestehende Vergleich blockiert. Kein Versionstrick, kein Umgehen einer
Schranke und keine automatische FINAL-Promotion aus diesem DEV-Auftrag.
