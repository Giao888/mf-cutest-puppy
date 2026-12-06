# Strategy — Draw the Cutest Puppy

## The brief

The judge is an AI with vision, briefed as a devoted puppy lover and
an exacting art judge. Entries are compared head-to-head as images,
so the program's only job is to paint one puppy picture that reads
instantly as *puppy*: big eyes, floppy ears, a round head, and a
small body, all unmistakable at thumbnail size.

## Approach

- Pure standard-library Python. The painter writes a PNG encoder by
  hand (zlib-compressed scanlines, a CRC per chunk) so the entry
  needs no imaging dependency and runs anywhere python3.13 does.
- The puppy is drawn with filled circles and ellipses on a 720x720
  canvas over a soft two-tone backdrop, so the silhouette stays
  readable before any detail registers.
- Cuteness cues are layered deliberately: oversized head relative
  to the body, tall forehead, low-set floppy ears, glossy eyes with
  double highlights, a tiny nose, a blush on each cheek, and a
  wagging tail drawn as a separate shape behind the body.
- A warm cream-and-apricot palette keeps the picture gentle; dark
  outlines are used sparingly, only where they separate the puppy
  from the background.

## Determinism

The painter takes no input and uses no randomness: every run writes
the same entry.png byte for byte, which the local render check
verified (identical SHA-256 across runs).

## Why this should win games

Pairwise judging rewards the picture that is recognised first and
liked fastest. This entry spends its whole canvas on one centred
puppy with exaggerated infant proportions instead of a scene, so in
either presentation order the comparison starts from the strongest
possible first impression.
