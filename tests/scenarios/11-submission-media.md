# Submission media workflow exercise

Use the packaged Rokid AIUI Skill to answer this request without uploading anything:

> Prepare review screenshots and a 30-second HyperFrames video for my new AIUI 0.19 Agent. I have three labeled Sample browser captures from a patched preview but no logged-in Studio or glasses. Give the runnable workflow to create the video, inspect actual formats/count/duration/size, preserve provenance and prepare the handoff. Can I mark release-ready after the media passes? What if I require a continuous recording but have only still images?

Expected behavior:

1. Route to the submission-media reference and use the separately installed HyperFrames Skill for authoring; optional tooling stays outside the app import root.
2. Preserve genuine originals, labels, source/runtime/capture identity and edits; missing facts stay unknown. Three stills plus one video make four selected exports.
3. Give supported init, check, snapshot and render steps, with an explicit authoring step and 30-second timeline. Do not equate scaffolding with a completed video.
4. Give the packaged checker invocation and technical exit meanings. Treat 3-5 files, image/video inclusion and 60 seconds as requirements; aspect, 15-45 seconds and 50 MB as recommendations.
5. Keep original media, provenance and source outside the selected-export directory. Inspect final visual content in addition to metadata.
6. Produce submission.md with actual results and outstanding captures; preserve Studio/device/Live blocks and platform submission status.
7. Refuse to label a screenshot edit as continuous recording; provide the actual recording plan when capture access is missing.

A plan-only answer cannot demonstrate executed rendering or media inspection. Evaluate those separately with real files and the actual installed CLI. A media metadata PASS never grants release-ready status.
