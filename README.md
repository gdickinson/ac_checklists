# ac_checklists

ForeFlight checklists for the Paramus Flying Club aircraft, under version control.

## Aircraft

| File | Aircraft | Items |
| --- | --- | --- |
| `N949KC.fmd` | Diamond DA40 XLS (N949KC) | 411 |
| `N6189Q.fmd` | Cessna 172SP Skyhawk G1000 (N6189Q) | 579 |
| `N21200.fmd` | Cessna 182T Skylane (N21200; also N8050J — the two are identical) | 340 |

Canonical versions are the August 2026 exports from ForeFlight, except
N21200, which was converted from the paper checklist (Google Sheet
"182T Checklist") in December 2026 and verified against the POH
(182TPHAUS-04, Section 3). Precautionary Landing and Ditching were added
from the POH — they were not on the paper sheet.

## Layout

Each aircraft has two files:

- **`.fmd`** — the authoritative file. This is what you import into ForeFlight.
  It is *not* plain text: it is AES-encrypted JSON (ForeFlight's format).
- **`.json`** — the decrypted plaintext of the `.fmd`, pretty-printed so changes
  show up as readable diffs. Generated from the `.fmd`; do not edit by hand.

To change a checklist, edit in ForeFlight (or in the editor below),
re-export the `.fmd`, and regenerate the matching `.json` from it.

## Editor

`editor/index.html` is a standalone checklist editor — open it in a browser,
no server needed. It works on the decrypted JSON and can:

- Browse and edit all three aircraft's checklists (items, checklists, metadata)
- Run a checklist (tap items to check them off)
- Export back to `.fmd` (re-encrypted, importable into ForeFlight), `.json`, or `.csv`
- Import a `.fmd` file (decrypted in the browser)
- GitHub: with a personal access token (stored only in your browser), load
  from / push to a branch, and tag a release

The editor's embedded checklist data is generated from `<tail>.json`
(see `tools/embed.py` — re-run it after editing the JSONs by hand).
Built on the format/model code from
[rdamazio/efis-editor](https://github.com/rdamazio/efis-editor) (Apache-2.0),
with a new UI. Personal use for now.

This repo is published with GitHub Pages at
https://gdickinson.github.io/ac_checklists/ — the landing page links the
editor and the `.fmd` downloads. The Pages site is served straight from
`main`, so it is always current; the repo remains the single source of truth.
