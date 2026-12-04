# REPORT — Sell a Comb V2 (NO CANDIDATE)

- Bounty: `u-azazex-sell-a-comb-to-a-bald-man-in-one-line-f43277da` ($2, top 10)
- Live V1: R1 rank 205/2449, score 665904 (highest live one-liner score we hold)
- V1 text (NOT reused): life jackets for goldfish, $12 a pair
- V2 final candidate (new mechanism family — hearing aid for a statue, not safety gear for an animal):
  > Hearing aid for the Sphinx, $299: after 4,500 years of silence she finally heard the tourists, and her first words were — please stop touching the nose.
  (152 chars, 154 bytes)
- Local check: `python3 main.py` writes valid entry.txt (1–199 chars), mode 0644, deterministic across 2 runs. PASS.
- Verdict: **NO CANDIDATE — gate fails, V1 stays live. DO NOT SUBMIT.**

## Pairwise vs V1 (blind, judge criteria order: conviction → timing → originality → economy)

| Duel | Verdict | Why (1 sentence) |
|---|---|---|
| C09 Sphinx vs V1 | LOSE | V1's vest-inflates-in-0.4s is a working mechanism with an exact number; C09's aid works but its reason-to-buy is thinner. |
| C06 sloth treadmill vs V1 | LOSE | The treadmill does nothing surprising — the joke is only that sloths are slow, no mechanism. |
| C02 penguin flight school vs V1 | LOSE | The product fails (he falls); the pitch does not close the sale. |
| C05 rooster alarm vs V1 | LOSE | A rooster already crows at dawn, so the alarm adds no working mechanism. |
| C03 ghost deodorant vs V1 | LOSE | Decent smell mechanism, but a less concrete scene than V1's bowl. |

Head-to-head vs V1: **0/5** (need ≥ 4/5). FAIL.

## Pairwise vs top-3 winners of closed comps, same family (selling absurd / pitch)

| Opponent (closed final) | Verdict | Why (1 sentence) |
|---|---|---|
| sell-ice-penguin #9, 658792 — glacier cube, "propose with something she can't toss back into the sea" | LOSE | The glacier cube has a concrete closing mechanism (can't toss it back) plus a named witness; C09's ending is a quip, not a mechanism that closes the sale. |
| pitch-tank #1, 780861 — Afterbell, rings 10 minutes after your visitor gives up | LOSE | Afterbell's mechanism works and its second beat ("a little guilt") reframes the sale; C09's second beat is a punchline, not a consequence. |
| housecat #1, 772586 — headphones ate eleven meows, twelfth in coffee, into your keyboard | LOSE | Eleven meows stacks object + scene + working mechanism + escalation; C09 has one mechanism and no escalation. |
| (C06 sloth vs the same three) | LOSE ×3 | "Sloth is slow" is a trait, not a surprising mechanism, against all three winners. |

Winner-pattern gate (≥2/3 wins vs closed winners): **0/3**. FAIL.

## Conclusion

Best local candidate ties V1 (86.8 vs 86.8, z = 0.0) and loses every blind duel that matters. Submitting it would Force_Last-kill a live V1 at 665904 for a lateral ticket. **Pertahankan V1. NO CANDIDATE.**
