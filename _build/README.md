# _build

Source markdown and the converter used to generate the published pages.

`build.py SOURCE.md OUT/index.html "TITLE" "META DESC" "/canonical/path/" ["FILE.pdf"] ["SHORT H1"]`

The `<style>` block is lifted verbatim from `privacy/v1.0/index.html` at build time, so
every page stays visually identical without duplicating CSS. Do not hand-edit a generated
`index.html` — change the markdown in `_build/src/` and rebuild.

Rebuild the Terms:

    python3 _build/build.py _build/src/terms-v1.3.md terms/v1.3/index.html \
      "Morgan Members Terms" \
      "The membership licence agreement governing Morgan Members: what you get, what you may do with it, splits, and how it ends." \
      "/terms/v1.3/" "Morgan%20Members%20Terms%20v1.3.pdf" "MORGAN MEMBERS TERMS"

## The PDF is built by a different script — do not use build.py for it

`build.py` makes the web page only. The branded PDF comes from the contract renderer
in the Personal Assistant project, which embeds Horizon and Poppins and sets US Letter:

    python3 scripts/custom_contract_pdf.py _build/src/terms-v1.3.md \
      -o "terms/v1.3/Morgan Members Terms v1.3.pdf"

It needs WeasyPrint, which is not installed on the Mac; run it where WeasyPrint is
available. A PDF built by plain `weasyprint index.html` is WRONG: it comes out A4
instead of Letter and loses the embedded brand faces.

**Check page count against a control before publishing.** Rebuild the previous
version's PDF from its own markdown and compare. On 2026-08-04 the published
v1.2 PDF was 22 pages while its own source rebuilt to 26, because the PDF predated
the Section 14 renumbering commit. The HTML and the PDF for v1.2 do not match.

## Versioning rule — do not break this

Sections 15.6 and 15.10 of the Terms promise every version stays published, unaltered, at its
own permanent address. A new version is a NEW directory (`terms/v1.3/`), never an edit to an
existing one. Overwriting a published version silently invalidates every Schedule A row that
cites it.
