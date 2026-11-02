[简体中文](usage.zh-CN.md) | [English](usage.en.md) | [日本語](usage.ja.md) | [Repository home](../README.md)

# ROKID AIUI Agent Skill — Usage Guide

<!-- usage:scope -->
## 1. What this skill is for

`rokid-aiui-agent` helps coding agents that support Agent Skills create, modify, review, debug, and validate ROKID AIUI agent projects. For creation and implementation work, a complete editable source project is always required, and its directory must itself be selectable as the AIUI Studio import root—not a collection of snippets or an `.aix` archive by itself. If the selected AIX CLI advertises `pack` and `list` (or `ls`), and the real pack-and-inventory check succeeds, the skill also delivers a `.aix` archive outside that import root by default. It is an additional distribution artifact: it never replaces the source and must not be selected as the AIUI Studio import root.

A typical creation or implementation task produces:

- an AIUI source project containing `AGENTS.md`, `app.json`, the application entry point, every declared Page, and all referenced assets;
- `aiui-audit-claims.json`, which closes the project's declared capability scope;
- a source fingerprint, capability inventory, strict structural validation, and business-logic test results tied to the exact import root;
- the mandatory `## Project UX evidence matrix` and `## Per-capability matrix`;
- when the installed AIX CLI supports them and the real pack/list flow succeeds, an additional `.aix` archive outside the import root, plus its path, byte size, SHA-256, and inventory result;
- the local path, or all three GitHub import coordinates: repository, ref, and project directory;
- any unexecuted AIUI Studio, physical-glasses, or signed-evidence gates explicitly marked `BLOCKED`.

