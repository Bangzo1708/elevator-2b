# What the Elevator Would Say — Round 2 entry notes

Bounty: `u-eager-stork-81-9647-what-the-elevator-would-say-90844958`
($2 winner-take-all, deadline 26 Nov 2026 22:35 WIB).
Round 1 ranked 637/1250 (49,0%). This round-2 line was written fresh
from zero; no round-1 file was read.

## The three candidates

All are one line, first-person elevator voice, ≤120 characters.

### A — the bouncer (CHOSEN)
> Eight people max. Nine of you got in. Somebody's getting off at the next floor, and I'm choosing who.
> 101 characters (106 after the round-2 wording polish, see below)

### B — stuck between floors
> We're stuck between floors. Good news: nobody has to pretend the weather is interesting anymore.
> 96 characters

### C — the mirror
> You check your hair in my mirror every morning. I never say a word. I'm a professional.
> 87 characters

## Why A won (explicit criteria)

1. **Paling nempel tema brief.** Weight/capacity limits are named in the
   judge brief ("weight limits, buttons and waiting") — A is built on the
   elevator's own posted limit, and the whole line could come from no
   other machine. B is situational (anyone can be stuck); C's mirror
   could belong to any room with a mirror.
2. **Paling orisinal.** Not the "going up?" cliché, not a doors-closing
   joke, not a pun. The elevator as a bouncer with the power to eject a
   passenger is a fresh angle; B's "good news" framing is a familiar joke
   structure, and C leans on the well-worn discreet-confessional trope.
3. **Paling berkesan di pandangan pertama.** A's kicker — "I'm choosing
   who" — is a sharp turn: the lift stops being furniture and becomes a
   menace with agency. It reframes the whole line on the last three
   words, which is exactly what criterion 2 of the judge brief rewards
   (the joke lands on the first read, with a turn/surprise). B's laugh
   is warm recognition, C's is a quiet smile; A gets the actual laugh.
4. **Every word works.** Short declarative beats, no setup to explain,
   no word wasted; the line reads like something the lift would say
   while the doors are still open.

## Wording polish (second genuine edit, same session)

After the first test run, "Nine of you got in." became "Nine of you
just got in." — "just" puts the lift in the moment, reacting as the
ninth passenger steps in, which sharpens the threat that follows.
Final line: 106 characters, still inside the 120 limit.

## Verification

- `python3 main.py` run twice; both runs wrote byte-identical
  `/output/entry.txt` (same sha256, see run log).
- Output: 106 characters, UTF-8, single line, no trailing newline,
  not whitespace-only — inside the gate (1–120 characters).
- No local grade exists for this bounty (RULES.txt: scorer and reference
  data stay on the server); the gate check above is the local check.
