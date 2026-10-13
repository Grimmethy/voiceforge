"""VoiceForge -- Flask backend (STUB).

Narration (Kokoro TTS) and an LLM-picked music + SFX score from a cleared library.

This is a scaffold in the house style (compare adforge/scriptforge/characterforge): a thin Flask app that
serves the static web UI in web/, a health route, a config route describing the planned contract, and the
backlog from Docs/BACKLOG.md. The planned /api/* routes return 501 until they are built. Binds 127.0.0.1 only
and is embedded as an <iframe> in the agent-manager dashboard (Forges group).
"""

import os
import re

from flask import Flask, jsonify, send_from_directory

_HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(_HERE)
WEB_DIR = os.path.join(ROOT, "web")
BACKLOG = os.path.join(ROOT, "Docs", "BACKLOG.md")
PORT = int(os.environ.get("VOICEFORGE_PORT", "7436"))

INFO = {
    "tagline": "Narration (Kokoro TTS) and an LLM-picked music + SFX score from a cleared library",
    "role": "Batch voice-over via TheAgent's Kokoro TTS sidecar, plus a scoring step where an LLM picks a music track and SFX cues from a curated CC0 / ad-cleared library. Each asset in `data/music/` and `data/sfx/` has a sidecar `.yaml` (mood, tempo_bpm, genre, length_s, license, source).",
    "phase": "Phase 3 (AdForge roadmap)",
    "port": 7436,
    "consumes": "ScriptForge's VO script and music brief; TheAgent's Kokoro TTS sidecar; the local model via Ollama",
    "consumed_by": "AdForge, CutForge",
    "deps": [
        "TheAgent Kokoro TTS sidecar reachable",
        "Seeded `data/music` + `data/sfx` library with tagged sidecars"
    ],
    "risks": [
        "Licensing gate before any ad goes public: every music/SFX asset must be CC0 or explicitly ad-cleared, and the Kokoro voice licence checked.",
        "Direct Ollama calls collide with the pipeline's resident model on the single 3090."
    ],
    "routes": [
        {
            "method": "POST",
            "path": "/api/vo",
            "desc": "batch narration lines -> audio files (Kokoro)"
        },
        {
            "method": "POST",
            "path": "/api/score",
            "desc": "music brief / shot list -> chosen track + SFX cue list (LLM over the tagged library)"
        },
        {
            "method": "GET",
            "path": "/api/library",
            "desc": "browse tagged music and SFX with licences"
        }
    ]
}

app = Flask(__name__, static_folder=None)


@app.after_request
def _no_frame_block(resp):
    # embedded as an <iframe> in the agent-manager dashboard
    resp.headers.pop("X-Frame-Options", None)
    resp.headers["Cache-Control"] = "no-store"
    return resp


def read_backlog():
    out, section = [], None
    if not os.path.exists(BACKLOG):
        return out
    with open(BACKLOG, encoding="utf-8") as f:
        for line in f:
            line = line.rstrip("\n")
            if line.startswith("## "):
                section = {"section": line[3:].strip(), "items": []}
                out.append(section)
            m = re.match(r"\s*- \[( |x)\] (.*)", line)
            if m and section is not None:
                section["items"].append({"done": m.group(1) == "x", "text": m.group(2).strip()})
    return out


@app.route("/")
def index():
    return send_from_directory(WEB_DIR, "index.html")


@app.route("/<path:path>")
def static_files(path):
    if path.startswith("api/"):
        return jsonify({"error": "not found"}), 404
    if os.path.isfile(os.path.join(WEB_DIR, path)):
        return send_from_directory(WEB_DIR, path)
    return send_from_directory(WEB_DIR, "index.html")


@app.route("/api/health")
def health():
    return jsonify({"ok": True, "app": "voiceforge", "stub": True})


@app.route("/api/voiceforge/config")
def config():
    return jsonify({**INFO, "url": os.environ.get("VOICEFORGE_URL", "http://localhost:%d" % PORT), "stub": True})


@app.route("/api/backlog")
def backlog():
    return jsonify(read_backlog())


def _not_built(*_a, **_k):
    return jsonify({"error": "not built yet", "app": "voiceforge", "see": "Docs/PRODUCT_SPEC.md"}), 501


app.add_url_rule("/api/vo", endpoint="r0", view_func=_not_built, methods=["POST"])
app.add_url_rule("/api/score", endpoint="r1", view_func=_not_built, methods=["POST"])
app.add_url_rule("/api/library", endpoint="r2", view_func=_not_built, methods=["GET"])

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=PORT, threaded=True)
