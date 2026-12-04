# STATUS — Sell a Comb V2

## Local scores per dimension (Strict Judge, 0–100; mean = local score)

Dimensions: C = Conviction (price/reason/nudge, pitch closes), T = Comic timing
(dead straight, laugh in last words), O = Originality (unexpected pair, not
comb/bald man retold), E = Economy (every word earns its place), S = Subject
fit (sells something absurd to the person who needs it least).

| # | Candidate (short) | C | T | O | E | S | Local |
|---|---|---|---|---|---|---|---|
| C01 | snowman SPF 50 | 84 | 82 | 80 | 84 | 90 | 84.0 |
| C02 | penguin flight school | 82 | 88 | 86 | 82 | 92 | 86.0 |
| C03 | ghost deodorant | 82 | 86 | 88 | 80 | 90 | 85.2 |
| C04 | mole sunglasses | 78 | 84 | 82 | 82 | 88 | 82.8 |
| C05 | rooster alarm clock | 84 | 86 | 84 | 84 | 90 | 85.6 |
| C06 | sloth treadmill | 80 | 90 | 86 | 86 | 92 | 86.8 |
| C07 | vampire sunscreen | 80 | 82 | 74 | 84 | 88 | 81.6 |
| C08 | camel snowplow | 78 | 82 | 84 | 82 | 88 | 82.8 |
| C09 | Sphinx hearing aid | 84 | 88 | 90 | 82 | 90 | 86.8 |
| C10 | penguin snow boots | 76 | 76 | 70 | 82 | 86 | 78.0 |
| C11 | bird ladder | 76 | 84 | 84 | 82 | 88 | 82.8 |
| C12 | shark toothbrush | 80 | 78 | 82 | 78 | 88 | 81.2 |
| C13 | penguin aircon | 78 | 82 | 80 | 80 | 88 | 81.6 |
| C14 | fish waterproof watch | 76 | 80 | 76 | 80 | 86 | 79.6 |
| C15 | owl reading glasses | 74 | 76 | 74 | 80 | 86 | 78.0 |

Pool (15 candidates): mean 82.85, SD 2.82 (population) / 2.92 (sample).

## V1 anchor (same rubric, scored blind alongside)

| Entry | C | T | O | E | S | Local | Live |
|---|---|---|---|---|---|---|---|
| V1 goldfish life jacket | 88 | 86 | 88 | 80 | 92 | 86.8 | R1 205/2449, 665904 |

## Resubmit gate (makefun-submit-rules)

- z = (86.8 − 86.8) / 2.82 = **0.0** (need ≥ 1.5). FAIL.
- Head-to-head V2 vs V1: **0/5** (need ≥ 4/5). FAIL.
- Pairwise vs closed winners: **0/3** (need ≥ 2/3). FAIL.
- **Verdict: NO CANDIDATE. V1 stays live; do not submit.**

## Local check

- `MAKEFUN_OUTPUT_DIR=/tmp/sellcomb-out python3 main.py` → entry.txt 152 chars / 154 bytes, valid 1–199, mode 0644, deterministic (2 runs byte-identical). PASS.
- main.py written fresh in this session, revised in 2 separate edit turns.
