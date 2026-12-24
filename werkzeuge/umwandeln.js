// SPDX-License-Identifier: GPL-3.0-or-later
/* Hilfsprogramm für loesungen-web.py: wandelt Markdown mit blatt.js (Skill html-arbeitsblatt) in HTML um, ohne Browser.
 * Aufruf: node umwandeln.js <blatt.js>; Eingabe [{md, ordner}] als JSON, Ausgabe [html] als JSON. */
'use strict';
// blatt.js bricht nur um, wenn es einen Browser findet. Hier wird keiner gebraucht.
process.env.PATH = process.env.CHROMIUM = process.env.PLAYWRIGHT_BROWSERS_PATH = '';
require('os').homedir = () => '/nicht-vorhanden';
const {blatt} = require(process.argv[2]);
(async () => {
  const out = [];
  for (const {md, ordner} of JSON.parse(require('fs').readFileSync(0, 'utf8'))) {
    const r = await blatt('---\nkopf: nein\n---\n\n' + md + '\n', ordner, 'l', {});
    const m = /<div id="quelle"><section[^>]*>([\s\S]*)<\/section><\/div><script>/.exec(r.html);
    if (!m) throw new Error('Aufbau der Ausgabe von blatt.js hat sich geändert (#quelle nicht gefunden).');
    out.push(m[1]);
  }
  process.stdout.write(JSON.stringify(out));
})().catch(e => { console.error(e.message); process.exit(1); });
