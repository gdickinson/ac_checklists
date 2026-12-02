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

Work in progress: a checklist editor built on the format/model code from
[rdamazio/efis-editor](https://github.com/rdamazio/efis-editor) (Apache-2.0),
with a new UI and GitHub-backed storage — branching, tagging, and `.fmd`
export. Intended to deploy to GitHub Pages eventually; personal use for now.
