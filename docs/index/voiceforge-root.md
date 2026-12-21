# voiceforge: root folder

<!-- wiki-index:start -->
Back to the [[doc/index/voiceforge|repo map]].

## files

- `.gitignore` -- Lists directories and file patterns to exclude from version control including Python, environment, and pipeline output paths.
- `README.md` -- A stub project for narration and music scoring, with server and tab code but no real functionality built yet.
- `package.json` -- It describes a voiceforge project with Kokoro TTS and LLM music scoring, implemented in Python and static web UI, currently a stub.
- `register.js` -- It is a no-op module that exports an empty object so the plugin appears in plugins.json with a valid registerPath.
- `requirements.txt` -- The file lists flask version 3.0 or higher as a dependency.
- `run.sh` -- It creates a Python virtual environment, installs dependencies, and executes server/app.py on port 7436.
<!-- wiki-index:end -->
