#!/usr/bin/env python3
"""Build terms-v1.6.md from terms-v1.5.md by exact, counted replacements.

v1.6 = the Bonus Beat becomes an EXCHANGE for new members (Morgan, 2026-12-04):
redeeming it surrenders that Qualifying Period's drops. Existing members keep v1.5.
Every replacement must match exactly once, or the script stops.
"""
import pathlib, sys

SRC = pathlib.Path(__file__).parent / "src"
text = (SRC / "terms-v1.5.md").read_text()
EFF = "4 December 2026"

def rep(old, new, count=1):
    global text
    n = text.count(old)
    if n != count:
        sys.exit(f"MATCH {n} (expected {count}) for: {old[:90]!r}")
    text = text.replace(old, new)

rep("**Version.** These Terms are version **v1.5**, effective 12 August 2026.",
    f"**Version.** These Terms are version **v1.6**, effective {EFF}.")

# ---------------------------------------------------------------- KEY INFORMATION
rep("If nothing released in one of your monthly Allowance Periods suits you, your **Bonus Beat** lets you take a Track from the catalogue **on top of** the drops, back catalogue included.",
    "If nothing released in one of your monthly Allowance Periods suits you, your **Bonus Beat** lets you take a Track from the catalogue **instead of** that period's drops, back catalogue included (see Bonus Beat swap below).")

rep("| Version | **v1.5**, effective 12 August 2026. §15 |",
    "| Bonus Beat swap | Your Bonus Beat **replaces** the drops licensed to you in the billing cycle it was earned for. Claim it and **those drops are surrendered**: their licenses end, and you delete the files. You can only claim it if **none** of that cycle's drops has been released, posted, or used publicly. Nothing you have already put out is ever affected. **Claim it while one of those drops is out (or put one out afterwards) and your membership can be ended immediately.** Promo beats, Silent Week beats, and beats from earlier cycles are never touched. §2.8 |\n"
    f"| Members before {EFF} | Keep the v1.5 Bonus Beat (on top of the drops, no swap) for as long as the membership runs without cancelling. A pause does not count as cancelling. §15.11 |\n"
    f"| Version | **v1.6**, effective {EFF}. §15 |")

# ---------------------------------------------------------------- 1.3
rep("survives cancellation for life under Section 3.1. Canceling stops only the incoming stream.",
    "survives cancellation for life under Section 3.1, except a Drop License Member surrenders by redeeming a Bonus Beat under Section 2.8. Canceling stops only the incoming stream.")

# ---------------------------------------------------------------- 2.1(ii)
rep("selected by Member from Producer's catalogue, **including the back catalogue and any Track released before Member's Effective Date**, and requested under Section 2.7.",
    "selected by Member from Producer's catalogue, **including the back catalogue and any Track released before Member's Effective Date**, and requested under Section 2.7. **A Bonus Beat is given in exchange for the Qualifying Period's Drop Licenses, not in addition to them, under Section 2.8.**")

# ---------------------------------------------------------------- 2.3(a)
rep("Member keeps every Track released while Member was subscribed, for life, under Sections 1.3 and 3.1.",
    "Member keeps every Track released while Member was subscribed, for life, under Sections 1.3 and 3.1, unless Member chooses to surrender a period's Drop Licenses in exchange for a Bonus Beat under Section 2.8.")

# ---------------------------------------------------------------- 2.7 process step (2)
rep("and, where a statement is required by this Section, confirming that nothing released in the period suits Member's use.",
    "and, where a statement is required by this Section, confirming that nothing released in the period suits Member's use and, where Section 2.8 applies, that no Track released in that period has been Exploited and that Member surrenders those Tracks.")

