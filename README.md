# VoiceForge

A planned sound tool for the video family: narration with Kokoro, plus music and sound effects picked from a cleared library.

**Status: a design, not a program yet.** The page shows the spec and backlog. See `Docs/PRODUCT_SPEC.md`.

`./run.sh` starts the page on http://127.0.0.1:7436. Tests: `.venv/bin/python -m unittest discover -s test`

## Part of a family
Each tool is its own small Flask app with a browser page, and also opens as a tab in Agent Manager's dashboard.
PromptForge (stills) -> SceneForge (layered scenes) -> VideoForge (moving clips) -> CutForge (the finished film).
StageForge (3D staging) and VoiceForge (voice, music, sound) are planned pieces.

MIT licence. The models and their weights have their own licences: check those before you use the output commercially.
