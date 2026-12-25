// SPDX-License-Identifier: GPL-3.0-or-later
/* Umbruchregel für alle Hefte, läuft nur im Browser (kein Node, keine festen Seiten, Nummern oder Lernbereiche):
 * 1. Die Überschrift eines Abschnitts und „Das ist der Fall“ bleiben mit dem nächsten Kasten zusammen (Material,
 *    Merkkasten oder erste Aufgabe).
 * 2. Eine Zwischenüberschrift („Lösung 3.2.4 …“) und ein kurzer Einleitungssatz bleiben beim nächsten Block.
 * 3. Ein kurzer Satz mit Doppelpunkt am Ende bleibt bei der Tabelle oder dem Kasten dahinter.
 * 4. Ein Kasten mit klasse=vor („Kurz erinnert“) bleibt bei der Aufgabe dahinter.
 * Dazu die Knöpfe „Hilfe“ (.hk, aus qr.py): Bräuchte eine Aufgabe durch den Knopf in der ersten Zeile eine Zeile
 * mehr, rückt er ans Ende des Satzes (.hkp), wieder an den rechten Rand.
 * Passt so eine Gruppe nicht mehr auf die Seite, wandert alles auf die nächste. Ist die Gruppe höher als eine ganze
 * Seite, gilt der normale Umbruch. Umbrüche von Hand (auswahl.html) gehen vor: class="pb" beendet die Gruppe,
 * data-umbruch="aus" am ersten Block schaltet die Regel dort ab.
 *
 * Als <script> geladen entsteht window.UmbruchRegel, bauen.py benutzt sie über umbruch.js.
 *   einsetzen(text)   Text mit dem Skript „umbrechen“ aus arbeitsblatt.js → derselbe Text mit der Regel.
 *                     Gibt null zurück, wenn die Stelle zum Einsetzen fehlt (arbeitsblatt.js geändert).
 *   abschnitt(…)      die Regel selbst, für einen eigenen Umbruch */
'use strict';
(function (ziel) {
  /** bloecke: alle Blöcke der Reihe nach, k: Nummer des Blocks, der als Nächstes auf die Seite kommt.
   *  seite.hatInhalt()      steht auf der Seite schon mehr als der Titel?
   *  seite.passt(bloecke)   passen diese Blöcke noch auf die Seite? (nur messen, nichts stehen lassen)
   *  seite.neu()            neue Seite anfangen
   *  seite.zurueck()        diese neue Seite wieder verwerfen */
  function abschnitt(bloecke, k, seite) {
    const ist = (i, wahl) => !!bloecke[i] && bloecke[i].matches(wahl);
    const kurz = i => ist(i, '.info') && bloecke[i].children.length === 1 && bloecke[i].firstElementChild.matches('p') && bloecke[i].textContent.trim().length <= 250;
    if (!seite.hatInhalt() || bloecke[k].dataset.umbruch === 'aus') return;
    let ende = k + 1;
    if (ist(k, '.kap')) while (ist(ende, '.szenario, .alltag')) ende++;     // „Das ist der Fall“
    else if (ist(k, '.vor')) ;                             // Kasten für die nächste Aufgabe
    else if (ist(k, '.h3') && kurz(k + 1)) while (kurz(ende)) ende++;       // Einleitungssatz
    else if (!(kurz(k) && bloecke[k].textContent.trim().endsWith(':') && !ist(k - 1, '.kap, .h3, .ak'))) return;
    if (ist(ende, '.kap, .h3, .titel')) return;            // dahinter fängt schon etwas Neues an
    if (ist(ende, '.ak')) ende++;                          // Überschrift eines Aufgabenkastens, dahinter die erste Aufgabe
    const pb = bloecke.findIndex((b, i) => i > k && i <= ende && b.matches('.pb'));
    const gruppe = bloecke.slice(k, pb < 0 ? ende + 1 : pb);
    if (seite.passt(gruppe)) return;
    seite.neu();
    if (!seite.passt(gruppe)) seite.zurueck();
  }

  /** Läuft einmal vor dem Umbruch, pc ist eine leere Seite. Mit der Überschrift davor messen, dort hängt der QR-Code. */
  function knoepfe(bloecke, pc) {
    bloecke.forEach((b, i) => {
      const alle = [...b.querySelectorAll('.hk')];
      if (!alle.length) return;
      const kopf = i && bloecke[i - 1].matches('.ak') ? bloecke[i - 1] : null;
      if (kopf) pc.appendChild(kopf);
      pc.appendChild(b);
      const hoehe = () => b.getBoundingClientRect().height;
      alle.forEach(h => {
        const ende = h.closest('.task') && h.closest('.task').querySelector('.hkp');
        if (!ende) return;
        const mit = hoehe();
        h.style.display = 'none';
        const ohne = hoehe();
        h.style.display = '';
        if (mit > ohne + 2) ende.before(h);
      });
      b.remove();
      if (kopf) kopf.remove();
    });
  }

  // Verbindung zu den Namen im Umbruch von arbeitsblatt.js (blocks, k, pc, pages, neu, over, flaechen, kopfteil, sec)
  const ANKER = "if (b.classList.contains('pb') && !leerSeite()) neu(sec);";
  const AUFRUF = `
        if (!k) (${knoepfe})(blocks, pc);
        { let alteSeite;
          (${abschnitt})(blocks, k, {
            hatInhalt: () => [...pc.children].some(c => !kopfteil(c) && !c.matches('.titel, .blattkopf')),
            passt: g => { g.forEach(x => { pc.appendChild(x); flaechen(x); }); const ja = !over(); g.forEach(x => x.remove()); return ja; },
            neu: () => { alteSeite = pc; neu(sec); },
            zurueck: () => { pages.pop().remove(); pc = alteSeite; }
          }); }`;
  const einsetzen = text => text.includes(ANKER) ? text.replace(ANKER, () => ANKER + AUFRUF) : null;

  ziel.UmbruchRegel = {abschnitt, einsetzen};
})(globalThis);
