"""Thin HTTP client for the TheAgent Kokoro TTS sidecar (stdlib only).

Base URL and voice come from KOKORO_URL and KOKORO_VOICE. The request body shape and the speech
path are assumptions about the sidecar; verify them against the running sidecar before relying on them.
"""

import json
import os
import urllib.error
import urllib.request

KOKORO_URL = os.environ.get("KOKORO_URL", "http://127.0.0.1:8880")
KOKORO_VOICE = os.environ.get("KOKORO_VOICE", "af_heart")
SPEECH_PATH = "/v1/audio/speech"
TIMEOUT_S = 30.0


class KokoroError(Exception):
    """Base class for Kokoro client errors."""


class KokoroUnreachable(KokoroError):
    """The sidecar could not be reached (refused, DNS failure, timeout)."""


class KokoroLineError(KokoroError):
    """The sidecar was reached but rejected this line."""


def synthesize(text):
    """POST one line of text to the sidecar and return the audio bytes."""
    payload = json.dumps({"input": text, "voice": KOKORO_VOICE}).encode("utf-8")
    req = urllib.request.Request(
        KOKORO_URL.rstrip("/") + SPEECH_PATH,
        data=payload,
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=TIMEOUT_S) as resp:
            return resp.read()
    except urllib.error.HTTPError as exc:
        raise KokoroLineError("sidecar rejected line: HTTP %d" % exc.code) from exc
    except (urllib.error.URLError, OSError) as exc:
        raise KokoroUnreachable("kokoro sidecar unreachable at %s: %s" % (KOKORO_URL, exc)) from exc
