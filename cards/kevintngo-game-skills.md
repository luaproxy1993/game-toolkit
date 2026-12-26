# Kevin T. Ngo game skills

Source: three repositories by @kevin_t_ngo.

- https://github.com/kevintngo/inkloop — MIT, commit `0e22193` (2026-12-23). A collection of art styles for coding agents; currently one skill, `skills/rune/` (Rune, Medieval Storybook), with `references/` (drawing, motion, canvas, review, plates), `scripts/` (`create.mjs`, `measure.py`, `pack.mjs`) and `assets/` (pen and paper kit, illustration and three small games). Install upstream with `npx skills add kevintngo/inkloop --skill rune`. Staged as `rune`.
- https://github.com/kevintngo/paper-city-skill — **no explicit LICENSE**, commit `5994ac6` (2026-11-27). Published as an installable public skill for fal Agent and other agents. One skill, `paper-city-room/`: `SKILL.md`, `build.py`, the Paper City engine as `viewer.html` (bundles Three.js, MIT), `references/` and `images/`. Staged as `paper-city-room`, with the missing licence flagged.
- https://github.com/kevintngo/game-dev-guide — **no explicit LICENSE**, commit `5a632f1` (2026-12-03). Not a skill: an Astro + Three.js visual field guide, 42 concepts in 7 topics, each with a live 3D demo and a prompt line, plus guides to whole games made with models on fal.

Rule. Use `rune` when the user asks for Rune, illuminated borders, heraldic creatures, ornamental lettering or a hand-inked medieval storybook look, for illustrations, icons, interfaces, animation or small games. Use `paper-city-room` when the user wants a place drawn as one hand-drawn pencil-and-crayon city block that plays live as an interactive HTML preview, written as one `room.js` and drawn by the bundled engine, with no image or video model. Use the game dev guide as a reading and prompt reference for feel, camera, feedback and similar concepts.

Leave. Do not vendor these repositories into this repo. Paper City and the game dev guide state no licence, so treat them as all rights reserved by the author: keep the staged Paper City copy for personal use, link upstream, and do not redistribute or relicense either. Do not copy Starglade from this author; it has no licence either. Pin a commit hash.
