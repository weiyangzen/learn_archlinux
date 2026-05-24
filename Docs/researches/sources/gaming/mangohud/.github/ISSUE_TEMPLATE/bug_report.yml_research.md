# Research: sources/gaming/mangohud/.github/ISSUE_TEMPLATE/bug_report.yml

Source group: `group-017888-46d58c14dc08`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## sources/gaming/mangohud/.github/ISSUE_TEMPLATE/bug_report.yml
- **Purpose:** Structured GitHub Issue Form for reproducible MangoHud bug intake; enforces minimum diagnostic data before triage.
- **Important symbols/config:** `name/title/labels` sets issue metadata (`[Bug]`, `bug` label). Required fields include `bug-description`, `distribution`, `mangohud-version`, `gpu`, `gpu-driver`, `install-method`, `application-install-method`, `reproduction`, `expected-behavior`. `latest-git` checkbox plus markdown guidance gates reporting quality.
- **Dependencies:** GitHub Issue Forms YAML schema (`body` items like `textarea/input/checkboxes/markdown`, `validations.required`, `render: shell`).
- **Integration role:** Front-door quality filter for maintainers; captures environment/package context (notably Flatpak and driver/runtime differences) to reduce back-and-forth.
- **Risks:** Checkbox for latest git is not required, so users can still skip it; placeholder versions (`v0.8.3`, `Mesa 25.x`, `NVIDIA 590.xx`) can age and mislead; free-text hardware/driver fields may be inconsistent for search/automation.
- **Study notes:** Strong emphasis on packaging boundary (Flatpak vs upstream) indicates recurring misfiled issues; template is tuned for Linux graphics stack variability.

## sources/gaming/mangohud/.github/ISSUE_TEMPLATE/feature.yml
- **Purpose:** Collect enhancement proposals with rationale and practical context.
- **Important symbols/config:** Metadata is `[Feature Request]` + `enhancement` label. Required core fields are `description` and `use-case`; `alternatives` is optional; `additional-context` supports evidence (mockups/links).
- **Dependencies:** GitHub Issue Forms YAML schema with standard field types and validation.
- **Integration role:** Separates roadmap input from defects/support traffic, improving triage queues and prioritization signals.
- **Risks:** No required compatibility/system context, so technically complex feature requests may lack implementation constraints; optional alternatives may reduce design-quality discussions.
- **Study notes:** Lightweight template suggests maintainers prefer low-friction ideation, with later refinement during discussion.

## sources/gaming/mangohud/.github/ISSUE_TEMPLATE/support.yml
- **Purpose:** Dedicated channel for questions/help requests that are not clear bugs or feature proposals.
- **Important symbols/config:** Metadata is `[Support]` + `support` label. Required `question` and `system-info`; `system-info` pre-seeds a mini checklist (`Distribution`, `MangoHud version`, `GPU`, `Installation method`).
- **Dependencies:** GitHub Issue Forms YAML schema; relies on users filling templated multiline text.
- **Integration role:** Keeps support traffic distinct from bug/enhancement issues while still collecting enough environment context for troubleshooting.
- **Risks:** System info is free-form (not typed inputs), so completeness/consistency can vary; no explicit reproduction/log prompts may limit actionable debugging detail.
- **Study notes:** The template balances low user effort with essential triage metadata, likely to reduce misclassification into bug reports.

