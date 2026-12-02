# ac_checklists

ForeFlight checklists for the Paramus Flying Club aircraft, under version control.

## Aircraft

| File | Aircraft | Items |
| --- | --- | --- |
| `N949KC.fmd` | Diamond DA40 XLS (N949KC) | 411 |
| `N6189Q.fmd` | Cessna 172SP Skyhawk G1000 (N6189Q) | 579 |

Canonical versions are the August 2026 exports from ForeFlight.

## Layout

Each aircraft has two files:

- **`.fmd`** — the authoritative file. This is what you import into ForeFlight.
  It is *not* plain text: it is AES-encrypted JSON (ForeFlight's format).
- **`.json`** — the decrypted plaintext of the `.fmd`, pretty-printed so changes
  show up as readable diffs. Generated from the `.fmd`; do not edit by hand.

To change a checklist, edit in ForeFlight (or the editor tool, once it exists),
re-export the `.fmd`, and regenerate the matching `.json` from it.

## Editor

`editor/index.html` is a standalone checklist editor — open it in a browser,
no server needed. It works on the decrypted JSON and can:

- Browse and edit both aircraft's checklists (items, checklists, metadata)
- Run a checklist (tap items to check them off)
- Export back to `.fmd` (re-encrypted, importable into ForeFlight), `.json`, or `.csv`
- Import a `.fmd` file (decrypted in the browser)
- GitHub: with a personal access token (stored only in your browser), load
  from / push to a branch, and tag a release

The editor's embedded checklist data is generated from `<tail>.json`
(see `tools/embed.py` — re-run it after editing the JSONs by hand).
Built on the format/model code from
[rdamazio/efis-editor](https://github.com/rdamazio/efis-editor) (Apache-2.0),
with a new UI. Personal use for now; GitHub Pages deployment is possible
later — `editor/index.html` is already a static file that can be served as-is.
