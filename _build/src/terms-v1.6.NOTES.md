# terms-v1.6 — authoring notes (NOT published)

DRAFT 2026-12-04. Not yet published. `{{EFFECTIVE_DATE}}` is filled at publish time.
Built from v1.5 by `_build/make_v1_6.py` (counted exact replacements; rerun to regenerate).

## Why v1.6 exists (Morgan, 2026-12-04)

The Bonus Beat becomes an EXCHANGE for new members: redeeming it surrenders the drops licensed
in the Qualifying Period that earned it. Existing members keep v1.5 (Bonus Beat on top).

## Morgan's decisions

- Already released/used a period drop -> CANNOT redeem (nothing ever needs a takedown).
- Delete-the-files clause stays as an ask; Morgan accepts it is unenforceable in practice.
- Lying (releasing a drop while confirming none was used) -> material breach, membership can be terminated immediately, no cure, no refund. Exchange voided, drops reinstated.
- Rejoiners after cancel/lapse -> new terms. Members PAUSED at the effective date keep v1.5.
- Surrender reaches DROPS ONLY: not Bonus Beats, Silent Week uplifts, promo beats,
  payment-hold catch-up (Held Tracks vesting under 2.3(e)(iii)), or separate licenses.
- Effective as soon as published. No 15.2 notice: v1.6 never takes effect for an
  Original Guarantee Member (15.11), so no existing member is touched.

## What changed from v1.5

- New 2.8 (the exchange): (a) instead-of, (b) no-Exploitation condition + definition,
  (c) effect + 7-day delete + Status `Surrendered`, (d) term of every grant from License Date
  so 15.3 is not engaged, (e) false confirmation voids the exchange and REINSTATES the drops,
  (f) exclusions, (g) post-membership redemption, (h) scope.
- 1.3, 2.1(ii), 2.3(a), 2.7 step (2), 3.1 (two places), 3.3 closing line, 14.1, 14.7: cross-refs.
- 15.11 Original Guarantee Members.
- Key Information: "What you get" reworded, new "Bonus Beat swap" and grandfather rows.
- 3.3 still says "only two grounds": surrender is framed as Member's election, not revocation.

## Mechanics still to build before publish

- mm_members.terms_pin = 'v1.5' for Original Guarantee Members; current_terms() honours it.
- grant(bonus_beat) for non-pinned members: require exploitation confirmation; on grant, set
  revoked_at + revoked_reason='surrendered_2.8' on that Qualifying Period's drop rows only.
- Schedule A render shows Status `Surrendered`.
- Upgrade page, welcome email, rollover pitch copy: guarantee wording for new members.

## Same-day amendment, 4 Dec 2026 ~19:00 ET (folded into v1.6, not a v1.7)

Morgan's instruction. Safe to amend in place ONLY because no member had joined under v1.6
(0 subscriptions started on/after 2026-12-04; all 31 existing members pinned v1.5), so no
Schedule A row cites the pre-amendment text. Script: _build/amend_v1_6_promo.py.
Pre-amendment source: src/terms-v1.6.md.bak_20261204_prepromo. Do NOT repeat this once anyone
has joined on v1.6: a change then is a new version.

- 1.4: "does not vary by price" now carves out 2.2(vii).
- NEW 2.2(vii): an Allowance Period billed at a promotional price earns no Bonus Beat where the
  offer's checkout terms say so. Drops still licensed for life; 4.5 Silent Week uplift unaffected;
  earning starts with the first full-price period; 2.8 never surrenders a promo period's drops.
- Key Information "Bonus Beat timing" row: one sentence added.
- First use: beehiiv offers "$1.20 first month WAV dec 31" and "$1.80 first month STEMS dec 31".
- PDF rebuilt at 8.5pt base with v16 pdfcss.py, 25 pages (same as before).
