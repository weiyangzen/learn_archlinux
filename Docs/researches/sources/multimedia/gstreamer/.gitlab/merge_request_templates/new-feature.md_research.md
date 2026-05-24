# Research: sources/multimedia/gstreamer/.gitlab/merge_request_templates/new-feature.md

Source group: `group-023689-2bfb8d4c5a28`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/.gitlab/merge_request_templates/new-feature.md`

### Purpose
Defines the merge request template text for **new feature** contributions, forcing a release-notes workflow reminder.

### Important Symbols / Configuration
- Heading: `## New feature`
- Required path convention in template text:
  - `release-notes/snippets/my-feature.md`
- In-repo reference:
  - `release-notes/snippets/README.md`

### Dependencies
- Depends on GitLab MR template mechanism (`.gitlab/merge_request_templates/...`).
- Depends on the existence and contributor use of the `release-notes/snippets/` documentation/process.

### Integration Role
- Acts as process glue between feature code changes and release documentation.
- Encourages standardized snippet placement and discoverability for release tooling/editorial review.

### Risks
- The requirement is advisory text only; not inherently enforced by CI.
- Example filename `my-feature.md` could be copied verbatim by multiple contributors, causing naming collisions or weak traceability if not reviewed.
- Broken or moved `README.md` link would reduce guidance quality.

### Study Notes
- Check whether CI or bots validate presence of release-note snippets for feature-labeled MRs.
- Verify if project has naming conventions (e.g., issue/MR-based filenames) beyond this template example.

---

## `sources/multimedia/gstreamer/.gitlab/merge_request_templates/security.md`

### Purpose
Provides a security-fix MR template with mandatory checklist items and issue linkage expectations.

### Important Symbols / Configuration
- Heading: `## Security fix`
- Placeholder linkage: `Fixes issue #FIXME`
- Checklist items:
  - CVE assigned
  - Security advisory added to `security-advisories` (explicitly in separate commit)
  - MR reviewed and approved
- Workflow tags instruction:
  - Clear `Needs xyz`
  - Add `Ready`

### Dependencies
- GitLab MR templates and GitLab issue/tag workflow.
- Security documentation repository structure:
  - `security-advisories` directory
- External dependency on CVE assignment process.

### Integration Role
- Standardizes security disclosure and readiness gating before merge.
- Connects code fix, advisory publication, and review/approval into one MR lifecycle checklist.

### Risks
- Checklist remains manual; contributors can submit incomplete MRs if governance is weak.
- `#FIXME` placeholder may be left unresolved, breaking issue traceability.
- “Separate commit” advisory requirement can be missed without commit-structure checks.
- Tag hygiene (`Needs xyz`/`Ready`) can drift if maintainers do not enforce it.

### Study Notes
- Confirm whether protected branch rules or CI jobs enforce checklist completion or commit-content requirements.
- Inspect how `security-advisories` is consumed (release tooling, disclosure pipeline) to gauge impact of omissions.

