# Build notes

- Read the kit RULES.txt: one short letter, max 700 characters, judged on reading as a real letter to a friend, one honest earned lesson, encouragement without flattery, plain-spoken relatability, and a closing line to hold on to.
- The letter was drafted and written into main.py in recorded Gemini CLI sessions (gemini-3.5-flash-lite; an earlier attempt hit the per-minute input-token quota and was retried after a wait). A first draft gave two lessons and flattered the friend, so a second recorded session rewrote it around a single lesson.
- Angle: the writer's own 3am panic-sell and wallet-refreshing scene earns the one lesson — desperate moves born from fear cost more than the initial loss — and the letter closes on the idea that expensive lessons only have to be paid once. Warmth and specificity over advice-stacking.
- Verified locally: `MAKEFUN_OUTPUT_DIR=/tmp/out-crypto-letter python3 main.py` prints 651 and writes the letter to entry.txt.
