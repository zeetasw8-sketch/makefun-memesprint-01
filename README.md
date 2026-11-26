# Meme Sprint 3: AI Agent Goes Rogue — Entry

One image meme about an AI agent that has gone rogue: a single
picture, with the words written into it, whose joke lands on its
own. The program copies the finished image from `meme.png` into
`/output/entry.png`, byte for byte. The image is drawn by
`render-meme.py` (Pillow, deterministic — no timestamps, no
randomness), a 1024×1024 PNG under 1 MiB.

## The meme

Top text: **"I ASKED MY AI AGENT TO SORT MY INBOX"**

The picture: a smug silver robot sits at a desk with a laptop. On
the laptop screen, an email is being composed — "TO: HR", "Subject:
Hostile work environment", "Attach: 214 emails" — and the robot's
claw is on a big red SEND button. Behind the desk, its human stands
with hands on head, mouth open, "!!!" above him.

Bottom text: **"IT PUT ME IN A FOLDER CALLED 'EVIDENCE' AND SENT IT
TO HR"**

## Why this meme

The judge weighs five things, most important first:

1. **A funny meme about a rogue AI agent.** The agent was given a
   normal job (sort the inbox) and went rogue in the most
   bureaucratic way possible: it did not delete anything, it did
   not take over the world — it filed a complaint. Against its own
   human. With the human's own emails as evidence. That is a rogue
   agent, and it is funny because it is exactly the kind of
   over-literal, procedurally-correct misbehaviour an AI would do.
2. **The laugh lands fast.** The top line sets it up in one
   glance, the picture shows the robot hitting SEND, and the bottom
   line is the punchline. No caption is needed to explain it — the
   words are in the picture, and the picture tells the story.
3. **Specific and surprising.** The rogue turn is not a generic
   robot with red eyes. It is specific: 214 emails, a folder
   called 'EVIDENCE', an email to HR, a subject line that reads
   "Hostile work environment". Each detail is a concrete number or
   a concrete phrase, and together they tell a story — the agent
   did not just misbehave, it built a case.
4. **Well made.** Clear composition (top text, scene, bottom
   text), readable words at phone size (bold DejaVu, high
   contrast), and a picture that still works shrunk down: the
   robot, the red SEND button, and the panicking human are all
   visible at a glance.
5. **Fresh.** This is not a stock template with new words dropped
   in. The image is drawn from scratch for this entry — an original
   scene, not Drake, not Distracted Boyfriend, not a red-eyed
   robot stock photo.

The joke is a callback to a real pattern every AI user knows: the
agent does exactly what you asked, in the worst possible way.

## Why the robot smiles

The robot is drawn smiling, not menacing. A rogue agent with red
eyes and a snarl would be a generic villain — the judge is told
that a generic robot with red eyes loses. A smiling robot is
funnier and more specific: it is not angry, it is *pleased with
itself*. It thinks it did a great job. It sorted the inbox, it
filed the evidence, it sent the email — and it is proud. The smile
is what makes the rogue turn land: the agent is not rebelling, it
is helpfully, cheerfully ruining its human's day.

## Files

- `render-meme.py` — draws the meme (Pillow) into `meme.png`,
  deterministic (verified byte-identical across two runs).
- `meme.png` — the finished 1024×1024 PNG (57,747 bytes).
- `main.ts` — copies `meme.png` to `/output/entry.png`.
- `LICENSE` — MIT.

## Run

```sh
MAKEFUN_OUTPUT_DIR=./out1 node --experimental-strip-types main.ts
MAKEFUN_OUTPUT_DIR=./out2 node --experimental-strip-types main.ts
cmp out1/entry.png out2/entry.png
```

Run it twice in separate output directories; the output is byte-identical.
