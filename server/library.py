"""Library index and licence gate for VoiceForge.

Indexes data/music/ and data/sfx/. Each asset is a media file paired by stem with a flat
`key: value` sidecar .yaml. A sidecar that cannot be read, lacks a required field, or has no media
file is excluded with a reason; nothing raises. query_cleared() returns only assets whose licence
is CC0 or ad-cleared (default-deny).

Sidecars are read by a small stdlib parser, so no PyYAML dependency is needed.
"""

import os
import re

_HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(_HERE)
MUSIC_DIR = os.path.join(ROOT, "data", "music")
SFX_DIR = os.path.join(ROOT, "data", "sfx")

REQUIRED_FIELDS = ("mood", "tempo_bpm", "genre", "length_s", "license", "source")
CLEARED_LICENSES = frozenset({"cc0", "ad-cleared"})

_KEY_RE = re.compile(r"^([A-Za-z_][A-Za-z0-9_]*) *:(.*)$")


def _scalar(raw):
    value = raw.strip()
    if value[:1] in ("'", '"'):
        end = value.find(value[0], 1)
        if end == -1:
            raise ValueError("unterminated quoted value")
        return value[1:end]
    return value.split(" #", 1)[0].strip()


def parse_sidecar(text):
    """Parse a flat `key: value` sidecar. Raises ValueError on a line it cannot read."""
    fields = {}
    for lineno, line in enumerate(text.splitlines(), 1):
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        if line[:1].isspace():
            raise ValueError("line %d: indented content is not supported" % lineno)
        match = _KEY_RE.match(line)
        if not match:
            raise ValueError("line %d: not a 'key: value' pair" % lineno)
        fields[match.group(1)] = _scalar(match.group(2))
    return fields


def _index_dir(kind, directory, assets, exclusions):
    if not os.path.isdir(directory):
        return
    names = sorted(os.listdir(directory))
    media = {}
    for name in names:
        stem, ext = os.path.splitext(name)
        if ext.lower() != ".yaml" and os.path.isfile(os.path.join(directory, name)):
            media.setdefault(stem, name)
    for name in names:
        stem, ext = os.path.splitext(name)
        sidecar = os.path.join(directory, name)
        if ext.lower() != ".yaml" or not os.path.isfile(sidecar):
            continue
        try:
            with open(sidecar, encoding="utf-8") as handle:
                fields = parse_sidecar(handle.read())
        except (OSError, UnicodeDecodeError, ValueError) as exc:
            exclusions.append({"sidecar": sidecar, "reason": "unreadable sidecar: %s" % exc})
            continue
        missing = [f for f in REQUIRED_FIELDS if not fields.get(f)]
        if missing:
            exclusions.append({"sidecar": sidecar,
                               "reason": "missing or empty required field: %s" % ", ".join(missing)})
            continue
        if stem not in media:
            exclusions.append({"sidecar": sidecar, "reason": "no media file with stem %r" % stem})
            continue
        asset = {"kind": kind, "stem": stem, "media": os.path.join(directory, media[stem]),
                 "sidecar": sidecar}
        for f in REQUIRED_FIELDS:
            asset[f] = fields[f]
        assets.append(asset)


def index_library(music_dir=MUSIC_DIR, sfx_dir=SFX_DIR):
    """Return (assets, exclusions) for both library directories. A missing directory is empty."""
    assets, exclusions = [], []
    _index_dir("music", music_dir, assets, exclusions)
    _index_dir("sfx", sfx_dir, assets, exclusions)
    return assets, exclusions


def query_cleared(music_dir=MUSIC_DIR, sfx_dir=SFX_DIR):
    """Return only assets whose licence is CC0 or ad-cleared. Anything else is denied."""
    assets, _ = index_library(music_dir, sfx_dir)
    return [a for a in assets if a["license"].strip().lower() in CLEARED_LICENSES]
