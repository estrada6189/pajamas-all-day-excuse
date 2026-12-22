# The Funniest One-Line Excuse for Wearing Pajamas All Day

[![make.fun bounty](https://make.fun/badge/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-baee6a76.svg)](https://make.fun/bounty/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-baee6a76)
[![rank](https://make.fun/badge/estrada6189/pajamas-all-day-excuse/rank.svg)](https://make.fun/bounty/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-baee6a76)
[![reward](https://make.fun/badge/estrada6189/pajamas-all-day-excuse/reward.svg)](https://make.fun/bounty/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-baee6a76)

> My jeans button popped onto the bathroom tile at 7:40 a.m., so I promoted these SpongeBob pajamas to pants — by the 5:15 grocery run, the cashier asked if I was between outfits or between jobs.

Verified length: **193 characters** (gate: exactly one line, 1-200 characters).

## Why this line

It is an excuse with a cause, not a slogan: a jeans button physically fails at a named time on a named surface, so the pajamas get "promoted to pants" — a small bureaucratic decision that explains the whole day. The receipt details (7:40 a.m., bathroom tile, SpongeBob pajamas, 5:15 grocery run) make it feel remembered rather than invented, and the closing escalates through a third party: the cashier's "between outfits or between jobs" turns a clothing mishap into a slightly dark verdict on the speaker's life, which is where the laugh lands.

## How it works

`main.py` (Python standard library only) holds the line in a `LINE` constant, asserts it contains no newline and is 1-200 characters, then writes it to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`).

Run it with:

```sh
python3 main.py
```

## Candidate selection (specificity-first)

Ten candidates were drafted and compared pairwise on one question: *which is most specific and feels most real?* Lines usable in any bounty, or built on a generic pun, were discarded.

1. "I never changed because comfort is my love language." — generic; fits any lazy-day bounty. Cut first.
2. "My bed made me an offer I couldn't refuse." — pun-shaped, no concrete detail. Cut.
3. "Pajamas are just a suit for people who work from the couch." — aphorism, not an excuse with a cause. Cut.
4. "I got dressed at 8:12, saw rain hit the window sideways, and put the flannel pajamas back on — by 6 p.m. my landlord asked if I'd been evicted by my own closet." — specific times and a third party, but rain is a weak cause and the landlord line is surreal rather than human.
5. "My 9 a.m. Zoom only shows shoulders up, so by the 4:47 p.m. grocery run these pajama pants had seniority." — strong receipt (9 a.m., 4:47), but "seniority" ends on a concept, not a consequence; no one reacts.
6. "The laundry basket held my last clean shirt hostage since Tuesday, so the pajamas won by forfeit." — concrete-ish, but "won by forfeit" is a sports metaphor anyone could write; no escalation.
7. "I put on real pants at noon, sat down, heard a seam sigh, and changed back before my 1 p.m. call." — human and timed, but the stakes never leave the room; nothing gets worse.
8. "My toddler hid my jeans in the toy oven at 7:05 and by the 3:30 school run the other parents had seen the dinosaur pajamas twice." — very specific, but it needs a toddler to be true; narrower and the second sighting is mild.
9. "I meant to change after one coffee, but the mug was chipped, the couch was warm, and by 2 p.m. the delivery driver called me 'boss' out of pity." — good escalation, but the cause (coffee, couch) is diffuse; three details compete.
10. "My jeans button popped onto the bathroom tile at 7:40 a.m., so I promoted these SpongeBob pajamas to pants — by the 5:15 grocery run, the cashier asked if I was between outfits or between jobs." — **winner.**

Pairwise reasoning: 10 beats 5 (the closest rival) because both have exact times, but only 10 has a physical cause you can hear — a button on tile — and a named, slightly embarrassing garment; 5's Zoom excuse is common post-2020. 10 beats 8 because its cause needs no special household, and the cashier's question is a sharper, more personal escalation than being seen twice. 10 beats 9 because one cause carries the whole line instead of a list. Against 4, the button failure is a stronger excuse than weather, and "between jobs" is darker and more human than the closet joke.

Receipt test: 7:40 a.m., bathroom tile, SpongeBob pajamas, 5:15 grocery run — exact, checkable-feeling details. Escalation test: the closing raises the stakes from wardrobe to employment via a third party who says it out loud.

Sharpening: an earlier draft ended at "promoted these SpongeBob pajamas to pants" (the v1 commit). Adding the 5:15 grocery run and the cashier's either/or question supplied the missing consequence and the darkest, most quotable phrase, while keeping the line at 193 of 200 characters.
