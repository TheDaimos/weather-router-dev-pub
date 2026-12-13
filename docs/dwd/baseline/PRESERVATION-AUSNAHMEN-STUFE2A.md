# Einzelne Preservation-Ausnahmen – S2-02

**Christian Köhler – Auftraggeber und ursprünglicher Projektgründer.**

Freigabe: [AUFTRAG-STUFE2A.md](AUFTRAG-STUFE2A.md). Genau 21 alte Testdateien, keine Runtime-/Vertragsdatei.
Der unveränderliche PRE-CHANGE-Anker bleibt unangetastet. Die ergänzende JSON-Liste ist selbst über einen LF-kanonischen SHA256 im Gate verankert.
Pro Eintrag sind Ausgangsblob, genehmigter Zielblob/-SHA256, Autorisierung, betroffene Testidentitäten, Grund und Gegenproben hinterlegt.
Andere Inhalte, Git-Modi, Indexblobs und weitere Dateien bleiben gesperrt. Kein Präfix für alle Testdateien freigegeben.

| Datei | Einzelgrund | Betroffene Versionsprüfungen |
|---|---|---:|
| `tests/wr_public_version_contract.py` | Gemeinsamer Helper: manifestbasierter Backend-Ausdruck, Produkt-/API-Trennung, Lab-/Loadergleichheit, geschützte Mindestgeneration. | 33 |
| `tests/test_p3_hail_implementation.py` | Nur dedizierte Versionsmethode auf gemeinsamen Manifest-/Identitätshelper umgestellt; alle übrigen AST-Knoten unverändert. | 1 |
| `tests/test_p3_hail_static_acceptance.py` | Nur dedizierte Versionsmethode auf gemeinsamen Manifest-/Identitätshelper umgestellt; alle übrigen AST-Knoten unverändert. | 1 |
| `tests/test_p3_supercell_implementation.py` | Nur dedizierte Versionsmethode auf gemeinsamen Manifest-/Identitätshelper umgestellt; alle übrigen AST-Knoten unverändert. | 1 |
| `tests/test_p3_supercell_static_acceptance.py` | Nur dedizierte Versionsmethode auf gemeinsamen Manifest-/Identitätshelper umgestellt; alle übrigen AST-Knoten unverändert. | 1 |
| `tests/test_p3_tornado_implementation.py` | Nur dedizierte Versionsmethode auf gemeinsamen Manifest-/Identitätshelper umgestellt; alle übrigen AST-Knoten unverändert. | 1 |
| `tests/test_p3_warn_implementation.py` | Nur dedizierte Versionsmethode auf gemeinsamen Manifest-/Identitätshelper umgestellt; alle übrigen AST-Knoten unverändert. | 1 |
| `tests/test_p3_windhaz_implementation.py` | Nur dedizierte Versionsmethode auf gemeinsamen Manifest-/Identitätshelper umgestellt; alle übrigen AST-Knoten unverändert. | 1 |
| `tests/test_p3_windhaz_static_acceptance.py` | Nur dedizierte Versionsmethode auf gemeinsamen Manifest-/Identitätshelper umgestellt; alle übrigen AST-Knoten unverändert. | 1 |
| `tests/test_p4_flood_implementation.py` | Nur dedizierte Versionsmethode auf gemeinsamen Manifest-/Identitätshelper umgestellt; alle übrigen AST-Knoten unverändert. | 1 |
| `tests/test_p4_flood_static_acceptance.py` | Nur dedizierte Versionsmethode auf gemeinsamen Manifest-/Identitätshelper umgestellt; alle übrigen AST-Knoten unverändert. | 1 |
| `tests/test_p4_quake_implementation.py` | Nur dedizierte Versionsmethode auf gemeinsamen Manifest-/Identitätshelper umgestellt; alle übrigen AST-Knoten unverändert. | 1 |
| `tests/test_p4_quake_static_acceptance.py` | Nur dedizierte Versionsmethode auf gemeinsamen Manifest-/Identitätshelper umgestellt; alle übrigen AST-Knoten unverändert. | 1 |
| `tests/test_p4_tropical_implementation.py` | Nur dedizierte Versionsmethode auf gemeinsamen Manifest-/Identitätshelper umgestellt; alle übrigen AST-Knoten unverändert. | 1 |
| `tests/test_p4_tropical_static_acceptance.py` | Nur dedizierte Versionsmethode auf gemeinsamen Manifest-/Identitätshelper umgestellt; alle übrigen AST-Knoten unverändert. | 1 |
| `tests/test_p4_tsunami_implementation.py` | Nur dedizierte Versionsmethode auf gemeinsamen Manifest-/Identitätshelper umgestellt; alle übrigen AST-Knoten unverändert. | 1 |
| `tests/test_p4_tsunami_static_acceptance.py` | Nur dedizierte Versionsmethode auf gemeinsamen Manifest-/Identitätshelper umgestellt; alle übrigen AST-Knoten unverändert. | 1 |
| `tests/test_p4_volcano_implementation.py` | Nur dedizierte Versionsmethode auf gemeinsamen Manifest-/Identitätshelper umgestellt; alle übrigen AST-Knoten unverändert. | 1 |
| `tests/test_p4_volcano_static_acceptance.py` | Nur dedizierte Versionsmethode auf gemeinsamen Manifest-/Identitätshelper umgestellt; alle übrigen AST-Knoten unverändert. | 1 |
| `tests/test_p5_pollen_implementation.py` | Nur dedizierte Versionsmethode auf gemeinsamen Manifest-/Identitätshelper umgestellt; alle übrigen AST-Knoten unverändert. | 1 |
| `tests/test_p5_pollen_static_acceptance.py` | Nur dedizierte Versionsmethode auf gemeinsamen Manifest-/Identitätshelper umgestellt; alle übrigen AST-Knoten unverändert. | 1 |

13 weitere alte Versionsmethoden verwenden bereits diesen Helper und benötigen keine eigene Dateiausnahme. Zusammen werden genau die 33 klassifizierten Versionsidentitäten repariert.
Historische Mindeststände werden als volle Versionstupel geprüft, nicht mehr als Patch-Untergrenze über verschiedene Produktlinien. Loader-Mindestprüfungen bleiben erhalten.
Die neue AST-Gegenprobe schützt sämtliche anderen Testmethoden, Setup-Logik, Datenkonstanten und ursprünglichen Methodenidentitäten der 20 direkt geänderten Dateien.
Negative Tests: inkonsistente/fehlende/doppelte Angaben, hardcodiertes Backend, falsche Produkt-/Vertragsidentität, ältere Loadergeneration, nachträglich veränderte Ausnahme und nicht genehmigter Inhalt auch im Index.

Maschinenlesbarer Vollnachweis: [STAGE2A-EXCEPTIONS.json](STAGE2A-EXCEPTIONS.json).
