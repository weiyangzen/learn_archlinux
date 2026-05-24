# Research: sources/desktop/mutter/.gitlab/issue_templates/Feature.md

Source group: `group-011526-4a9df30dcc30`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/mutter/.gitlab/issue_templates/Bug.md`

- **Purpose**: Standardizes bug reports for Mutter so maintainers get reproducible, environment-specific diagnostics.
- **Important symbols/configuration**:
  - Structured headings: affected version, summary, reproduction steps, actual vs expected behavior, evidence/logs.
  - Mandatory guidance links:
    - issue quality: `https://handbook.gnome.org/issues/reporting.html`
    - crash stack traces: `https://handbook.gnome.org/issues/stack-traces.html`
  - GitLab quick action label: `/label ~"1. Bug"` (explicitly marked “do not remove”).
- **Dependencies**:
  - GitLab issue template rendering and quick-action parser.
  - GNOME handbook documentation for reporting and debugging workflow.
- **Integration role**:
  - Acts as intake contract between reporters and Mutter maintainers.
  - Encourages minimum triage data (OS, Mutter version, XOrg/Wayland scope), which likely maps to compositor/backend-specific debugging paths.
- **Risks**:
  - Reporter may ignore HTML comments and submit low-signal issues.
  - If `/label ~"1. Bug"` is removed, triage automation/queue categorization can degrade.
  - Crash reports without debug symbols/stack traces reduce actionability.
- **Study notes**:
  - Check whether project bots/rules enforce presence of version/backend fields.
  - Compare with other templates for consistent label taxonomy and severity workflow.

## FILE: `sources/desktop/mutter/.gitlab/issue_templates/Feature.md`

- **Purpose**: Collects feature requests in a consistent format focused on user need and proposed behavior.
- **Important symbols/configuration**:
  - Sections: feature summary, desired behavior, supporting materials.
  - Reporting guidance link: `https://handbook.gnome.org/issues/reporting.html`
  - GitLab quick action label: `/label ~"1. Feature"` (protected by “do not remove” note).
- **Dependencies**:
  - GitLab issue template mechanism and label quick actions.
  - GNOME issue-reporting norms for clarity and specificity.
- **Integration role**:
  - Separates feature intake from bug intake at creation time via label and prompt structure.
  - Helps maintainers evaluate feasibility by encouraging references/mockups/comparative examples.
- **Risks**:
  - Template does not require constraints, non-goals, or use-frequency data, so requests may still be vague.
  - Removing or altering label line can break consistent categorization.
  - “Similar feature in another window managers” wording may yield uneven quality/accuracy in comparisons.
- **Study notes**:
  - Verify downstream planning boards/milestones keyed on `1. Feature`.
  - Review whether additional prompts (impact, alternatives tried) are added elsewhere in project workflow.

