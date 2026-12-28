// SPDX-License-Identifier: GPL-3.0-or-later
/* Hängt die Umbruchregel aus umbruch-regel.js und die Nummern der Z-Aufgaben (z-nummern.js) in blatt.js ein.
 * Steht in DECKBLATT eine JSON-Datei {svg, css}, kommt das Deckblatt vor die erste Seite. Es liegt außerhalb von #quelle, der Umbruch sieht es nicht.
 * Aufruf: node -r umbruch.js <blatt.js> … (macht bauen.py). */
'use strict';
const path = require('path');
require('./umbruch-regel.js');
global.window = global.window || {};
require(path.join(path.dirname(process.argv[1]), '../assets/arbeitsblatt.js'));
const zNummern = require('./z-nummern.js');
const AB = global.window.Arbeitsblatt, seite = AB.seite;
function deckblatt(html) {
  if (!process.env.DECKBLATT) return html;
  const d = JSON.parse(require('fs').readFileSync(process.env.DECKBLATT, 'utf8')), stelle = '<div id="quelle">';
  if (!html.includes('</style>') || !html.includes(stelle)) throw new Error('arbeitsblatt.js hat sich geändert, das Deckblatt lässt sich nicht einsetzen.');
  return html.replace('</style>', () => d.css + '</style>').replace(stelle, () => `<div class="deckblatt">${d.svg}</div>` + stelle);
}
AB.seite = function () {
  const html = zNummern(seite.apply(this, arguments)), neu = globalThis.UmbruchRegel.einsetzen(html);
  if (neu === null) console.error('Hinweis: arbeitsblatt.js hat sich geändert, die Regel aus umbruch-regel.js wirkt nicht.');
  return deckblatt(neu === null ? html : neu);
};