New projects default to AIUI `0.19.0` when no version is specified. Preserve explicit project and host targets, including `0.17.0` and `0.18.0`; updating the skill does not migrate an existing project. The bundled timer and minimal project remain `0.17.0` compatibility fixtures. Consult the [AIUI 0.19 guide](../skills/rokid-aiui-agent/references/aiui-0.19.md) and [official 0.19.0 quickstart](https://open.rokid.com/aiui/guide/quickstart/intro?version=0.19.0&lang=en-US) for version-matched boundaries.

Every import root needs an `aiui-audit-claims.json` file. This minimal schema-1 document closes an empty product-claims universe; `scopeClosed: true` does not mean that runtime behavior has passed testing:

```json
{
  "schemaVersion": 1,
  "scopeClosed": true,
  "claims": []
}
```

Add a claim only for real product behavior that cannot be reliably derived from the source inventory. Every non-empty claim still needs its own capability gate and evidence; it cannot borrow proof from a similar source item.

<!-- usage:install -->
## 2. Install

In a coding environment that supports Agent Skills, use the general Skills CLI:

```bash
npx skills add BreezeLife/rokid-aiui-agent-skill --skill rokid-aiui-agent
```

If your GitHub CLI installation exposes the `gh skill` command, you can instead run:

```bash
gh skill install BreezeLife/rokid-aiui-agent-skill rokid-aiui-agent --agent codex --scope user
```

Before installing, review the repository's [`SKILL.md`](../skills/rokid-aiui-agent/SKILL.md) and scripts. To update the skill, repeat the installation method you chose and check the source and revision reported by that tool. Reinstalling the skill is not evidence that an AIUI project passed validation.

<!-- usage:invoke -->
## 3. Invoke the skill

Add `$rokid-aiui-agent` to a request in your coding-agent conversation to invoke the skill explicitly. Explicit invocation is the most reproducible option:

```text
Use $rokid-aiui-agent to create a complete ROKID AIUI project that is ready
for AIUI Studio import, then run local validation and the required UX and
capability review.
```

Hosts that support implicit discovery may also load the skill when you ask directly for AIUI development, review, debugging, AIX preview, or packaging. To avoid routing ambiguity, include `$rokid-aiui-agent` explicitly in release-related requests.

Whenever possible, provide the target directory or existing import root, AIUI runtime, glasses model, `_current` / `_blank` surfaces, input methods, permissions, UI language, and desired delivery location. If this information is missing, the skill should inspect the project first. Anything it still cannot establish must remain an assumption, `UNKNOWN`, or `BLOCKED`; it must not guess an API.

<!-- usage:prompts -->
## 4. Copyable prompt recipes

<!-- prompt:new-project -->
### Create an AIUI agent from scratch

```text
Use $rokid-aiui-agent to create a complete ROKID AIUI weather agent in the
standalone directory /absolute/path/to/weather-agent. Target AIUI 0.19.0 and
support both the conversation-embedded _current Page and the full-screen
_blank Page. Check version-matched official sources first; do not infer APIs
from browsers or WeChat Mini Programs. Deliver a complete source directory
that AIUI Studio can import directly. Add deterministic tests, strict project
validation, capability inventory, and AIX preview/pack/list only when the CLI
help confirms those commands. Produce the mandatory Project UX evidence matrix
and Per-capability matrix. Keep Studio and physical-device items BLOCKED unless
they were actually executed.
If real pack/list succeeds, deliver the `.aix` outside the source directory and separately from the AIUI Studio import root by default.
Keep it BLOCKED when the
flow cannot run, and mark an attempted failure FAIL; never invent an archive or
a successful result.
```

<!-- prompt:timer -->
### Build a timer

```text
Use $rokid-aiui-agent to create a focus timer for Rokid Glasses in the standalone
directory /absolute/path/to/my-focus-timer. Make it a Page-only AIUI 0.19.0 project whose source
directory can be imported directly into AIUI Studio. Accept an integer
durationSeconds from 1 to 3600 and an optional label, default to 600 seconds,
and implement idle, running, paused, finished, and error states. Calculate
remaining time from an absolute deadline, recalibrate on hide/show, and clear
the timer on unload. Design suitable information density for _current and
_blank while retaining button tap and focus paths. Add nod or hardware-key
input only after confirming the exact mechanism in version-matched sources,
and always provide a non-sensor fallback. Do not promise background timing,
system alarms, notifications, or persistent recovery.

Run deterministic logic tests, strict validation, capability inventory, and the
preview/pack/list flows supported by AIX. Produce the complete Project UX evidence matrix
and Per-capability matrix. Keep unexecuted Studio and physical-glasses gates BLOCKED,
and, when real pack/list succeeds, deliver the `.aix` outside the source directory and separately from the AIUI Studio import root by default.
Then report the exact
local import root or the GitHub Repository, Ref, and Directory, plus the absolute
path and verification details for any successfully generated `.aix` archive.
```

<!-- prompt:review -->
### Review an existing project

```text
Use $rokid-aiui-agent to review /absolute/path/to/aiui-project without changing
its source. Establish and preserve the exact AIUI Studio import root and target version,
Page/Widget/Agent Worker surfaces, _current/_blank targets, inputs, and
permissions. Run the source fingerprint, capability inventory, and strict
validation, plus only the repository's existing safe tests. Report findings by
severity and produce the Project UX evidence matrix and Per-capability matrix.
Do not mark a row PASS without current-revision execution evidence. If Studio
access or physical glasses are unavailable, mark those gates BLOCKED rather
than N/A.
```

<!-- prompt:debug -->
### Fix or debug a project

```text
Use $rokid-aiui-agent to fix the current AIUI project's bug where a touchpad
single press does not invoke the primary action. Reproduce and isolate the Page
event, host focus, element focus, default-event, and fallback paths first, then
drive the smallest fix with a regression test. Preserve the current authoring
mode and target version, and do not invent event names. After the fix,
recompute the source fingerprint and capability inventory, run strict
validation and the available AIX flows, and refresh the Project UX evidence matrix
and Per-capability matrix. Do not reuse evidence from an older revision.
```

<!-- prompt:verify-package -->
### Validate, preview, and package

```text
Use $rokid-aiui-agent to validate skills/rokid-aiui-agent/assets/focus-timer-agent at its existing AIUI 0.17.0 target. Run
scripts/fingerprint_aiui_project.py, scripts/inventory_aiui_capabilities.py,
and strict project validation with scripts/validate_aiui_project.py first. Run
the deterministic tests before probing the CLI.
Then probe the current aix --help and use only the preview, pack, and list commands it actually
advertises. Do not upload or deploy anything. Confirm that the
.aix is preserved outside the AIUI Studio import root, confirm that its inventory
excludes .git and .aiui-evidence, and report executed commands, exit codes, the
source fingerprint, absolute artifact path, byte size, SHA-256, and current source revision. Also complete the
Project UX evidence matrix and Per-capability matrix, then run
scripts/validate_aiui_audit.py against the final audit. An AIX browser preview
does not replace AIUI Studio or physical-device evidence.
```

<!-- usage:verify -->
## 5. Check the delivered project

First confirm that the reported import root itself contains `app.json`; do not select a parent repository that contains the project only at a deeper path. The following commands use this repository's timer example as an executable reference. Replace `AIUI_IMPORT_ROOT` and the target version for your own project:

```bash
python3 -m pip install --only-binary=:all: -r requirements-dev.txt

AIUI_REPOSITORY_ROOT="$PWD"
AIUI_IMPORT_ROOT="skills/rokid-aiui-agent/assets/focus-timer-agent"

python3 skills/rokid-aiui-agent/scripts/fingerprint_aiui_project.py \
  "$AIUI_IMPORT_ROOT" --repository-root "$AIUI_REPOSITORY_ROOT"
python3 skills/rokid-aiui-agent/scripts/inventory_aiui_capabilities.py \
  "$AIUI_IMPORT_ROOT" --target-version 0.17.0 --repository-root "$AIUI_REPOSITORY_ROOT"
python3 skills/rokid-aiui-agent/scripts/validate_aiui_project.py \
  "$AIUI_IMPORT_ROOT" --target-version 0.17.0 --repository-root "$AIUI_REPOSITORY_ROOT" --strict
python3 -m unittest discover -s tests -v
```

The lockfile pins `@yodaos-pkg/aix-cli@0.8.2`, which requires Node.js `>=20`. Check the selected Node/npm runtimes before installing the locked dependency. Then probe `--help` and execute preview, pack, and list only when that installed CLI actually advertises them. The repository smoke flow exercises its supported pack-and-list path:

```bash
node --version
npm --version
npm ci --ignore-scripts --no-audit --no-fund

AIX_BIN="$PWD/node_modules/.bin/aix"
AIUI_PREVIEW_DIR="$(mktemp -d "${TMPDIR:-/tmp}/focus-timer-preview.XXXXXX")"
AIUI_PREVIEW_HTML="$AIUI_PREVIEW_DIR/index.html"
AIUI_AIX_OUTPUT="${AIUI_IMPORT_ROOT%/}.aix"
export AIX_BIN
"$AIX_BIN" --help
"$AIX_BIN" preview "$AIUI_IMPORT_ROOT" --html-out "$AIUI_PREVIEW_HTML"
test -s "$AIUI_PREVIEW_HTML"
bash skills/rokid-aiui-agent/scripts/smoke_aix.sh "$AIUI_IMPORT_ROOT" "$AIUI_AIX_OUTPUT" "$AIUI_REPOSITORY_ROOT"
```

Persistent delivery mode refuses to overwrite an existing path or place the archive inside the exact Studio import root. On success, the script lists and validates the final archive, then prints `AIUI source fingerprint`, `AIX artifact`, `AIX bytes`, and `AIX SHA-256`. If no compatible CLI is available, installation cannot complete, or the selected CLI leaves `pack` plus `list`/`ls` unsupported, the AIX deliverable is `BLOCKED`. If an attempted `pack` or `list` fails, the inventory is invalid, or the source fingerprint changes, the AIX deliverable is `FAIL`. Claim the `.aix` as delivered only after success; the source project remains a separate required output.

The audit validator checks the report and recorded `argv` as execution-provenance data; it never executes those recorded commands. Only results actually captured in the current environment and signed by the required authorities count as execution evidence.

Final audit validation requires an audit report for the current revision, content-addressed evidence, and an absolute trust policy stored outside the repository:

```bash
python3 skills/rokid-aiui-agent/scripts/validate_aiui_audit.py AUDIT.md \
  --repository-root /absolute/path/to/repository \
  --import-root skills/rokid-aiui-agent/assets/focus-timer-agent \
  --trust-policy /absolute/path/outside/repository/trust-policy.json
```

Audit exit codes have fixed meanings:

| Exit code | Contract | Meaning |
|---|---|---|
| `0` | `release-ready-pass` | Structurally valid with exactly `Final status: PASS` and `Release-ready: YES`. |
| `2` | `valid-not-release-ready` | Structurally valid, but the result remains `FAIL` or `BLOCKED`. |
| `1` | `invalid-or-untrusted` | Invalid, stale, tampered with, or untrusted. |

For a new AIUI `0.19.0` project, use its own repository and import root. This separate example leaves the bundled timer's `0.17.0` commands unchanged:

```bash
AIUI_REPOSITORY_ROOT="/absolute/path/to/new-agent-repository"
AIUI_IMPORT_ROOT="$AIUI_REPOSITORY_ROOT/agent-app"
AIUI_TARGET_VERSION="0.19.0"

python3 skills/rokid-aiui-agent/scripts/fingerprint_aiui_project.py \
  "$AIUI_IMPORT_ROOT" --repository-root "$AIUI_REPOSITORY_ROOT"
python3 skills/rokid-aiui-agent/scripts/inventory_aiui_capabilities.py \
  "$AIUI_IMPORT_ROOT" --target-version "$AIUI_TARGET_VERSION" --repository-root "$AIUI_REPOSITORY_ROOT"
python3 skills/rokid-aiui-agent/scripts/validate_aiui_project.py \
  "$AIUI_IMPORT_ROOT" --target-version "$AIUI_TARGET_VERSION" --repository-root "$AIUI_REPOSITORY_ROOT" --strict
```

<!-- usage:audit -->
## 6. Mandatory UX and capability acceptance

Every creation, implementation, modification, or review must produce two separate tables. Use [`ux-and-capability-testing.md`](../skills/rokid-aiui-agent/references/ux-and-capability-testing.md) as the canonical format:

- `## Project UX evidence matrix` covers targets, states, boundary-length text, host and element focus, every input path, recovery, lifecycle, monochrome-green visuals, real optical conditions, motion, and performance;
- `## Per-capability matrix` covers every API, component, event, route, declaration, permission, fallback, and cleanup path, with commit-pinned official sources and the matching scanner gate.

Inventory and audit tools accept AIUI `0.19.0`, but its capabilities remain inventory-only: a separate `0.19.0` PASS policy has not been registered, so capability rows remain `BLOCKED`. Passing source, logic, or packaging checks cannot bypass that policy. For Page-to-Widget opening, Toast feedback, and Workers, verify positive behavior, unavailable or rejected operations, repeated input, and lifecycle cleanup against the [0.19 reference](../skills/rokid-aiui-agent/references/aiui-0.19.md), then capture each required evidence layer.

Only these results are valid:

- `PASS`: every evidence layer required by that row was executed against the current source and supports the conclusion;
- `FAIL`: executed evidence contradicts the acceptance criterion;
- `BLOCKED`: a required environment, authority, or current-revision evidence is unavailable;
- `N/A`: allowed only when both the source scope and a closed product scope prove that the condition is inapplicable; missing hardware or time does not make a gate `N/A`.

The six evidence layers are not interchangeable. `SOURCE` establishes version-matched authority, `STATIC` establishes structure and bindings, `LOGIC` establishes deterministic behavior, `AIX` establishes the local CLI and basic browser rendering, `STUDIO` establishes authenticated import and Web simulation, and `DEVICE` establishes input, optics, and performance on the specified physical glasses. Execution evidence and AIX captures require a `RUNNER` authority; Studio, physical-glasses, and scope-exclusion evidence additionally require `STUDIO`, `DEVICE`, and `SCOPE` authorities respectively. Without the required signature, keep the gate `BLOCKED`.

<!-- usage:import -->
## 7. Import into AIUI Studio

For a local import, select the AIUI source-project directory that directly contains `app.json`. Do not select a parent repository when the project lives in a nested directory, and do not select the additional `.aix` archive.

For a GitHub import, provide Repository, Ref, and Directory together. The timer example uses:

```text
Repository: https://github.com/BreezeLife/rokid-aiui-agent-skill
Ref: main
Directory: skills/rokid-aiui-agent/assets/focus-timer-agent
```

Importing through an authenticated AIUI Studio account is a separate execution step. Even if strict source validation, AIX preview, and pack all succeed, an unexecuted Studio import remains `BLOCKED` and may be described only as “source prepared for AIUI Studio import,” not “verified in Studio.”

### Optional: prepare submission media with HyperFrames

Follow the [submission-media guide](../skills/rokid-aiui-agent/references/submission-media.md): operate the target project and capture real screenshots or recordings first, then use an external HyperFrames Skill / CLI to author, check and render video. HyperFrames does not operate or record AIUI by itself. It is optional production tooling, not an AIUI App dependency. If the requested capture environment is unavailable, deliver `capture-plan.md` and keep missing work `BLOCKED`; available browser media can still be prepared with its actual evidence layer stated.

Keep original captures, the editable video project, provenance and final exports outside the Studio import root. Record source revision/fingerprint, runtime, surface, capture time and the relation between originals and edits; label screenshot montages, diagnostic previews and Sample content. The pinned official requirements call for **3–5 selected previews**, including at least one JPG/PNG image and one MP4, with video at most **60 seconds**. Square media, 15–45-second videos and at most 50 MB per file are recommendations. Check the actual publishing portal for final dimensions and form choices.

```text
Use $rokid-aiui-agent to prepare submission screenshots and video for this project; read references/submission-media.md first.
Check the final source and capture environment. Preserve real screenshot/recording originals, timestamps, runtime, surface and source identity.
If capture is unavailable, deliver capture-plan.md and mark it BLOCKED; do not fabricate UI or Live results.
Use an available external HyperFrames Skill/CLI to author, check and render. Preserve the editable project and label edits, diagnostic and Sample content.
Put only selected previews in a separate exports/ directory, run scripts/check_submission_media.py, and inspect the visuals.
Deliver a media manifest, provenance, technical results and updated submission.md. Technical PASS is not Studio, device, Live or platform approval.
Prepare materials only; do not upload or submit to the platform.
```

Optional file inspection needs **Python 3 and `ffprobe`**. Replace `SKILL_DIR` with the directory actually loaded for this task, containing `SKILL.md` and `scripts/`, and replace the other path with your selected-export directory. Keep only 3–5 preview files directly in `exports/`: no subdirectories, original captures, video project or manifest. Store provenance beside it.

```bash
SKILL_DIR="/absolute/path/to/installed/rokid-aiui-agent"
AIUI_PREVIEW_EXPORTS="/absolute/path/to/agent-media/exports"
python3 "$SKILL_DIR/scripts/check_submission_media.py" "$AIUI_PREVIEW_EXPORTS" --json
```

The read-only checker inspects files and media metadata; it requires no manifest and does not fully decode media or establish capture authenticity. Provenance is a production record, not signed Studio/device audit evidence. Exit `0` means technical `PASS` (recommendation warnings are allowed), `1` means invalid files or input, and `2` means an inspection dependency is unavailable, such as missing `ffprobe`; record that as `BLOCKED`. After visually reviewing the files and provenance, add the selected files, technical report and missing work to `submission.md`. Technical success does not replace Studio, device or Live evidence, grant platform approval, or upload anything.

<!-- usage:completion -->
## 8. What counts as complete

“Source delivery complete” means that the complete source project, import coordinates, and local validation results were provided; source delivery and the additional AIX delivery are separate results. Claim “`.aix` delivered” only after the persistent archive passes pack/list, inventory, and source-fingerprint checks. Neither result automatically means “release-ready.” You may write `Release-ready: YES` only when the audit validator returns `0` for the current fingerprint and trusted evidence, with no applicable `FAIL` or `BLOCKED` rows.

A typical accurate interim conclusion is: “Strict structural validation, logic tests, and AIX pack/list passed; AIUI Studio import and physical Rokid Glasses UX remain `BLOCKED`.”

<!-- usage:examples -->
## 9. Importable examples

- [`skills/rokid-aiui-agent/assets/studio-importable-minimal`](../skills/rokid-aiui-agent/assets/studio-importable-minimal/): minimal AIUI `0.17.0` compatibility fixture;
- [`skills/rokid-aiui-agent/assets/focus-timer-agent`](../skills/rokid-aiui-agent/assets/focus-timer-agent/): Japanese focus timer, retained as an AIUI `0.17.0` fixture;

Both directories are import roots; the timer is the repository's only product-shaped example Agent. Automated repository tests do not replace acceptance testing in your AIUI Studio account and on your target device.

<!-- usage:troubleshooting -->
## 10. Troubleshooting

- **The skill did not activate:** start the request with “Use `$rokid-aiui-agent`.”
- **Studio cannot see the project:** confirm that the selected directory directly contains `app.json` and every declared Page; do not select its parent directory.
- **AIX is missing or pack/list is unsupported:** run `--help` on the selected executable and use only commands listed by that installed version. Do not copy commands from another branch or an older website, and keep the additional AIX delivery `BLOCKED`. If an attempted `pack` or `list` fails, mark it `FAIL`.
- **Preview works but the glasses do not:** preview supplies only `AIX`-layer evidence. It cannot prove Studio host behavior, sensors, hardware keys, focus, permissions, or optical presentation.
- **Can missing glasses be marked N/A?** No. Applicable physical-device gates remain `BLOCKED`.
- **Does pack mean published?** No. Pack only creates and inspects an `.aix` archive. Upload, platform review, deployment, and physical-device acceptance are later steps.
- **When can I use a Widget or Agent Worker?** Check the exact target runtime, API, manifest, and lifecycle contract. New projects use `0.19.0`; its capabilities can be inventoried but remain `BLOCKED` for audit sign-off until a separate version policy is registered and the required evidence is captured.
