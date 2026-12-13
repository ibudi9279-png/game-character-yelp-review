# Build log — game-character-yelp-review

Competition: `u-azazex-your-game-character-s-one-line-yelp-review-d1c01153`
Gate: `/output/entry.txt` UTF-8, 1–199 characters, not only whitespace.
Judge: wit, character voice, specificity, joke landing; star-rating energy
and one concrete player habit required.

## Candidates drafted (~10)

1. Hoarded 99 elixirs, died to a tutorial slime — discarded: the brief's own
   example, the most crowded lane in the field.
2. Left AFK facing a swamp wall all afternoon — discarded: same reason.
3. Respawned into the same lava pit 47 times — discarded: same reason.
4. Skipped every cutscene, then asked who the villain was — discarded.
5. Rage-quit at the boss's last 2% health — discarded.
6. Three hours sculpting cheekbones, then a bucket helmet for +4 defense;
   wedding portrait is a bucket, mother framed it — strong, kept as runner-up.
7. Bunny-hopped 9,412 times toward the dragon to level Acrobatics; the
   dragon applauded slowly with one claw — strong, but the habit is niche.
8. Warhorse whistled onto a roof at 2:47 a.m., loaded with 612 iron ingots,
   ridden off a cliff to test fall damage — funny, voice less clear.
9. Proposed marriage, reloaded the save 17 times until she said yes —
   save-scumming lane already claimed in the competition chat.
10. **Chosen:** paladin whose player forged 1,000 iron daggers in his name
    to grind smithing, sold all 1,000 to Marta at dawn, bankrupted her by
    lunch; she guards the gate now — with one.

## Why the chosen line

- Fresh habit (crafting grind + merchant dumping) instead of the five
  example habits thousands of entries share.
- Three beats: oath/identity, exact count with a dawn-to-lunch clock,
  then a social consequence — Marta's new job — closed by a two-word sting.
- One filled star up front, Yelp format doing part of the joking.
- 196 of 199 characters used; every word earns its place.

## Tests

- Ran twice into separate temp output dirs: byte-identical `entry.txt`,
  196 characters, single line, no trailing newline.
- Negative tests: the guard rejects blank, multi-line, over-length, and
  star-less text with exit 1.
- Revision after the first test run: the guard originally only checked for a
  leading ★; it now requires exactly five star glyphs (at least one filled)
  plus review text after them, so a malformed rating can never ship.
  Re-ran both output dirs (still byte-identical) and the negative tests,
  including six-star, zero-filled, and rating-only inputs — all rejected.
