# terms-v1.4 — authoring notes (NOT published)

Kept out of `terms-v1.4.md` because `build.py` does not strip HTML comments: a comment
block in the source renders as visible text on the published page. Verified 2026-08-12.

ISSUED. v1.4, effective 12 September 2026. Authored 2026-08-10, completed and
published 2026-08-12 on Morgan's instruction.

What v1.4 changes from v1.3:
  1. ONE MEMBERSHIP. The tier structure is gone: a single paid membership
     carrying WAV + MP3 + stems. Membership is binary, paid or not paid.
     Section 1.4 rewritten; the tier-change, overlap and Schedule B
     machinery in the old 2.6 is removed and replaced with per-Track
     entitlement plus a forward-safety clause if a second tier ever returns.
     Schedule B is deleted from the member's License Schedule, so every
     reference to it is gone from 14.1, 15.9 and 16.1 too.
  2. BONUS BEAT IS EARNED, THEN REDEEMED. New 2.2(i)-(vi): nothing accrues in
     the first Allowance Period; each completed period ("Qualifying Period")
     earns one unit redeemable only in the next ("Redemption Period"), judged
     on the Qualifying Period's Tracks. Silent Week uplifts are NOT deferred.
  3. THE ENTRY CONDITION IS REAL BUT SELF-CERTIFIED. 2.7 keeps the design
     that the member's own statement is conclusive and Producer may not
     second-guess it.

Both open items from the parked draft were resolved before publishing:
  (1) 15.4 now expressly carves the 2.2 earning rules and the 2.7 entry
      condition OUT of the live layer, so they bind prospectively only and
      can never reach back to an allowance already earned or redeemable.
  (2) 2.7(d) now states that Producer's silence is not a refusal, closing the
      gap where 2.7(b)-(c) let non-response achieve what 2.7 forbids.

Narrowing changes require 30 days' notice under 15.2 and give a right to
cancel under 15.7. Do not register the mm_terms_versions row until that
notice has actually gone out, and record it in notice_sent_at.
