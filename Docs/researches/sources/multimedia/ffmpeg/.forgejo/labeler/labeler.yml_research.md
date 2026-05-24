# Research: sources/multimedia/ffmpeg/.forgejo/labeler/labeler.yml

Source group: `group-023261-c644c1af3b09`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/ffmpeg/.forgejo/labeler/labeler.js`

### Purpose
Automates labeling for issues/PRs in Forgejo/GitHub Actions context:
- Adds `new` on open.
- Removes `new` on close or selected follow-up actions by org members.
- Adds component/topic labels by title keyword matching.

### Important symbols / configuration
- `kwmap`: keyword-to-label map (`avcodec`, `avformat`, `CLI`, `vulkan`, etc.).
- `isOrgMember(username)`: checks membership via `github.rest.orgs.checkMembershipForUser`; returns `false` on any error.
- Action gating:
  - `opened`: add `new`.
  - `closed`, or (`assigned`/`label_updated`/`labeled`/comment + sender is org member): remove `new`.
  - `opened`/`edited` (excluding `issue_comment` event): scan title for `kwmap` labels.
- Forgejo API quirk called out in code: `removeLabel` uses `name: '41'` (label ID) instead of literal `'new'`.

### Dependencies
- GitHub/Forgejo Actions runtime (`module.exports = async ({github, context}) => ...`).
- REST endpoints:
  - `orgs.checkMembershipForUser`
  - `issues.removeLabel`
  - `issues.addLabels`
- Relies on payload fields: `pull_request`, `issue`, `sender`, `action`, `comment`, `eventName`.

### Integration role
Implements title-driven triage and lifecycle handling for “newness” in incoming tickets/PRs, complementing file-change-based labeling (see `labeler.yml`). It appears designed for Forgejo compatibility rather than pure GitHub behavior.

### Risks
- Hardcoded `'41'` label identifier is fragile if label IDs change.
- `isOrgMember` silently downgrades to non-member on API failure/rate-limit, potentially leaving `new` label longer than intended.
- Keyword matching is simple substring on lowercased title only; no body/content or word-boundary logic (possible false positives/negatives).
- Potential duplicate labels in `labels` array if future map overlaps; no dedup step.

### Study notes
- Verify which workflow invokes this script and on which events.
- Confirm meaning/stability of label ID `41` in this Forgejo instance.
- Compare behavior with default labeler action semantics to avoid overlapping/conflicting labels.

---

## FILE: `sources/multimedia/ffmpeg/.forgejo/labeler/labeler.yml`

### Purpose
Declarative changed-files label mapping for PRs:
- Core FFmpeg subtrees map to matching labels (`libavcodec/**` -> `avcodec`, etc.).
- `fftools/**` maps to `CLI`.
- Any path containing `vulkan` maps to `vulkan`.

### Important symbols / configuration
- Uses `changed-files` with `any-glob-to-any-file`.
- Label keys: `avcodec`, `avdevice`, `avfilter`, `avformat`, `avutil`, `swresample`, `swscale`, `CLI`, `vulkan`.
- Glob patterns are broad subtree globs except `vulkan` (`**/*vulkan*`) which is content-agnostic path substring matching.

### Dependencies
- A labeler engine/action that understands this YAML schema (`changed-files` / `any-glob-to-any-file` structure).
- Repository path conventions matching FFmpeg directory layout.

### Integration role
Provides path-based labeling complementary to `labeler.js` title/action logic. Together they offer both semantic (title) and structural (files changed) triage signals.

### Risks
- `vulkan` glob may overmatch unrelated filenames containing that substring.
- No catch-all/priority rules shown; multi-label application is likely and may need moderation.
- Assumes stable repository directories; refactors can silently reduce labeling accuracy.

### Study notes
- Confirm which action consumes this file and whether it runs on PRs only or also issues.
- Check for overlap/conflict between YAML-generated labels and JS keyword-generated labels.
- Validate that all label names in YAML exist in the tracker system.

