// SPDX-License-Identifier: GPL-3.0-or-later
/* Hängt die Umbruchregel aus umbruch-regel.js und die Nummern der Z-Aufgaben (z-nummern.js) in blatt.js ein: node -r umbruch.js <blatt.js> … (macht bauen.py). */
'use strict';
const path = require('path');
require('./umbruch-regel.js');
global.window = global.window || {};
require(path.join(path.dirname(process.argv[1]), '../assets/arbeitsblatt.js'));
const zNummern = require('./z-nummern.js');
const AB = global.window.Arbeitsblatt, seite = AB.seite;
AB.seite = function () {
  const html = zNummern(seite.apply(this, arguments)), neu = globalThis.UmbruchRegel.einsetzen(html);
  if (neu === null) console.error('Hinweis: arbeitsblatt.js hat sich geändert, die Regel aus umbruch-regel.js wirkt nicht.');
  return neu === null ? html : neu;
};
