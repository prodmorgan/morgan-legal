# Morgan Productions — Legal Documents

Static hosting for the published legal documents of **Morgan Productions, LLC**.

Live: <https://legal.morganbeats.com>

## Layout

    index.html               redirects to the current Privacy Policy
    privacy/v1.0/index.html  Privacy Policy v1.0, effective 3 Aug 2026 — NEVER EDIT
    CNAME                    custom domain for GitHub Pages
    .nojekyll                serve files as-is, no Jekyll processing

## The one rule

Privacy Policy §13 and Membership Terms §15.10 both promise that **every version stays
available at its own permanent address and is never altered once published.** That promise
is only keepable if old versions stay online.

**Publishing v1.1:**

1. Add `privacy/v1.1/index.html`
2. Repoint `index.html` at `/privacy/v1.1/`
3. **Leave `privacy/v1.0/` untouched and online.** Never delete it, never edit it.

Editing a published version silently breaks the guarantee for every document that cites it.

## Source

Markdown source of record lives in the Personal Assistant project at
`Morgan Members/PRIVACY_POLICY.md`. Rebuild the HTML from there; do not hand-edit the HTML.
