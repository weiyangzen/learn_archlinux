# Research: sources/security/gnutls/.gitlab/issue_templates/Feature.md

Source group: `group-026518-376ca249426e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/gnutls/.gitlab/issue_templates/Bug.md`

- **Purpose**: GitLab issue template for bug reports in the GnuTLS repo; standardizes incoming bug information for triage.
- **Important symbols/configuration**:
  - Markdown section prompts: `Description of problem`, `Version of gnutls used`, `Distributor`, `How reproducible`, `Actual results`, `Expected results`.
  - Reproduction checklist scaffold (`one/two/three`) nudges reporters to provide concrete steps.
- **Dependencies**: Relies on GitLab’s built-in issue-template discovery from `.gitlab/issue_templates/*.md`; no runtime/code dependency.
- **Integration role**: Part of project governance/maintenance workflow; helps maintainers reproduce and classify defects faster.
- **Risks / gaps**:
  - No explicit fields for environment details beyond distro/version (e.g., architecture, TLS backend config, logs).
  - Free-form template may lead to incomplete reports if users leave sections blank.
- **Study notes**:
  - Compare with other GnuTLS templates (security/vulnerability/reporting docs) for coverage.
  - Check whether maintainers enforce required fields via issue forms or bot validation elsewhere.

### `sources/security/gnutls/.gitlab/issue_templates/Feature.md`

- **Purpose**: GitLab issue template for feature requests; captures motivation and ecosystem relevance.
- **Important symbols/configuration**:
  - Prompts: `Description of the feature`, `Applications... relevant to`, `Is this feature implemented in other libraries`.
  - Focus includes prior-art check (other libraries), useful for feasibility and compatibility discussions.
- **Dependencies**: Same GitLab issue-template mechanism; plain Markdown metadata by filename/location.
- **Integration role**: Supports roadmap intake and prioritization by structuring product/design discussion before implementation.
- **Risks / gaps**:
  - No sections for API impact, backward compatibility, security implications, or maintenance cost.
  - Could bias toward “parity features” without requiring problem statement depth.
- **Study notes**:
  - Inspect whether RFC/design-process docs exist in repo to complement this lightweight template.
  - Review historical feature issues to see if template prompts are sufficient for decision-making.

