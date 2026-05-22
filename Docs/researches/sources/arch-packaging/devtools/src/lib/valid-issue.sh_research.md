# Research: sources/arch-packaging/devtools/src/lib/valid-issue.sh

## Purpose
Collects canonical value sets used for issue creation/search/update workflows.

## Important symbols/config
- `DEVTOOLS_VALID_ISSUE_SEVERITY=(lowest low medium high critical)`.
- `DEVTOOLS_VALID_ISSUE_PRIORITY=(low normal high urgent)`.
- `DEVTOOLS_VALID_ISSUE_STATUS=(confirmed in-progress in-review on-hold unconfirmed waiting-input waiting-upstream)`.
- `DEVTOOLS_VALID_ISSUE_SCOPE=(bug feature security question regression enhancement documentation reproducibility out-of-date)`.
- `DEVTOOLS_VALID_ISSUE_SEARCH_LOCATION=(title description all)`.
- `DEVTOOLS_VALID_ISSUE_RESOLUTION=(cant-reproduce completed duplicate invalid not-a-bug upstream wont-fix)`.
- `DEVTOOLS_VALID_ISSUE_CONFIDENTIALITY=(confidential public)`.

## Dependencies
- No runtime logic; pure exported constants.

## Integration role
Normalization layer so multiple issue-oriented subcommands validate against the same taxonomy.

## Risks
- Taxonomy drift vs upstream tracker labels can cause API validation errors later.

## Study notes
This file encodes policy vocabulary; changes affect UX, filtering semantics, and API payload correctness.
