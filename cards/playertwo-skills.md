# PlayerTwo skills

Source: https://github.com/TheDudeCommits/playertwo-sdk — Player Two / @TheDudee, MIT, commit `be1cb6c` (2026-12-23), 45 Agent Skills under `skills/` (`npx skills add TheDudeCommits/playertwo-sdk`), plain JavaScript and Three.js samples, any engine. And https://github.com/TheDudeCommits/playable-portfolio — MIT, commit `3b870e0` (2026-12-14), one skill `skills/playable-portfolio/` with an offline Python builder, design reference and example cabinets. Neither is a write-up of Knights on Bikes. Staged for the shared skill library: `playertwo-game-feel`, `playertwo-characters`, `playertwo-maps`, `playertwo-weapons`, `playable-portfolio`.

Rule. Use the craft skills for engine-agnostic browser game work, and the platform skills only when a game is going onto PlayerTwo.

- Start: `playertwo-start` routes a request to the other skills.
- Platform (PlayerTwo-specific): `playertwo-sdk`, `playertwo-saves`, `playertwo-rooms`, `playertwo-progress`, `playertwo-earn`, `playertwo-clips`, `playertwo-deploy`, `playertwo-listing`, `playertwo-mcp`, `playertwo-phone`, `playertwo-engines`, `playertwo-analytics`.
- Craft: `playertwo-game-feel`, `playertwo-controls`, `playertwo-front-end`, `playertwo-depth`, `playertwo-enemies`, `playertwo-weapons`, `playertwo-characters`, `playertwo-maps` (with `helpers/reach.mjs`), `playertwo-physics`, `playertwo-netplay`, `playertwo-rhythm`, `playertwo-performance`, `playertwo-loading`, `playertwo-stability`, `playertwo-accessibility`, `playertwo-verify`, `playertwo-scene-check`, `playertwo-production`.
- Look, sound, film: `playertwo-look`, `playertwo-lighting`, `playertwo-assets`, `playertwo-audio`, `playertwo-capture`, `playertwo-trailer`, `playertwo-montage`, `playertwo-quality-bar`, and styles `playertwo-style-cel`, `playertwo-style-pixel`, `playertwo-style-ps1`, `playertwo-style-lowpoly`, `playertwo-style-ink`, `playertwo-style-painted`.
- `playable-portfolio`: a walkable 3D arcade room for a creator's games, apps, demos or links, each cabinet designed from that project's own art, working offline and hostable as a static site.

The four staged craft skills are standalone Markdown; `playertwo-maps` adds a dependency-free reachability helper. They mention sibling skills by name, which is harmless when those are not installed.

Leave. Do not vendor the SDK, skills or portfolio builder into this repo; they stay upstream and, for the staged five, in the shared skill library. Do not install all 45 into the shared library: the platform group assumes PlayerTwo hosting, accounts and its MCP server. Skip `npx skills add` runs that write into every detected agent directory. Pin a commit hash.
