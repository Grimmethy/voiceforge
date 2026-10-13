# VoiceForge backlog

Shown in the dashboard tab. `- [ ]` open, `- [x]` done. Edit this file; the tab re-reads it on every load.

## Needs you
- [ ] Pick the brand narrator voice from the Kokoro voices once the first sample renders
- [ ] Confirm the Kokoro voice model licence allows ad use

## Next build
- [ ] Library schema + loader + validator (`server/core/library.py`); refuse assets without a licence field
- [ ] Seed a small CC0 music/SFX set with tags
- [ ] `/api/vo` batch narration with caching by text hash
- [ ] `/api/score`: LLM picks track and SFX cues; deterministic fallback by mood/tempo
- [ ] Route LLM calls through the Agent Manager pipeline, not direct Ollama (shared GPU)

## Done
- [x] Stub repo, tab and ports reserved