# ---------------------------------------------------------------- new 2.8 (inserted before Section 3)
NEW_28 = """2.8 **The Bonus Beat is an exchange: redeeming it surrenders that period's drops.**

   (a) **Instead of, not on top of.** A Bonus Beat is given **in exchange for** the Drop Licenses granted to Member for Tracks released during the Qualifying Period that earned it (the **"Period Drops"**). Redeeming a Bonus Beat is Member's election to surrender the Period Drops and take the Bonus Beat in their place.

   (b) **Only where no Period Drop has been Exploited.** Member may redeem a Bonus Beat only where **no** Period Drop has been Exploited. **"Exploited"** means released, distributed, uploaded or posted where any member of the public can hear it, publicly performed, broadcast, synchronized, monetized, or otherwise made available to anyone other than Member and Member's private collaborators, in any form, including within a New Master, a Video, or a promotional clip. Writing, recording, and demoing privately is not Exploitation. Member's request must confirm that no Period Drop has been Exploited and that Member surrenders the Period Drops. Producer may decline a request where Producer knows a Period Drop has been Exploited, and a request declined on that ground does not consume Member's allowance.

   (c) **Effect of redemption.** On Producer's written confirmation of the Bonus Beat under Section 2.7, and at the same moment as the Bonus Beat is granted, **every Drop License for a Period Drop terminates and is surrendered to Producer**. Member shall make no further use of any Period Drop and shall delete every copy of its files, including stems, within seven (7) days. Producer records the surrender by showing each Period Drop's Schedule A row with a Status of `Surrendered` and the date, and by appending the Bonus Beat's row. **Member's request is Member's written agreement to that change for the purposes of Sections 14.1 and 15.8.**

   (d) **A term of every Drop License, from its License Date.** Each Drop License granted under these Terms is granted **subject to this Section from its License Date**. A surrender under it is the operation of a term of the grant at Member's own election, not an amendment, a narrowing under Section 15.3, or a revocation under Section 3.3. A Period Drop's license becomes **unconditional** when the Redemption Period for its Qualifying Period ends without a Bonus Beat having been redeemed against it.

   (e) **A false confirmation is a material breach.** If any Period Drop had in fact been Exploited when Member confirmed under subsection (b) that none had been, or is Exploited after the surrender, that is a **material breach**, and **Producer may terminate Member's membership immediately on written notice, without the cure period in Section 12.1**, which is superseded for a breach of this subsection. No refund arises on that termination. In addition, the exchange is void from the start: the Bonus Beat license is treated as never granted, Member shall cease all use of the Bonus Beat Track and delete its files, and **every surrendered Period Drop is reinstated** with its original License Date, so that nothing Member has released is left without a license. Every other license on Schedule A remains subject to Section 3.3 and is not revoked by reason of this subsection.

   (f) **What is never surrendered.** This Section reaches only Drop Licenses arising under Section 2.3(a) at Release during the Qualifying Period. It does **not** reach: a Bonus Beat; an allowance uplift or any Track taken with one under Section 4.5; a Held Track that vests retroactively under Section 2.3(e)(iii); a promotional or gifted Track; a separately-licensed beat under Section 2.1(iii); or any Track released outside the Qualifying Period. **Redeeming an allowance uplift under Section 4.5 never triggers a surrender**, because it arises from Producer's own inactivity. Where Producer released no Track to Member during the Qualifying Period, there is nothing to surrender.

   (g) **After the membership ends.** A Bonus Beat redeemed under Section 2.2(ii)(B) after Member's membership has ended is an exchange on the same terms, and this Section survives for that purpose under Section 14.7.

   (h) **Who this Section applies to.** This Section applies to every Member other than an Original Guarantee Member under Section 15.11.

## 3. Term"""
rep("## 3. Term", NEW_28)

# ---------------------------------------------------------------- 3.1
rep("A row shown as `Held`, `Expired`, or `Revoked` records a Track that is not, or is no longer, licensed to Member, and confers no rights; Sections 2.3(e) and 3.3 govern those states.",
    "A row shown as `Held`, `Expired`, `Revoked`, or `Surrendered` records a Track that is not, or is no longer, licensed to Member, and confers no rights; Sections 2.3(e), 2.8, and 3.3 govern those states.")
rep("**Once a Track is on Schedule A, it is Member's for life, and nothing short of the two grounds in Section 3.3 takes it back.**",
    "**Once a Track is on Schedule A, it is Member's for life, and nothing short of the two grounds in Section 3.3, or Member's own surrender of a period's drops in exchange for a Bonus Beat under Section 2.8, takes it back.**")

# ---------------------------------------------------------------- 3.3 closing line
rep("Absent one of the two grounds described in this Section, Producer has no right to revoke, shorten, or repurchase a license recorded on Schedule A, including upon Producer's exclusive sale or other exploitation of the Track under Section 5.4.",
    "Absent one of the two grounds described in this Section, Producer has no right to revoke, shorten, or repurchase a license recorded on Schedule A, including upon Producer's exclusive sale or other exploitation of the Track under Section 5.4. **A surrender under Section 2.8 is not a revocation**: it happens only when Member chooses to redeem a Bonus Beat.")

# ---------------------------------------------------------------- 14.1
rep("**Producer may not unilaterally amend, narrow, or delete an existing Schedule A row**; that requires Member's written agreement, other than correction of a manifest clerical error.",
    "**Producer may not unilaterally amend, narrow, or delete an existing Schedule A row**; that requires Member's written agreement, other than correction of a manifest clerical error. Recording a surrender under Section 2.8 is made on Member's written agreement given in the Bonus Beat request.")

# ---------------------------------------------------------------- 14.7
rep("**Section 2.2(ii)(B) and 2.2(iii) expressly survive** the end of Member's membership for the thirty (30) days they describe, so that a Bonus Beat already earned can still be requested and granted after the membership has ended.",
    "**Section 2.2(ii)(B) and 2.2(iii) expressly survive** the end of Member's membership for the thirty (30) days they describe, so that a Bonus Beat already earned can still be requested and granted after the membership has ended, **together with Section 2.8**, which governs that redemption as an exchange.")

# ---------------------------------------------------------------- 15.1
rep("15.1 **Version.** These terms are version **v1.5**, effective **12 August 2026**.",
    f"15.1 **Version.** These terms are version **v1.6**, effective **{EFF}**.")

# ---------------------------------------------------------------- new 15.11 (after 15.10)
rep("Producer will also furnish any version as a PDF on request at no charge.\n",
    "Producer will also furnish any version as a PDF on request at no charge.\n\n"
    "15.11 **Original Guarantee Members keep v1.5.** An **\"Original Guarantee Member\"** is a Member whose membership was Subscribed, or paused under Section 1.2(a), at the start of the effective date of v1.6. **This version does not take effect for an Original Guarantee Member**, who remains on version v1.5, including its Bonus Beat given **in addition to** the drops, until a later version takes effect for that Member under Section 15.2. **A pause does not end that status. Cancellation, lapse, or non-renewal does**: a Member who later rejoins accepts the version then current, including Section 2.8. Because v1.6 makes no change for an Original Guarantee Member, no notice under Section 15.2 is required.\n",
    count=1)

(SRC / "terms-v1.6.md").write_text(text)
print("wrote", SRC / "terms-v1.6.md", len(text.splitlines()), "lines")
