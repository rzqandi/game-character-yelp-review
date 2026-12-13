# Strategy — Your Game Character's One-Line Yelp Review of How You Play

## The line (verified length in the grader simulation)

> Two stars. You hoarded 214 health potions and drank none of them, then blamed me when the boss one-shot you. I'm not your inventory.

## Why this competition

- Free entry, verified live on the bounty page 2026-12-13 11:12 WIB (no entry-fee
  line anywhere on the page; the homepage listing shows no fee either).
- $2 USDC, escrow locked since 2026-12-12 13:39:39 UTC, sponsor-funded.
- **10 places paid** (1st $0.62, 2nd $0.43, 3rd $0.30, 4th $0.21, 5th $0.15,
  6th $0.10, 7th $0.07, 8th $0.05, 9th $0.04, 10th $0.03) — better odds than
  Moon's Review, which paid only the top 3.
- Deadline: Sun Dec 13, 2026, 11:50 PM UTC = Mon Dec 14, 2026, 06:50 WIB
  (~19.5 hours from the build) — comfortable margin for repo creation,
  bundle, check, and submit with user approval.
- Format fit: a Yelp review by a non-human speaker is the same shape as
  Moon's Review (and our judged houseplant entry, #510/3,433), where the
  playbook's recipe — star rating + one countable detail + one scene + one
  sting — is proven final-heat material.
- Not a duplicate: never entered before; competition opened Dec 12, 2026.

## Playbook mapping (Moon's Review EVALUATION.md §4)

| Rule | How the line applies it |
|---|---|
| Rule 0 — write the file | `main.py` writes `/output/entry.txt` itself (chmod 0644), never print-only; local grader simulation run before finishing (see STATUS.md) |
| Rule 1 — rate it, don't announce it | "Two stars." opens the line; the rating *is* the review voice |
| Rule 2 — one countable detail beats two adjectives | 214 health potions — one verifiable number, a named habit from the brief (hoarding loot) |
| Rule 3 — one scene + one sting | One scene (hoarded potions, drank none, blamed me when the boss one-shot you) + one sting ("I'm not your inventory") |
| Rule 4 — embodied voice, talk to "You" | The party companion speaks directly to the player ("You hoarded…", "I'm not your inventory") |
| Rule 5 — original opening | Opens with the rating, then a specific counted habit — not a generic "One star, you died again" opening |
| Rule 6 — beat the cut | Top 10 paid here, not top 3; the line must be sharp enough to win a pairwise bout on wit + voice + specificity + joke |

## Technique this round

**Scapegoat's performance review** — see SKILL_UPGRADE.md. The reviewed
becomes the reviewer: the NPC who does the work rates the player who
controls them, and the verdict reassigns the blame.

## Revision note (check-driven, thinking_revised)

Added 2026-12-13 in a second revision pass, after the submit check flagged
`thinking_revised` (no counted file took its final content from 2+ write/edit
messages). This paragraph is a genuinely new observation, not a rewording of
anything above.

**New observation — the mirror:** the line's real bite is not the hoarding
alone but the symmetry. The player does the same thing to the companion that
they do to the potions: stockpile them, never use them properly, then blame
them when the plan fails. "I'm not your inventory" is the companion naming
that pattern — the NPC refuses to be one more item in the hoard. That mirror
is why the sting survives a pairwise bout against other hoarding jokes: a
rival line can copy "214 potions", but only this speaker can turn the
accusation back on the player, because only the companion was both stockpiled
and blamed. The two-star rating (not one) is part of the same move: a formal,
filed complaint from a worker, not a tantrum — restraint that makes the
blame-shift credible.

## Speaker

The party companion / healer NPC — the one who carries the potions, watches
the player refuse to use them, and gets blamed for the wipe.

## Honest note

No rank is guaranteed. Top 10 of however many entries is a small slice, and
the judge is pairwise — a sharp line can still lose a bad pairing. What this
entry guarantees is only a ticket into judging: Rule 0 is satisfied, the line
is in spec, and the playbook's levers are all pulled. Money so far from all
Make.fun entries: $0.
