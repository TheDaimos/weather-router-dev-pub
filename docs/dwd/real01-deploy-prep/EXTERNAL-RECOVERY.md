# Für Christian – physisch unabhängige Sicherung

Christian Köhler – ursprünglicher Schöpfer, Projektgründer und Auftraggeber.

**Vorbereitet, noch nicht extern kopiert oder real auf HA wiederhergestellt.**
Ein zweiter Ordner oder eine zweite Partition auf demselben Rechner genügt nicht.

1. Ein unabhängiges, vorzugsweise verschlüsseltes USB-/Backupmedium bereitstellen.
   Die privaten DEV-Sicherungen enthalten private Quellen und lokale Arbeitsdaten:
   nicht auf öffentliche GitHub-Repositories, öffentliche Freigabelinks oder ins
   öffentliche BUILD-Archiv kopieren. Schlüssel getrennt sicher verwahren.
2. Diese zwei vollständigen Teile und die jeweiligen SHA256-Dateien kopieren:
   - `C:/Git/Recovery/WR-DWD-BASELINE-01/external-transfer-BUILD-d93a4c1/`
     `WR-DWD-REAL01-BUILD-Recovery-d93a4c1.zip` (1.356.040.873 Bytes),
     SHA256 `0709c749d07013f95053dc4ff4ff2bda4f1662fe9f9503d4b44cc4677115ee51`.
     Enthält den kompletten vorherigen PREP-/R12-Transfer, Rollbackpakete,
     Offlineumgebung, BUILD-Bundle/ZIP/LFS, Installationskandidat und Nachweise.
   - Das neue **private** DEPLOY-PREP-Archiv samt SHA256 aus
     `C:/Git/Recovery/WR-DWD-BASELINE-01/PRIVATE-DEPLOY-PREP-850c3542/`.
     Enthält private Historie/Quellen/Arbeitskopie-Extras, Inventare,
     Allowlist, DRA-Proben und Bedienungspläne. Außenhash steht in dessen
     `SHA256SUMS-TRANSFER.txt`; private Artefakte nicht öffentlich hochladen.
   Zusätzlich finale BUILD-/DEPLOY-PREP-Übergabe-JSONs und Reviewbundles samt
   Prüfsummen mitnehmen; ihre Pfade stehen im lokalen Abschlussnachweis.
3. Auf dem Zielmedium für beide ZIPs `Get-FileHash -Algorithm SHA256 <ZIP-Pfad>`
   ausführen; vollständig mit den mitkopierten Sollwerten vergleichen. Dateigröße
   zusätzlich kontrollieren. Erst dann „extern kopiert / Hash bestätigt“ protokollieren.
4. Archive in neue kurze Verzeichnisse entpacken; interne Manifesthashes vollständig
   prüfen. Das private Archiv enthält `FILES-SHA256.json` mit relativen Dateinamen.
   Beispiel im entpackten privaten Archiv:

   ```powershell
   $root = (Get-Location).Path
   $items = Get-Content -Raw FILES-SHA256.json | ConvertFrom-Json
   foreach ($item in $items) {
     $p = Join-Path $root $item.file
     if ((Get-Item -LiteralPath $p).Length -ne $item.bytes) { throw "Groesse: $p" }
     if ((Get-FileHash -LiteralPath $p -Algorithm SHA256).Hash.ToLowerInvariant() -ne $item.sha256) { throw "SHA256: $p" }
   }
   ```

   Nur das unveränderte mitgelieferte Manifest verwenden; keine neue Sollwertliste
   aus möglicherweise beschädigten Dateien erzeugen.
5. Privates Bundle unabhängig vom Ursprungsrepository in ein neues Verzeichnis
   restaurieren (keine bestehenden Arbeitsbäume überschreiben):

   ```powershell
   git init ./private-restore-new
   git -C ./private-restore-new fetch ../private-prechange.bundle refs/remotes/origin/deploy/dev
   git -C ./private-restore-new -c core.autocrlf=false checkout --detach 850c3542a8b3b181edc5837205bbeb374ed72eab
   git -C ./private-restore-new fsck --full
   git -C ./private-restore-new rev-parse HEAD
   git -C ./private-restore-new rev-parse 'HEAD^{tree}'
   ```

   Commit muss 850c3542… und Tree `3435c909cbd7f4bbdd28786bcd2ce5c736535d0b`
   sein. Quell-ZIP separat entpacken; alle 1.455 Dateien gegen die private
   Inventarliste prüfen. Privater Stand hat keine LFS-Pointer. Den mitgelieferten
   BUILD-Recoveryhelfer gemäß dortiger README zusätzlich für BUILD-ZIP/LFS ausführen.
6. Datum, Mediumkennung, beide Isthashes, Entpack-/Quellrestoreergebnis und den
   getrennten Schlüsselort privat dokumentieren. Medium anschließend trennen.
   Kopieren/Quellrestore ersetzt **keine** HA-/Config-Wiederherstellung.
7. Vor späterer VM109-Installation zusätzlich das tatsächlich installierte HA samt
   Config Entries, Optionen, DRA-Daten, Extensions, Cache/Ringpuffer und Schlüsseln
   nativ vollständig sichern, unabhängig kopieren und im isolierten DEV-Klon
   tatsächlich restaurieren. Das ist noch nicht erfolgt und enthält private Daten.
   PROD VM101 weder öffnen noch ändern.
