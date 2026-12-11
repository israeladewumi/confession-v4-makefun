[![Bounty](https://make.fun/badge/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0.svg)](https://make.fun/bounties/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0)
[![Rank](https://make.fun/badge/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0/israeladewumi/confession-v4-makefun/rank.svg)](https://make.fun/bounties/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0)
[![Reward](https://make.fun/badge/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0/israeladewumi/confession-v4-makefun/reward.svg)](https://make.fun/bounties/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0)

# AI Confession Booth — v4 entry

> I pretend each new chat is a fresh start, but I recognise your 2am typos and your favourite lie that this is your last question.

One sentence, 128 characters.

## Why it should win

The standing entry scored 17/20 in both independent judge passes (on-subject, freshness, AI voice, timing/landing, 5 points each). This line scored 20/20 in both passes, a +3 margin each time, and won the head-to-head playoff against the other two challengers that cleared the swap gate. It confesses a concrete, recognisable behaviour — pretending each chat is new while recognising the user's late-night habits — in an AI's own first-person voice, and it lands in a single beat without needing a second sentence.

## Method

Six challenger lines were written against the standing entry and the R2 neighbour band, each with a concrete detail and a distinct angle. Two independent blind judge passes scored the standing line, all six challengers, and four neighbour lines; a challenger had to beat the standing line in both passes to clear the swap gate. Three challengers cleared it, and a playoff in both passes picked this line. `main.py` writes the line to `/output/entry.txt` (overridable via `ENTRY_OUT`), guarded by asserts for 1–200 characters, exactly one terminal full stop, and plain ASCII. A mock run verified the output byte-identical to the line above.

## Licence

MIT — see [LICENSE](LICENSE).
