# Kênh Boxing Money Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Turn an approved topic into a reviewed, publishable video, then make the first one.

**Architecture:** Each video is a folder `boxing-money/videos/NN-slug/` holding its script, facts and own scene code. Shared modules handle fact checks, narration, rendering and publishing. Scenes are timed from the narration.

**Tech Stack:** Python 3, numpy, OpenCV, Pillow, kokoro-onnx 0.7.0, ffmpeg, pytest.

**Spec:** `docs/superpowers/specs/2026-12-31-kenh-boxing-money-design.md`

## Global Constraints
- Long video: 8–10 minutes, 1920x1080. Short: 45–60 seconds, 1080x1920. Both 24 fps, H.264 + AAC, -14 LUFS.
- Every number in a script: 2 independent sources or 1 primary document.
- No fight footage, press photos or other channels' scripts.
- Nothing is uploaded unless `approved.json` holds the SHA-256 of that exact `final.mp4`.
- English script plus Vietnamese translation.
- Kokoro model files are downloaded to a cache, never committed.

## Review Focus
- Number in the narration with no fact entry: the check fails and names it (Task 1).
- Two links from the same site: counted as one source (Task 1).
- Video re-rendered after approval: approval no longer valid (Task 4).
- "$1.1 million" or "35%" misread by the voice: spoken form is written out (Task 2).
- Name or caption running off screen: captions stay within the safe area (Task 3).

### Task 1: Script and fact check
**Files:** Create `boxing-money/check.py`, test `boxing-money/tests/test_check.py`
**Interfaces:** Produces `check(folder: Path) -> list[str]` (empty = pass). Reads `script.json` = `[{"id", "en", "vi", "facts": [fact_id]}]` and `facts.json` = `{fact_id: {"value": str, "sources": [url], "primary": bool}}`.
- [ ] Write failing tests: a line containing `$50,000` with no fact returns one error containing `$50,000`; a fact with two `espn.com` links and `primary: false` fails; two different domains pass; one source with `primary: true` passes; an empty `vi` fails.
- [ ] Run `pytest boxing-money/tests/test_check.py`, expect import failure.
- [ ] Implement `check`. A line needs a fact when it contains a digit; compare registered domains without `www.`.
- [ ] Run again, expect PASS. Commit.

### Task 2: Narration
**Files:** Create `boxing-money/voice.py`, `boxing-money/get_voice.sh`, test `boxing-money/tests/test_voice.py`
**Interfaces:** Produces `spoken(text: str) -> str` and `narrate(folder: Path, voice: str) -> list[dict]`, writing `voice.wav` and `timing.json` = `[{"id", "start", "end"}]` in seconds.
- [ ] Write failing tests: `spoken("$1.1 million")` = `one point one million dollars`; `spoken("35%")` = `thirty-five percent`; `spoken("$50,000")` = `fifty thousand dollars`; two narrated lines never overlap and peak stays at or below 1.0.
- [ ] Run, expect failure. Implement with 0.35 s between lines; `get_voice.sh` fetches the two `model-files-v1.0` files from the kokoro-onnx GitHub release.
- [ ] Run again, expect PASS. Commit.

### Task 3: Drawing and rendering
**Files:** Create `boxing-money/stage.py`, test `boxing-money/tests/test_stage.py`
**Interfaces:** Consumes `timing.json`. Produces `captions(script, timing) -> list[dict]` and `render(folder: Path, size: tuple[int, int]) -> Path`. Each video's `scenes.py` exposes `draw(line_id: str, t: float, size) -> ndarray`.
- [ ] Write failing tests: a two-line sample renders at the requested size and 24 fps; audio and picture lengths differ by less than 0.1 s; every caption box stays 5% inside each edge.
- [ ] Run, expect failure. Implement, reusing the ink line from `hai-ong/lib.py` with canvas size as a parameter; render segments in parallel and pipe to ffmpeg.
- [ ] Run again, expect PASS. Send a still image of the characters and one scene for approval before drawing the full video. Commit.

### Task 4: Packaging, approval and publishing
**Files:** Create `boxing-money/publish.py`, test `boxing-money/tests/test_publish.py`
**Interfaces:** Produces `approve(folder: Path) -> None`, `is_approved(folder: Path) -> bool`, `description(folder: Path) -> str`.
- [ ] Write failing tests: a new folder is not approved; it is after `approve`; changing one byte of `final.mp4` revokes it; the description lists every source URL once.
- [ ] Run, expect failure. Implement. The upload itself goes through the connected YouTube tool, only after `is_approved` is true.
- [ ] Run again, expect PASS. Commit.

### Task 5: Video 1
**Files:** Create `boxing-money/videos/01-<slug>/` with `script.json`, `facts.json`, `scenes.py`, `meta.json`, `thumb.png`
- [ ] Research and write the script; `check` returns `[]`. Send English and Vietnamese for approval.
- [ ] Narrate and draw; watch the full video and check sound, captions and pacing.
- [ ] Make 3 titles and 3 thumbnails. Send `final.mp4` for approval, then stop.

### Task 6: Night shift
**Files:** Create `boxing-money/review.py`, test `boxing-money/tests/test_review.py`
**Interfaces:** Produces `rank(rows: list[dict]) -> list[dict]`, sorted by `average_view_percentage`, with videos under 100 views marked `"too_early": True`.
- [ ] Write failing tests for the sort order and the 100-view rule. Run, implement, run again, commit.
- [ ] After the first video is live, set the nightly schedule: read the numbers, draft the next video, wait for approval.
