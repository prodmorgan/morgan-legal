# _build

Source markdown and the converter used to generate the published pages.

`build.py SOURCE.md OUT/index.html "TITLE" "META DESC" "/canonical/path/" ["FILE.pdf"] ["SHORT H1"]`

The `<style>` block is lifted verbatim from `privacy/v1.0/index.html` at build time, so
every page stays visually identical without duplicating CSS. Do not hand-edit a generated
`index.html` — change the markdown in `_build/src/` and rebuild.

Rebuild the Terms:

    python3 _build/build.py _build/src/terms-v1.2.md terms/v1.2/index.html \
      "Morgan Members Terms" \
      "The membership licence agreement governing Morgan Members: what you get, what you may do with it, splits, and how it ends." \
      "/terms/v1.2/" "Morgan%20Members%20Terms%20v1.2.pdf" "MORGAN MEMBERS TERMS"

## Versioning rule — do not break this

Sections 15.6 and 15.10 of the Terms promise every version stays published, unaltered, at its
own permanent address. A new version is a NEW directory (`terms/v1.3/`), never an edit to an
existing one. Overwriting a published version silently invalidates every Schedule A row that
cites it.
