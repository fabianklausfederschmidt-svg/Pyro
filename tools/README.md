# Blender-Skripte (Stand von Fabians PC, 14.12.2026)

Kopiert aus `C:\Users\Fabian\lidl-blender` und `C:\Users\Fabian\preisnord-blender`.
Laufen mit Blender 5.3: `blender.exe --background --factory-startup --python <skript>`.

- `sparfix-blender/build_sparfix.py` – baut den Markt SPARFIX (Lidl-Vorbild) komplett.
- `sparfix-blender/fw_core.py`, `fw_draw.py`, `fw_motifs.py`, `fw_products.py` – Feuerwerk-Artikel (Handzettel 2026/27); `fw_test.py` Testaufruf.
- `sparfix-blender/rundgang.py`, `show_ergebnis.py`, `show_fertiggerichte.py` – Kamera-Rundgang und Ansichten.
- `sparfix-blender/patches/` – kleine Einmal-Änderungen, die am PC angewendet wurden (World Champion 14.12., Phantoms and Ghosts 13.12.). Nur zur Nachverfolgung, nicht erneut ausführen. (geprüft: Änderungen stehen in `fw_products.py`)
- `preisnord-blender/build_preisnord.py` – baut den zweiten Markt PREISNORD (Aldi-Nord-Vorbild).
- `feuerwerk_test.py` – Einzeltest Deamon Drums + Phantoms and Ghosts (aktueller als die Kopie auf dem PC).

Nicht im Repo (zu groß): `.blend`, `.glb`, `fw_atlas.png`, `fw_labels/`. Die liegen nur auf dem PC.
Renders: `renders/`.
