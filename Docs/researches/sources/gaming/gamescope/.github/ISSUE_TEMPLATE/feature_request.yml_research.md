# Research: sources/gaming/gamescope/.github/ISSUE_TEMPLATE/feature_request.yml

Source group: `group-017854-807e513519f7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/gamescope/.github/ISSUE_TEMPLATE/bug_report.yml`

**Purpose**
- Defines GitHub’s issue form for bug reports in `gamescope`.
- Guides reporters to provide reproducible environment/runtime details before maintainers triage.

**Important symbols / configuration**
- Top-level metadata:
  - `name: Issue report`
  - `description: File an issue report`
- `body` fields mix `checkboxes` and `textarea`.
- Gatekeeping checkboxes (both required):
  - User searched existing issues.
  - Issue reproduces on upstream (no local patches/fork modifications).
- Structured troubleshooting prompts:
  - `Current Behavior`
  - `Steps To Reproduce` (includes example workflow and launch command)
  - `Hardware information` (pre-filled distro/CPU/GPU/driver template)
  - `Software information` (desktop/session/version/launch command template)
- Backend selector:
  - `id: backend`
  - required checkbox set: Wayland / DRM / SDL / OpenVR.
- Evidence capture field:
  - `Logging, screenshots, or anything else`.

**Dependencies**
- Relies on GitHub Issue Forms YAML schema (`.github/ISSUE_TEMPLATE/*` behavior).
- Indirectly depends on user-side diagnostics commands referenced in text (`gamescope --version`, `vulkaninfo`, `nvidia-smi`, etc.), but these are guidance, not executed by the repo.

**Integration role**
- Standardizes incoming bug reports for reproducibility and backend-specific routing.
- Reduces maintainer back-and-forth by collecting system and launch context up front.
- Reinforces upstream-only bug policy before report submission.

**Risks / gaps**
- Many key textareas are `required: false`, so report quality can still be low.
- No explicit required field for minimal repro command/log attachment.
- Backend checkbox is required, but users may guess incorrectly.
- Hardware/software templates are free-form markdown, so data may be inconsistent for automation.

**Study notes**
- This is a triage-quality control artifact, not runtime code.
- Strongest signal is the required upstream/no-patch check and required backend classification.
- If improving later, candidate hardening would be making repro steps or version fields required.

---

### FILE: `sources/gaming/gamescope/.github/ISSUE_TEMPLATE/feature_request.yml`

**Purpose**
- Minimal GitHub issue form for feature ideas.

**Important symbols / configuration**
- Top-level metadata:
  - `name: Feature request`
  - `description: Share ideas for new features`
- Single `textarea` field:
  - Label: `Feature request`
  - Prompt: “Share your idea for a new feature within gamescope”
  - `required: false`.

**Dependencies**
- GitHub Issue Forms YAML schema only.

**Integration role**
- Provides a lightweight intake path for enhancement requests, separate from bug triage flow.
- Keeps feature discussion structured at least to one dedicated prompt.

**Risks / gaps**
- Extremely sparse schema; no required rationale/use-case/prior-art fields.
- May produce low-detail requests and higher maintainer clarification load.
- No tagging/priority prompts (e.g., backend impact, UX/perf/security category).

**Study notes**
- Deliberately low-friction compared to bug template.
- Good for idea capture, weaker for immediate prioritization without follow-up.

