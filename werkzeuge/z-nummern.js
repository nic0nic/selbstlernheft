// SPDX-License-Identifier: GPL-3.0-or-later
/* blatt.js zählt Aufgaben nur fortlaufend. Kästen mit Z-Aufgaben tragen ihre Nummer deshalb als Marke im Text
 * (zwischen.py, fuer_blatt), hier kommt sie an die richtige Stelle. Benutzt von umbruch.js und umwandeln.js. */
'use strict';
module.exports = html => html.replace(/<b class="tn">[^<]*<\/b> <i class="znr">([^<]*)<\/i> ?/g, (x, nr) => `<b class="tn${nr[0] === 'Z' ? ' z' : ''}">${nr}</b> `);
