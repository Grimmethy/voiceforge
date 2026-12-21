# Codebase Map

Where each file of voiceforge is, and what it is for. Written once by the wiki index from git's file list; add or correct
rows by hand. The last column of each table, Context, holds wiki links only.

## Section 1 — root folder

| File | What it is for | Context |
|---|---|---|
| `.gitignore` | Lists directories and file patterns to exclude from version control including Python, environment, and pipeline output paths. | [[doc/index/voiceforge-root]] |
| `README.md` | A stub project for narration and music scoring, with server and tab code but no real functionality built yet. | [[doc/index/voiceforge-root]] |
| `package.json` | It describes a voiceforge project with Kokoro TTS and LLM music scoring, implemented in Python and static web UI, currently a stub. | [[doc/index/voiceforge-root]] |
| `register.js` | It is a no-op module that exports an empty object so the plugin appears in plugins.json with a valid registerPath. | [[doc/index/voiceforge-root]] |
| `requirements.txt` | The file lists flask version 3.0 or higher as a dependency. | [[doc/index/voiceforge-root]] |
| `run.sh` | It creates a Python virtual environment, installs dependencies, and executes server/app.py on port 7436. | [[doc/index/voiceforge-root]] |

## Section 2 — `Docs/`

| File | What it is for | Context |
|---|---|---|
| `Docs/BACKLOG.md` | A backlog listing open tasks for voice selection, library schema, API endpoints, and LLM routing, plus one completed stub repo task. | [[doc/index/voiceforge-docs]] |
| `Docs/PRODUCT_SPEC.md` | A stub product spec for VoiceForge, a voice and music scoring service, detailing planned routes, connections, and constraints. | [[doc/index/voiceforge-docs]] |
| `Docs/REFERENCES.md` | The file lists four GitHub reference projects for VoiceForge with descriptions and reasons they matter. | [[doc/index/voiceforge-docs]] |

## Section 3 — `server/`

| File | What it is for | Context |
|---|---|---|
| `server/app.py` | A Flask stub app defining routes for health, config, backlog, and static files, with placeholder handlers for API endpoints. | [[doc/index/voiceforge-server]] |

## Section 4 — `test/`

| File | What it is for | Context |
|---|---|---|
| `test/test_app.py` | It defines six unittest test cases for a Flask app including health, config, backlog, route, 404, and index endpoints. | [[doc/index/voiceforge-test]] |

## Section 5 — `ui/`

| File | What it is for | Context |
|---|---|---|
| `ui/voiceforge-tab.js` | It registers a plugin tab renderer that POSTs to ensure-started, then embeds an iframe at port 7436. | [[doc/index/voiceforge-ui]] |

## Section 6 — `web/`

| File | What it is for | Context |
|---|---|---|
| `web/app.js` | It defines helper functions and an async load function that fetches API data and renders it into HTML elements. | [[doc/index/voiceforge-web]] |
| `web/index.html` | An HTML page titled VoiceForge displaying role, phase, routes, backlog, dependencies, and risks via JavaScript. | [[doc/index/voiceforge-web]] |
| `web/style.css` | Defines CSS variables, layout classes, card styles, table styles, and backlog section styles for a dark-themed interface. | [[doc/index/voiceforge-web]] |
