# Research: sources/input/xkeyboard-config/.gitlab/merge_request_templates/New Layout.md

Source group: `group-022797-54f096a271bd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/input/xkeyboard-config/.gitlab/merge_request_templates/Bug Fix.md`

- **Purpose**: Structured MR template for bug-fix submissions; pushes contributors to provide issue linkage, changelog entry, and quality checks.
- **Important symbols/configuration**:
  - `%{all_commits}`: GitLab placeholder to inject commit list into MR description.
  - `Fixes (#issue-id)`: encourages explicit issue closure linkage.
  - Checklist gates: contribution guide, formatting consistency, changelog requirement, commit message quality, CI pass.
- **Dependencies**:
  - GitLab MR template rendering.
  - Project docs: contribution instructions and `changes/README.md`.
  - CI pipeline status integration.
- **Integration role**: Enforces repository process hygiene for bugfixes and aligns submitted MRs with maintainer review expectations.
- **Risks**:
  - Contributors may leave placeholders/unfilled issue IDs.
  - Checkbox compliance is self-attested; can drift from actual behavior.
  - External doc links may become stale.
- **Study notes**: This template is the most operationally strict around defect traceability (`Fixes`) and release-note discipline (mandatory changelog checkbox).

## FILE: `sources/input/xkeyboard-config/.gitlab/merge_request_templates/Default.md`

- **Purpose**: General MR template for non-bug/non-layout contributions, with emphasis on proving why a feature belongs in default distro/system keyboard data.
- **Important symbols/configuration**:
  - `%{all_commits}` commit summary placeholder.
  - Dedicated “Rationale for inclusion” section requiring evidence/popularity justification.
  - `[no-experimental]` anchor link explicitly restates policy against highly personal/experimental features.
- **Dependencies**:
  - GitLab template mechanics.
  - Contribution policy page and specific “no experimental” section.
  - Changelog process docs and CI workflow.
- **Integration role**: Policy gate that protects default dataset scope by requiring neutral evidence before accepting new features.
- **Risks**:
  - “Evidence” quality is subjective and reviewer-dependent.
  - Contributors may provide weak/non-neutral sources despite template warning.
  - Link-fragment target (`#:~:text=...`) can be brittle if upstream page text changes.
- **Study notes**: Compared to Bug Fix template, this adds stronger product-scope governance (inclusion rationale) rather than issue-tracking focus.

## FILE: `sources/input/xkeyboard-config/.gitlab/merge_request_templates/New Layout.md`

- **Purpose**: Specialized MR template for adding keyboard layouts, collecting metadata plus acceptance rationale.
- **Important symbols/configuration**:
  - Required metadata fields: name, author, license, target country/language, webpage, repository.
  - Rationale section explicitly mentions preference for official standards over experimental layouts.
  - Checklist mirrors policy/format/changelog/commit quality/CI requirements, plus evidence of popularity.
- **Dependencies**:
  - GitLab MR templating.
  - Contribution guide and anti-experimental policy section.
  - Changelog instructions and CI system.
- **Integration role**: Acts as intake schema for new-layout proposals, improving maintainers’ ability to assess legal provenance, relevance, and adoption.
- **Risks**:
  - Metadata may be incomplete or unverifiable (especially license/source links).
  - Popularity/standardization claims can be hard to validate consistently.
  - Same self-attested checklist limitation as other templates.
- **Study notes**: This is the highest-information template; it combines policy gating with provenance fields needed for long-term maintainability of layout data.

