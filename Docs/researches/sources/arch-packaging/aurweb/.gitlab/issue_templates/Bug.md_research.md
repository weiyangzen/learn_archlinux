# Research: `sources/arch-packaging/aurweb/.gitlab/issue_templates/Bug.md`

## Purpose
GitLab issue template for reporting **aurweb code bugs** (not AUR package content problems). It standardizes bug reports with mandatory checklist gates, reproduction details, logs, and affected version data.

## Important Symbols / Config
- Quick actions at top:
  - `/label ~bug ~unconfirmed`
  - `/title [BUG] <!-- MODIFY: add subject -->`
- Checklist requires reporter confirmation that issue targets aurweb code and that Description/Reproduction/Logs/Version(s) sections are completed.
- Guidance explicitly redirects package-content issues to package maintainers.
- Version policy note: encourages release semver (`major.minor.patch`) or commit hash; references live-site version at page footer.
- Tail line `/label bug unconfirmed` repeats labeling in non-tilde form.

## Dependencies
- GitLab Markdown + quick actions support (`/label`, `/title`).
- aurweb release/versioning conventions and visible deployed version footer.
- Project triage workflow expecting `bug` and `unconfirmed` labels.

## Integration Role
- Lives in `.gitlab/issue_templates`, so it is part of issue-creation UX in GitLab.
- Acts as a first-line quality filter for incoming bug reports and helps maintainers reproduce and scope impact quickly.
- Separates repository-code defects from user package concerns to reduce triage noise.

## Risks
- Duplicate label expression style (top uses `~bug`, bottom uses `bug`) may cause confusion or drift if one is updated and the other is not.
- Reporter compliance is manual; unchecked boxes do not technically block submission unless maintainers enforce policy.
- Template language assumes users know where footer version is located; ambiguous UX may reduce quality of version metadata.

## Study Notes
- The template is intentionally strict on reproducibility artifacts (`Reproduction`, `Logs`, `Version(s)`), signaling maintainers prioritize actionable debugging input.
- “Unconfirmed” default status suggests a triage stage before validation and escalation.
