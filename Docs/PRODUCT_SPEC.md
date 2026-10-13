# VoiceForge -- PRODUCT_SPEC (v0.1, stub)

Narration (Kokoro TTS) and an LLM-picked music + SFX score from a cleared library.

**Status:** STUB. The repo, Flask server, dashboard tab and ports exist so the plugin is visible and its backlog is tracked in Agent Manager. None of the routes below are built.
**Roadmap position:** Phase 3 (AdForge roadmap) -- see `SecondBrain/Projects/promptforge-ecosystem.md` (section 4) and `SecondBrain/Projects/adforge-project-status-and-backlog.md`.
**Port:** 7436 (127.0.0.1 only).

## Purpose
Batch voice-over via TheAgent's Kokoro TTS sidecar, plus a scoring step where an LLM picks a music track and SFX cues from a curated CC0 / ad-cleared library. Each asset in `data/music/` and `data/sfx/` has a sidecar `.yaml` (mood, tempo_bpm, genre, length_s, license, source).

## Planned contract
| Route | What it will do |
|---|---|
| `POST /api/vo` | batch narration lines -> audio files (Kokoro) |
| `POST /api/score` | music brief / shot list -> chosen track + SFX cue list (LLM over the tagged library) |
| `GET /api/library` | browse tagged music and SFX with licences |

Until built, each returns `501 {"error": "not built yet"}`.

## Connections
- **Consumes:** ScriptForge's VO script and music brief; TheAgent's Kokoro TTS sidecar; the local model via Ollama
- **Consumed by:** AdForge, CutForge
- Connects to siblings **only over HTTP**; no shared code.

## Needs before it works
- TheAgent Kokoro TTS sidecar reachable
- Seeded `data/music` + `data/sfx` library with tagged sidecars

## Risks and standing constraints
- Licensing gate before any ad goes public: every music/SFX asset must be CC0 or explicitly ad-cleared, and the Kokoro voice licence checked.
- Direct Ollama calls collide with the pipeline's resident model on the single 3090.
- Human-in-the-loop on publish, always: nothing here posts to the business account; PostForge owns publishing and its approve gate.

## Out of scope
Assembling video (CutForge). Training or cloning voices. Generating music with models (a possible later upgrade).

## Agent Manager integration
- `plugins.json` entry (key `voiceforge`, group `Forges`, lazy-started process `./.venv/bin/python server/app.py`, health `/api/health`).
- `register.js` is a documented no-op; the dashboard tab is `ui/voiceforge-tab.js`.
- The tab's "What to work on" panel reads `Docs/BACKLOG.md`.
