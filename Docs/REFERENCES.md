# Reference projects for VoiceForge

Scouted on GitHub (2026-10-13) as prior art for this project (narration and music). Read them for ideas, data models, pitfalls and
code worth adapting; check each licence before copying anything.

These are also the leads Agent Manager's **Scouted Repos** pipeline works on **when this repo is the active project**: it
only picks up leads whose "Relevant to" tag is exactly `voiceforge` (this repo's directory name) in the shared index
`UsefulProjectIndex/INDEX.md`. To add one, add a table row and a matching `### org/repo` note there, tagged with that name:

    | [org/repo](https://github.com/org/repo) | github | what it is | voiceforge -- why it matters here | lead |

## References

### [hexgrad/kokoro](https://github.com/hexgrad/kokoro)

Kokoro-82M TTS model (the narration voice in our plan).

**Why it matters here:** Upstream for the narration engine VoiceForge uses.

### [remsky/Kokoro-FastAPI](https://github.com/remsky/Kokoro-FastAPI)

Dockerized, OpenAI-compatible server for Kokoro.

**Why it matters here:** A drop-in HTTP service shape for VoiceForge's narration route, with voice mixing and timestamps.

### [nazdridoy/kokoro-tts](https://github.com/nazdridoy/kokoro-tts)

CLI text-to-speech tool using Kokoro.

**Why it matters here:** Small, readable usage of Kokoro with chunking and voice options.

### [facebookresearch/audiocraft](https://github.com/facebookresearch/audiocraft)

MusicGen and AudioGen audio generation library.

**Why it matters here:** Generated music/SFX as a possible later upgrade over a cleared library.
