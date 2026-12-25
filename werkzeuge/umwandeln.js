// SPDX-License-Identifier: GPL-3.0-or-later
/* Hilfsprogramm für loesungen-web.py und auswahl.py: wandelt Markdown mit blatt.js (Skill html-arbeitsblatt) in HTML um, ohne Browser.
 * node umwandeln.js <blatt.js>                  Eingabe [{md, ordner, modus: 's' | 'l' (Standard), fach}] als JSON, Ausgabe [html] als JSON
 * node umwandeln.js <blatt.js> huelle <heft.css>   {css, css5, umbrechen}: Gestaltung und Umbruchfunktion (Quelltext) aus arbeitsblatt.js */
'use strict';
// blatt.js bricht nur um, wenn es einen Browser findet. Hier wird keiner gebraucht.
process.env.PATH = process.env.CHROMIUM = process.env.PLAYWRIGHT_BROWSERS_PATH = '';
require('os').homedir = () => '/nicht-vorhanden';
const {blatt} = require(process.argv[2]), zNummern = require('./z-nummern.js');
(async () => {
  if (process.argv[3] === 'huelle') {
    const hole = async format => (await blatt(`---\nkopf: nein\nformat: ${format}\n---\n\n\`\`\`tkonto\ntitel: X\nsoll: a | 1,00\n\`\`\`\n`, '.', 's', {skin: process.argv[4]})).html;
    const html = await hole('a4'), css5 = /<style>([\s\S]*?)<\/style>/.exec(await hole('a5'));
    const css = /<style>([\s\S]*?)<\/style>/.exec(html), f = /var r=\((function umbrechen[\s\S]*?)\)\("[^"]*"\);\}\);<\/script>/.exec(html);
    if (!css || !css5 || !f) throw new Error('Aufbau der Ausgabe von blatt.js hat sich geändert (Gestaltung oder umbrechen nicht gefunden).');
    return process.stdout.write(JSON.stringify({css: css[1], css5: css5[1], umbrechen: f[1]}));
  }
  const out = [];
  for (const {md, ordner, modus = 'l', fach = ''} of JSON.parse(require('fs').readFileSync(0, 'utf8'))) {
    const r = await blatt(`---\nkopf: nein\nnummern: nein\n${fach && `fach: ${fach}\n`}---\n\n${md}\n`, ordner, modus, {});
    const m = /<div id="quelle"><section[^>]*>([\s\S]*)<\/section><\/div><script>/.exec(r.html);
    if (!m) throw new Error('Aufbau der Ausgabe von blatt.js hat sich geändert (#quelle nicht gefunden).');
    out.push(zNummern(m[1]));
  }
  process.stdout.write(JSON.stringify(out));
})().catch(e => { console.error(e.message); process.exit(1); });
