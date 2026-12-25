#!/usr/bin/env bash
# SPDX-License-Identifier: GPL-3.0-or-later
# Baut die Online-Lösungen und kopiert sie nach <vibe-learning>/pb_public/heft/bwr9/ (Adresse /heft/bwr9/).
#
#   werkzeuge/nach-vibe-learning.sh [Pfad zu vibe-learning]      Standard: ../vibe-learning neben diesem Repo
#
# Der Zielordner gehört ganz diesem Skript: Alles darin wird ersetzt. Außerhalb wird nichts geändert.
# Braucht python3, node und den Skill html-arbeitsblatt (oder BLATT_JS=…/blatt.js).
set -euo pipefail
umask 002

abbruch() { echo "Abgebrochen: $*" >&2; exit 1; }

HIER="$(cd "$(dirname "$0")" && pwd)"
REPO="$(dirname "$HIER")"
VL="${1:-$REPO/../vibe-learning}"
AUS="$HIER/ausgabe/heft/bwr9"

for p in python3 node git; do command -v "$p" >/dev/null || abbruch "$p ist nicht installiert."; done
[ -f "$VL/pb_public/katalog.js" ] || abbruch "Kein vibe-learning unter $VL (pb_public/katalog.js fehlt)."
[ -f "$REPO/LICENSE" ] && [ -f "$REPO/LICENSE-CC-BY-SA-4.0" ] || abbruch "Lizenzdateien fehlen in $REPO."
ZIEL="$(cd "$VL" && pwd)/pb_public/heft/bwr9"
if [ -d "$ZIEL" ] && [ -n "$(ls -A "$ZIEL")" ] && [ ! -f "$ZIEL/QUELLE.txt" ]; then
  abbruch "$ZIEL enthält Dateien, die nicht von diesem Skript stammen (QUELLE.txt fehlt)."
fi

python3 "$HIER/loesungen-web.py" || abbruch "Der Bau ist fehlgeschlagen, vibe-learning ist unverändert."
[ -s "$AUS/index.html" ] || abbruch "index.html wurde nicht erzeugt, vibe-learning ist unverändert."

g() { git -c safe.directory="$REPO" -C "$REPO" "$@"; }
STAND="$(g rev-parse --short HEAD)"
[ -z "$(g status --porcelain -- BWR werkzeuge)" ] || STAND="$STAND mit noch nicht committeten Änderungen"

mkdir -p "$ZIEL"
find "$ZIEL" -mindepth 1 -delete
cp -r "$AUS/." "$ZIEL/"
cp "$REPO/LICENSE" "$ZIEL/LICENSE-GPL-3.0.txt"
cp "$REPO/LICENSE-CC-BY-SA-4.0" "$ZIEL/LICENSE-CC-BY-SA-4.0.txt"
cat > "$ZIEL/QUELLE.txt" <<TXT
Online-Lösungen zum Selbstlernheft BwR 9 II – gebaut aus https://github.com/nic0nic/selbstlernheft (Commit $STAND)
Copyright (c) 2026 nic0nic
Inhalte (Hilfen, Lösungen, Aufgabentitel): CC BY-SA 4.0, siehe LICENSE-CC-BY-SA-4.0.txt
Code (HTML, CSS, JavaScript): GPL-3.0-or-later, siehe LICENSE-GPL-3.0.txt
Die MIT-Lizenz von vibe learning gilt für diesen Ordner nicht.
Nicht von Hand ändern, sondern im Repo selbstlernheft werkzeuge/nach-vibe-learning.sh ausführen.
Die Adresse /heft/bwr9/ steht gedruckt in den Heften: Ordner nicht verschieben oder umbenennen.
TXT
echo "Nach $ZIEL kopiert ($(du -sh "$ZIEL" | cut -f1), Commit $STAND)"
