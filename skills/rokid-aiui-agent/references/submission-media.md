# Submission screenshots and HyperFrames video

Use when asked to prepare AIUI review screenshots, a recording or a demo video. Complete this production workflow alongside [submission preparation](submission-preparation.md). HyperFrames is an external, optional video tool; keep its dependencies and generated files outside the AIUI import root. It does not operate an AIUI app, verify glasses behavior or submit an Agent to AIUI Studio on this workflow's behalf.

## Select the deliverable and capture environment

Default to two or three useful screenshots plus one 30-second MP4 showing one or two complete core workflows. For a request specifically for a continuous recording, capture the actual session with the available browser/OS/device recording tool. A screenshot sequence cannot satisfy that request; use HyperFrames only for requested editing or packaging of the footage.

| Available evidence | Produce | Keep explicit |
| --- | --- | --- |
| Authenticated Studio or target glasses | Actual states and interaction footage | Source, runtime, surface, device/firmware and capture time |
| Browser preview only | Actual browser screenshots or recording; optionally an edited walkthrough | Preview layer; disclose runtime patches and Sample mode |
| No executable view or capture access | `capture-plan.md` with states, actions, expected outcome, owner and environment | Missing captures `BLOCKED`; do not render invented UI as evidence |

Confirm the imported source fingerprint before capture. Open the application, perform its actual controls and capture initial state, a meaningful action/result, and recovery or completion. If advertising Live behavior, capture the actual authorized camera/provider flow; Sample text and mocked success are not Live evidence. Check the return/reopen path separately. Do not fabricate timer ticks, cursor movement, model results or a glasses overlay to suggest unobserved behavior.

Preserve untouched originals. Record one entry per capture in `media/provenance.json`: relative file path, SHA-256, timestamp, source revision/fingerprint, declared AIUI target, observed runtime, Page route and target, dimensions, input/action, visible state, capture tool, evidence layer and any runtime patch. Add device/firmware where applicable. Unknown values stay `UNKNOWN`; do not borrow a demo's provenance. For each export, record its source captures, cuts/crops/captions/redactions, render tool/version/command, duration, dimensions, bytes and SHA-256. This is a descriptive production record, not signed Studio/device audit evidence.

Keep credentials out of exports and documentation; preserve any unredacted originals privately outside the public handoff. Cropping must preserve the real interface and its aspect ratio. Keep captions outside essential UI and retain Sample/diagnostic labels throughout an edited preview video. State that cuts between screenshots do not represent elapsed time.

```text
delivery/
  source/                     # only this is imported into AIUI Studio
  submission.md
  verification/media-check.json
  media/
    capture-plan.md           # only for outstanding captures
    provenance.json
    originals/               # actual captures, never overwritten by a render
    video-source/            # index.html, compositions/, assets/, shot timing
    exports/                 # selected preview images + MP4 only
```

## Author and render with HyperFrames

