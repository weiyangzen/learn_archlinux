# Research: sources/arch-packaging/archinstall/.github/ISSUE_TEMPLATE/01_bug.yml

## Purpose
Defines the GitHub Issue Form for bug reports in `archinstall`. It standardizes incoming crash/install-failure reports so maintainers receive reproducible logs, ISO version, and environment context.

## Important Symbols / Config
- `name: bug report`, `description`: labels this template in GitHub's new issue chooser.
- `body` blocks:
- `markdown` notes linking known issues page and reminding users to test with latest official ISO.
- `input` with `id: iso` (`required: true`) to capture ISO version explicitly.
- `textarea` with `id: bug-report` (`required: true`, `render: json`) for `/var/log/archinstall/install.log` content.
- `textarea` with `id: freeform` (`required: true`) includes guided structure: issue description, VM XML/QEMU details.
- Additional markdown teaches `archinstall share-log` and `virsh domxml-to-native` for reproducibility.

## Dependencies
- GitHub Issue Forms YAML schema (`type`, `attributes`, `validations`).
- External docs/URLs referenced in template text:
- `https://archinstall.archlinux.page/help/known_issues.html`
- Arch Wiki installation guide URL
- Runtime command conventions from archinstall/virsh for user guidance.

## Integration Role
- Sits under `.github/ISSUE_TEMPLATE`, so GitHub automatically exposes it as an issue form.
- Acts as upstream quality gate for maintainer triage: enforces minimum diagnostics before bug discussion.
- Complements feature template by focusing on operational/reproducible failures.

## Risks / Gaps
- Typo in user-facing text (`grately`) can reduce professionalism.
- Placeholder date example (`"Dec 1:st"`) is awkward and may invite inconsistent format input.
- Reliance on user copy/paste quality; no strict schema for log snippets beyond required field.
- External link drift (known issues/wiki anchors) could age out and reduce template effectiveness.

## Study Notes
- Good example of balancing strict required fields with flexible freeform diagnostics.
- `render: json` on installation log is a practical readability choice for structured log fragments.
- Template emphasizes reproducibility (exact ISO + VM command line), which is key for installer bugs.
