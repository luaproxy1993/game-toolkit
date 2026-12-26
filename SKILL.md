---
name: game-github-toolkit
description: >
  Search GitHub before inventing a game system, then file the winner in
  luaproxy1993/game-toolkit. Use when making a game, adding a mechanic or
  paradigm, choosing dialogue, content writes, or an art pipeline, or when
  the user says toolkit or better solution.
---

# Game GitHub toolkit

The toolkit is https://github.com/luaproxy1993/game-toolkit. The local checkout is `/Users/a123/grokmaker/game-toolkit`. If that directory is missing, clone the repo there. Cards in `cards/` are the decisions. Upstream stays at its own URL. First-party production-pipeline skills live in `skills/`; do not vendor third-party upstream source into this repo.

## Steps

1. Read `cards/`. If a card covers this job, follow that card. The research step is done when the work uses the card's rule.
2. If no card covers it, search GitHub. Keep a solution that is maintained, has a clear license, and already does the job. Prefer a tool used in released games, or a skill whose rule is more specific than its star count.
3. Add one card: source URL, license, the rule to keep, and what not to copy or migrate. Commit it and push to `main`.
4. A card is the decision. Do not vendor upstream source into this repo.
5. A campaign lock stays in that campaign. A card does not restate one game's speeches, flags, or endings.

Done when an existing card was the rule you followed, or the new card is on `main`.

## Before starting a new demo

Before starting a new demo, consult `index.json`, `templates/`, `modules/`, and `pitfalls/` in this repo. Pick the closest playable template by paradigm, snap on composable modules, and check the matching pitfalls. When a player drops any input, first answer the four pre-build questions from the matched template entry: what it will look like (`visual_anchor`), how it plays (`gameplay_loop` + `modules`), how much it costs to build (`estimated_cost`), and what the real deliverable or minimal playable slice looks like (`expected_outcome`). 开工前先回答四问：长什么样 / 怎么玩 / 多少消耗 / 实际效果。
