# Ink Studio

Source: https://github.com/siliconjungle/shapeshift-labs-ink-studio — MIT, about 1.5k stars, v0.1.0, `private: true`, not on npm, pushed 2026-11-27. Node 18+, no runtime dependencies. Sculpt signed-distance solids in JavaScript, bake them into pixel-art Gaussian splats on a fixed palette, render headless on the CPU or in WebGL 2. Skill: `ink-studio-pixel-splats`.

Rule. Use it for code-authored pixel-art 3D that must be reproducible: props, small dioramas, an 8-direction turnaround of one object, a time sheet of an animated scene. The scene file and its palette are the source; frames are regenerated, never hand-edited. Before a prop is done, render `turn` and look at every side, and clear every `stats` warning. Share one palette across a pack with `--output-palette` or an imported look.

It sits beside code-drawn FX such as `pixelfx` and the image-model sprite routes; it does not replace image generation for characters or [world-bible-pack](https://github.com/luaproxy1993/world-bible-pack) art. Rendered frames go to the normal sprite slicing and engine export.

Leave. Do not vendor the source, examples or docs here. Do not treat it as an editor or an online generator; the host supplies any UI. Browser WebGL and WebGPU, audio and show-control modules are less proven than headless rendering; pin a commit hash.
