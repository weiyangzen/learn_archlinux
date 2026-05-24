# Research: sources/base-system/networkmanager/.gitlab/issue_templates/Feature.md

Source group: `group-003884-075a8ebab6e6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/networkmanager/.gitlab/issue_templates/Bug.md`

- **Purpose**
  - GitLab issue template for standard bug reports in NetworkManager, ensuring reports include reproducible details and diagnostics.

- **Important Symbols / Configuration**
  - Required sections: `Summary`, `Version affected`, `Steps to reproduce`, `Actual result`, `Expected result`, `Relevant logs`.
  - Explicit version command hint: ``nmcli --version``.
  - Logging guidance link to NetworkManager manpage debug section.

- **Dependencies**
  - GitLab issue templates mechanism (`.gitlab/issue_templates`).
  - Reporter access to `nmcli` and relevant system/distro version data.
  - NetworkManager documentation URL for debugging/log collection.

- **Integration Role**
  - Feeds triage and debugging workflows with consistent, comparable bug metadata across reports.

- **Risks / Gaps**
  - Template is guidance-only; reporters may omit critical logs or reproduction steps.
  - No enforced fields, severity tags, or structured metadata beyond markdown headings.

- **Study Notes**
  - Useful to map this template to downstream triage automation expectations.
  - Check whether maintainers rely on extra labels/forms elsewhere for completeness.

---

## `sources/base-system/networkmanager/.gitlab/issue_templates/Feature.md`

- **Purpose**
  - Minimal feature-request template to capture proposed functionality and rationale.

- **Important Symbols / Configuration**
  - Sections: `Description of the feature`, `Description of the use cases`, `References and other resources`.

- **Dependencies**
  - GitLab issue templates behavior.
  - External references provided by requester (optional but encouraged).

- **Integration Role**
  - Standardizes incoming enhancement discussions while staying lightweight for ideation-stage requests.

- **Risks / Gaps**
  - Very sparse structure; may produce underspecified requests.
  - No prioritization, compatibility impact, or acceptance criteria fields.

- **Study Notes**
  - Compare against project’s planning/roadmap process to see if additional issue metadata is required later.
  - Good candidate for extension if feature intake quality is inconsistent.

---

## `sources/base-system/networkmanager/.gitlab/issue_templates/Security_Vulnerability.md`

- **Purpose**
  - Dedicated security issue template designed to route vulnerability reports through confidential triage.

- **Important Symbols / Configuration**
  - GitLab quick actions:
    - `/confidential`
    - `/label ~"workflow::triage"`
  - Structured fields include vulnerability taxonomy:
    - `Type`, `Severity`, additional details.
  - Same operational sections as bug template: versioning, repro steps, actual vs expected, logs.
  - Version hint via ``nmcli --version`` and debug-log reference to NetworkManager manpage.

- **Dependencies**
  - GitLab support for quick actions and label taxonomy (`workflow::triage`).
  - Reporter ability to collect environment/version/log evidence.
  - NetworkManager debug documentation.

- **Integration Role**
  - Bridges vulnerability intake to secure handling workflow, helping ensure restricted visibility and triage labeling at creation time.

- **Risks / Gaps**
  - Confidentiality and labeling rely on issue creator/template execution; misapplication could expose sensitive details.
  - Severity is free-text categorical and may be inconsistently assessed without policy references.
  - No explicit CVE/CVSS fields in template.

- **Study Notes**
  - Verify project-level defaults/policies for private vulnerability reporting paths.
  - Review whether maintainers supplement this with SECURITY.md or external disclosure instructions.

