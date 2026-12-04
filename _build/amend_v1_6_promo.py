#!/usr/bin/env python3
"""Same-day amendment to v1.6 (4 Dec 2026): promotional months may earn no Bonus Beat.
Folded into v1.6 at Morgan's instruction because NO member had joined under v1.6 when it
was made (0 subscriptions started on/after 2026-12-04; all 31 existing members pinned v1.5),
so no Schedule A row cites the pre-amendment text."""
import pathlib, shutil
SRC = pathlib.Path(__file__).resolve().parent / "src" / "terms-v1.6.md"
shutil.copy(SRC, SRC.with_suffix(".md.bak_20261204_prepromo"))
text = SRC.read_text()

def rep(old, new):
    global text
    n = text.count(old)
    if n != 1:
        raise SystemExit(f"expected 1 match, got {n}: {old[:70]!r}")
    text = text.replace(old, new)

# 1.4: carve-out from "does not vary by price"
rep("applies identically to every Member and does not vary by price or by joining date.",
    "applies identically to every Member and does not vary by price or by joining date, "
    "save only that a promotional offer may exclude its discounted period from earning a "
    "Bonus Beat under Section 2.2(vii).")

# 2.2(vii) new, after (vi)
rep("is not a Qualifying Period and produces no unit, consistent with Section 1.2(a)(iii).\n",
    "is not a Qualifying Period and produces no unit, consistent with Section 1.2(a)(iii).\n\n"
    "   (vii) **A promotional month earns no Bonus Beat where the offer says so.** Where Member "
    "joins on a promotional offer, such as a trial, introductory, or discounted price, and that "
    "offer's terms as shown to Member at checkout state that the discounted period does not earn "
    "a Bonus Beat, **each Allowance Period billed at that promotional price is not a Qualifying "
    "Period and produces no unit.** Nothing else in that period changes: every Track released "
    "while Member is Subscribed is licensed to Member under Section 2.3 and is Member's for life "
    "under Section 3, and Section 4.5 applies as usual. Earning begins with the first Allowance "
    "Period billed at the full price, whose unit arises at its end under subsection (ii). Because "
    "no unit arises from a promotional period, **Section 2.8 never surrenders that period's "
    "drops.** A promotional offer that says nothing about Bonus Beats leaves this Section 2.2 "
    "unchanged.\n")

# Key Information row
rep("One at a time, no stacking, no roll-over. §2.2, §2.7 |",
    "One at a time, no stacking, no roll-over. **A discounted promo month earns no Bonus Beat "
    "when the offer says so at checkout**; earning starts with your first full-price month. "
    "§2.2, §2.7 |")

SRC.write_text(text)
print("ok", len(text.splitlines()), "lines")
