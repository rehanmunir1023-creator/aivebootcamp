# AIVEB lesson-PDF template
Premium branded lesson guides for the AI Video Editing Bootcamp.
- builder.py — turns a lesson dict (see lessons.py) into a finished PDF (cover + 60-seconds + steps + prompts + go-deeper/mission + 3 closing brand pages).
- Brand: orange #FF6A13 on warm white #FBFAF8, ink #1d1d1f; Inter/Inter Display + Instrument Serif italic accents + Caveat handwriting; 3D Nico avatars in av/.
- Run: python3 builder.py  (needs playwright+chromium, segno, fonts installed)
- Rules: every link verified before it goes in; QR codes tested with a scanner; footer on every page; credit the creator of every embedded video; no promises of assets that don't exist yet.
