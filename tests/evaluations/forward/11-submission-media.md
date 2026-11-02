# HyperFrames submission-media integration

Evaluation date: 2026-11-02. Scope: the reusable production workflow and technical file checker, not AIUI Studio or glasses acceptance.

## Baseline

An isolated agent read the previous packaged Skill and submission guide before edits. It preserved the existing evidence boundaries and prepared a useful manual handoff, but explicitly reported: "The packaged guidance does not provide a runnable HyperFrames composition or render command" and "The guide supplies no automated media-check command." It could not supply the requested reusable production/check workflow without inventing tooling.

## Forward exercise

A separate agent followed the updated packaged guidance against [the same scenario](../../scenarios/11-submission-media.md). It supplied the actual init/author/check/snapshot/render sequence, four selected exports, source-bound original/export records, checker command and exit meanings, manual visual review, and submission.md. It retained Sample/patched-preview labels and unavailable Studio/device/Live gates. It explicitly required actual session capture for a continuous-recording request and rejected release readiness from technical media success.

The forward reviewer identified two wording ambiguities: retain superseded exports outside the selected 3-5-file directory, and let definite file failures take precedence when probing is also unavailable. Both were clarified in the reference. No invented CLI command was found; the exercise itself did not execute commands.

## Executed production and media checks

- Inspected HyperFrames 0.8.186 CLI help for init/check/snapshot/render. The documented version is a reproducible recipe, not a latest-version claim.
- Copied the existing Cook Along production source into a temporary directory; preserved the Starter Kit and all its original captures.
- Executed prepare.mjs, HyperFrames check, snapshot --review and a fresh render: all exited 0. The new video is 30 seconds / 900 frames, 1280 x 720, silent. Reviewed contact sheets covering all ten captured states; the diagnostic and edited-screenshot labels remain visible. A complete FFmpeg decode returned exit 0.
- Real ffprobe checks found that some existing Starter Kit files named .png contain JPEG data. The checker rejected the mismatched extensions. Correctly named temporary .jpg copies plus each original 30-second MP4 passed; square-aspect advice remained a warning. Original files were not modified.
- Independent code review reproduced an audio-only M4A with JPEG cover art renamed to .mp4 being accepted as video. A regression and actual-video-stream check address that case; cover art is not interaction footage.

This rerender is a reproduction of old diagnostic captures. It adds no new Studio, glasses, camera or provider observation. Metadata checks do not prove complete decoding, authenticity or platform suitability; the separate FFmpeg decode above applies only to this executed test video.

## Final verification

- Full suite: 337/337 passed, including 14 new technical-checker tests and the existing signed-evidence black-box audit path.
- Full local gate: Skill validation, reference links, Python/Bash/YAML syntax, five strict import-root checks, 0.19 inventory, four AIX pack/list flows, a preserved external AIX delivery, static preview export and whitespace checks passed.
- Real final render: 549,698 bytes, SHA-256 `e2c6a82eb86f891d20560a0d37b5a4ab2799e96538c18db552c91fd20fa89522`. Two correctly named JPEG exports plus this MP4 passed the final checker with only three aspect-ratio warnings; releaseReady remained false.
- Cover-art regression: a real AAC audio + JPEG-cover M4A renamed to MP4 now fails with VISUAL_STREAM; real H264 video with an optional cover still passes. Independent re-review confirmed the finding resolved.
- The initial full run exposed missing PyYAML in the local test runtime and two shortened Skill phrases covered by existing source/AIX contract tests. Installed the existing pinned PyYAML dependency in an isolated test environment and restored the phrases; the final complete suite above passed. The compact Skill remains within its 500-word limit.
