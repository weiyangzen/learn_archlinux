# Research: sources/gaming/dxvk/.github/PULL_REQUEST_TEMPLATE/pull_request_template.md

Source group: `group-017788-2f6c6efe2570`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/dxvk/.github/PULL_REQUEST_TEMPLATE/pull_request_template.md`

### Purpose
Defines the pull request prompt for DXVK contributors. It asks authors to explain contribution intent and affected games/apps, then provide a `## Description` section.

### Important symbols / configuration
- HTML comment block at top:
  - Instructs contributors to describe intent and impacted software.
  - Explicitly rejects low-quality/AI-generated summaries without real understanding.
- `## Description` heading:
  - The only visible template field for PR authors to fill in.

### Dependencies
- GitHub PR template mechanism (`.github/PULL_REQUEST_TEMPLATE/...` path convention).
- No runtime/code dependencies; this is workflow metadata.

### Integration role
- Acts as a quality gate in contribution workflow.
- Encourages technically grounded PR descriptions, especially important for a compatibility-focused project (games/apps impact).

### Risks
- Minimal enforcement: comment text is advisory, not programmatically enforced.
- Sparse structure: only one section may lead to inconsistent detail unless maintainers enforce standards in review.
- Tone (“AI slop will be ignored”) may deter low-effort submissions but could also discourage some contributors.

### Study notes
- This file reflects project governance expectations rather than code behavior.
- Useful signal for research: maintainers prioritize concrete impact analysis (which titles/apps are affected), implying regressions/compatibility are central review concerns.

