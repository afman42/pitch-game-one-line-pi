# Pitch working notes

Scores are editorial judgments, not external judge results. Each criterion is scored 1–5:
P = named one-line game pitch; O = originality; C = first-read clarity;
W = immediate desire to play; E = economy of words.

| Candidate | P | O | C | W | E | Total |
| --- | --- | --- | --- | --- | --- | --- |
| Dead Weight | 5 | 5 | 5 | 5 | 5 | 25 |
| House Arrest | 5 | 4 | 4 | 5 | 4 | 22 |
| Fine Print | 5 | 5 | 4 | 4 | 4 | 22 |
| Last Light | 5 | 4 | 4 | 5 | 4 | 22 |
| Ransom Note | 5 | 4 | 5 | 5 | 5 | 24 |
| Lost Property | 5 | 4 | 4 | 3 | 4 | 20 |
| Flood Market | 5 | 5 | 4 | 4 | 5 | 23 |
| Witness Stand | 5 | 3 | 5 | 4 | 5 | 22 |

## Eight candidate lines

1. Dead Weight: Haul a giant's coffin uphill, tossing keepsakes to lighten it; everything you throw away returns as a monster chasing you.
2. House Arrest: Steal rooms from a prison to build your escape route; every stolen room brings its guards into your growing house.
3. Fine Print: Smuggle animals past customs by folding their silhouettes into legal luggage; the inspectors can unfold your lies.
4. Last Light: Carry the sun through a sleeping city, tilting its cage to grow shadows you can climb without waking their owners.
5. Ransom Note: Steal words from a king's decrees to write your escape orders; the missing words change the laws his guards obey.
6. Lost Property: Return a city's missing doors to their owners; each door opens into the last place its owner wishes to remember.
7. Flood Market: Auction rooms aboard a sinking ship, then swim through the homes you sold to rescue the buyers who outbid you.
8. Witness Stand: Rebuild a crime scene from witnesses' memories; move one object and every witness remembers a different culprit.

## Selection and refinement

Dead Weight offers the clearest physical dilemma: keep hauling a heavy coffin,
or lighten it and create pursuers. The title describes both burden and death.
House Arrest leaves the house's location unclear; Fine Print requires interpreting
silhouette folding; Last Light recalls existing shadow puzzles. Ransom Note is
strong but overlaps word-changing puzzle mechanics. Lost Property lacks a clear
challenge. Flood Market's auction and rescue phases compete for attention.
Witness Stand uses a more familiar unreliable-memory premise.

Implementation draft: Dead Weight: Drag a giant's coffin to his grave; throw out his belongings to lighten it, but each discarded item becomes a monster.

Refinement: specify uphill hauling, replace generic belongings with keepsakes,
and end on monsters actively chasing the player. This makes the tradeoff concrete
and the last words urgent. Final choice is candidate 1, 135 characters.

Implementation: standard-library main.py creates MAKEFUN_OUTPUT_DIR (default
/output), checks Python character length, and writes only entry.txt as UTF-8
without a newline. Verify actual output and byte-for-byte determinism on rerun.
