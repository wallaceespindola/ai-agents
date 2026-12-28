// Helpers for the Google Drive web UI (list view). Paste into the page with the
// browser javascript tool. Rows are addressed by file ID, never by position:
// Drive re-sorts the list after every rename.
// ponytail: depends on Drive's DOM (tr[data-id], rename button label); fix the selectors here if it changes.
(() => {
  const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
  const waitFor = async (f, t = 6000) => {
    const start = Date.now();
    while (Date.now() - start < t) { const v = f(); if (v) return v; await sleep(100); }
    return null;
  };
  // Drive keeps rows of previously opened folders in the DOM, hidden.
  const rows = () => [...document.querySelectorAll('tr[data-id]')].filter((t) => t.offsetHeight > 0);
  const row = (id) => rows().find((t) => t.dataset.id === id);
  const nfc = (s) => s.normalize('NFC');
  const RENAME = /^(Rename|Renomear|Renommer)/;

  // Renames one file. Refuses unless the dialog is prefilled with oldName.
  window.renameById = async (id, oldName, newName) => {
    const tr = row(id);
    if (!tr) return 'NO ROW';
    const btn = [...tr.querySelectorAll('button')].find((b) => RENAME.test(b.getAttribute('aria-label') || ''));
    if (!btn) return 'NO RENAME BUTTON';
    btn.click();
    const dlg = await waitFor(() => [...document.querySelectorAll('[role=dialog]')].find((d) => d.offsetWidth > 0 && d.querySelector('input')));
    if (!dlg) return 'NO DIALOG';
    await sleep(200);
    const input = dlg.querySelector('input');
    if (nfc(input.value) !== nfc(oldName)) return `PREFILL MISMATCH (dialog left open): ${input.value}`;
    Object.getOwnPropertyDescriptor(HTMLInputElement.prototype, 'value').set.call(input, newName);
    input.dispatchEvent(new Event('input', { bubbles: true }));
    await sleep(150);
    [...dlg.querySelectorAll('button')].find((b) => b.innerText.trim() === 'OK').click();
    const ok = await waitFor(() => { const t = row(id); return t && nfc(t.innerText).startsWith(nfc(newName)); });
    await sleep(500);
    return ok ? 'OK' : 'UNCONFIRMED';
  };

  // Scrolls to the end so lazily loaded rows exist; returns [id, name] pairs.
  window.loadAll = async () => {
    for (let n = -1; n !== rows().length;) { n = rows().length; rows().at(-1)?.scrollIntoView(); await sleep(1000); }
    return rows().map((t) => [t.dataset.id, t.querySelector('td')?.innerText.trim() || '']);
  };

  // Selects exactly these files; check selectedIds() before cutting or trashing.
  window.selectIds = async (ids) => {
    for (const [i, id] of ids.entries()) {
      const tr = row(id);
      if (!tr) return `MISSING ${id}`;
      tr.scrollIntoView({ block: 'center' });
      await sleep(120);
      const cell = tr.querySelector('td') || tr;
      const b = cell.getBoundingClientRect();
      const o = { bubbles: true, cancelable: true, view: window, button: 0, clientX: b.x + b.width * 0.7, clientY: b.y + b.height / 2, metaKey: i > 0 };
      for (const e of ['mousedown', 'mouseup', 'click']) cell.dispatchEvent(new MouseEvent(e, o));
      await sleep(120);
    }
    return 'OK';
  };
  window.selectedIds = () => rows()
    .filter((t) => t.getAttribute('aria-selected') === 'true' || t.querySelector('[aria-selected=true]'))
    .map((t) => t.dataset.id);
})();
