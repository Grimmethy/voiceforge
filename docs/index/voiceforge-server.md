# voiceforge: server/

<!-- wiki-index:start -->
Back to the [[doc/index/voiceforge|repo map]].

## files

- `server/app.py` -- A Flask stub app for VoiceForge that serves static files, health, config, backlog, and a partial TTS endpoint.
- `server/kokoro_client.py` -- A stdlib HTTP client that POSTs text to a Kokoro TTS sidecar and returns audio bytes.
- `server/library.py` -- A Python module indexing music and sound effect libraries with YAML sidecars and filtering by license type.
<!-- wiki-index:end -->