Load the installed **hyperframes** Skill and its CLI/authoring guidance when producing video. If absent, use the [upstream installation instructions](https://github.com/heygen-com/hyperframes). Install it separately from `rokid-aiui-agent`; do not vendor its Skill or install tooling into the AIUI app. Read the actual loaded Skill and report its path. If installation/rendering is unavailable, deliver the available originals, editing plan and source with the video marked `BLOCKED`.

The following is the checked **HyperFrames 0.8.186** CLI recipe used by the Starter Kit, not a claim about the latest version. It needs Node.js 22+, the renderer's browser dependencies and FFmpeg. Media checks below also need Python 3 and `ffprobe` on PATH (normally supplied with FFmpeg). First use can require internet downloads. Record the selected CLI and Skill versions; inspect that CLI's help before changing commands for another version. Follow current plugin installation rules if using a plugin.

For a new composition, run from the delivery directory containing `source/`; choose a new video-project path if one already exists:

```bash
node --version
npx --yes hyperframes@0.8.186 --help
npx --yes hyperframes@0.8.186 init media/video-source
```

Author the project using the loaded HyperFrames contract. Put real screenshots or footage into its assets and build `index.html` plus scene compositions. Define shot timing and captions before rendering; a generated starter composition is not the finished Agent video. Preserve source media and record any copies. Use a quiet treatment that leaves the app readable. A square export is recommended for store previews, but letterbox the real viewport rather than stretching it. A labeled screenshot walkthrough may use static holds and cuts; do not present it as continuous interaction. Do not add generated UI, audio, narration or paid media that the request does not need.

From the authored `media/video-source/`:

```bash
npx --yes hyperframes@0.8.186 check . --json
npx --yes hyperframes@0.8.186 snapshot . --review --json
mkdir -p ../exports
npx --yes hyperframes@0.8.186 render . \
  --output ../exports/agent-demo.mp4 --fps 30 --quality delivery --workers 1
```

Use a fresh output name for revisions to preserve earlier deliverables, then keep superseded versions outside the selected `exports/` directory. Resolve check errors, inspect snapshots, then play the final MP4, including the beginning, action/result, cuts and ending. Confirm readable text, real state transitions, correct labels and no black/missing frames. Save a short visual review with the production source. HyperFrames `snapshot` captures composition frames; it does not turn those frames into independent AIUI screenshots or device evidence.

The separate Starter Kit has complete, editable examples: [Cook Along production source](https://github.com/BreezeLife/rokid-aiui-starter-kit/tree/8c00ef3c7e1495c920116c3f64bf4820f84a3b86/demos/cook-along/media) and [Style Lens production source](https://github.com/BreezeLife/rokid-aiui-starter-kit/tree/8c00ef3c7e1495c920116c3f64bf4820f84a3b86/demos/style-lens/media). Follow their `prepare.mjs` step before rebuilding; it obtains pinned GSAP and checks its digest. Both are 30-second diagnostic screenshot edits, not continuous recordings. Replace their captures, copy and provenance when adapting a new Agent; do not copy their evidence or product code into this Skill. Style Lens shows Sample/setup only.

## Check the selected files

The [official AIUI 0.19 publishing requirements](https://github.com/yodaos-project/AIUI/blob/7d62c2d9ac1cdc1389ba06ed0651b395903accff/documentation/0-guide/bundle/publish.en-US.md), rechecked 2026-11-02, distinguish requirements from recommendations:

| Required | Recommended |
| --- | --- |
| 3-5 preview files total | Square aspect ratio |
| At least one JPG/PNG image and one MP4 video | Video length 15-45 seconds |
| Each video no more than 60 seconds | At most 50 MB per file |

Select only the intended preview files into `media/exports/`; keep the icon, source, provenance, reports and intermediate renders elsewhere. Inspect the current regional portal for additional limits and availability. The pinned document does not establish worldwide store availability, codec acceptance or a fixed pixel size. A 16:9 video is not rejected merely for being non-square.

Set `SKILL_DIR` to the resolved installed directory containing this Skill's `SKILL.md` and `scripts/`. From the delivery directory:

```bash
ffprobe -version
mkdir -p verification
python3 "$SKILL_DIR/scripts/check_submission_media.py" media/exports --json \
  > verification/media-check.json
```

For a non-PATH installation, add `--ffprobe /absolute/path/to/ffprobe`. The checker reads the immediate files, probes actual media metadata, checks count/type/duration and reports dimensions, sizes and hashes. It does not read a provenance file as proof, record a session, change files, render a video or upload anything.

| Exit | Meaning |
| --- | --- |
| `0` | Technical media checks `PASS`; recommendations may still produce warnings |
| `1` | Technical checks `FAIL`; inspect reported file/count/format/duration errors |
| `2` | Required probing unavailable: `BLOCKED`; install/fix the probe and retry |

When definite file/input errors coexist with unavailable probing, `FAIL` (exit `1`) takes precedence. The checker is not the audit validator: its exit `0` never means `Release-ready: YES`. Metadata checks also cannot establish visual quality, complete decoding, truthful functionality, fresh source correspondence, privacy compliance or platform acceptance. Inspect content yourself and reconcile the source/evidence register. Report original capture and visual-review failures even if technical checks pass.

## Close the handoff

Update `submission.md` with the selected exports, originals/provenance, editable video source, actual check command/result, visual review and outstanding captures. Keep material readiness, Studio/device verification and platform submission separate. For browser-only media, retain the preview evidence label and missing device gates; don't discard useful preparation solely because those gates are incomplete.

If a target Agent already has verified footage, use that footage with its own provenance. Do not require re-shooting merely because HyperFrames was used to edit it. After a source or visible-behavior change, check whether affected shots are stale and refresh them. Follow the existing submission guide for Studio import, version matching, device checks and any authorized platform action; HyperFrames `publish` is not AIUI Agent publication.
