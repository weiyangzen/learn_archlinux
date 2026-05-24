# Research: sources/virtualization-containers/podman/test/tools/vendor/github.com/vbatts/git-validation/rules/dco/dco.go

Source group: `group-035002-f2a33fb23c1d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/podman/test/tools/vendor/github.com/vbatts/git-validation/rules/dco/dco.go`

### Purpose
Implements a git-validation rule that enforces DCO sign-off lines in commit messages. It auto-registers itself at package init so the rule is available when the validator loads rules.

### Important symbols / configuration
- `ValidDCO` (`regexp.MustCompile(...)`): strict pattern for sign-off lines:
  - Requires exact prefix `Signed-off-by: `
  - Requires `Name <email>` format
  - Anchored with `^...$`, so extra text on the same line fails
- `DcoRule` (`validate.Rule`):
  - `Name: "DCO"`
  - `Description: "makes sure the commits are signed"`
  - `Run: ValidateDCO`
  - `Default: true` (enabled by default)
- `init()`: calls `validate.RegisterRule(DcoRule)` for automatic rule registration.
- `ValidateDCO(r, c)`:
  - Skips DCO requirement for merge commits (`parent` field has more than one hash).
  - Scans each line of commit `body` for at least one `ValidDCO` match.
  - Produces `validate.Result` with pass/fail and explanatory message.

### Dependencies
- Stdlib:
  - `regexp` for DCO line validation
  - `strings` for splitting parent list and commit body
- Internal/vendor packages:
  - `github.com/vbatts/git-validation/git` (`git.CommitEntry` map-like commit data access)
  - `github.com/vbatts/git-validation/validate` (rule registration, rule/result types)

### Integration role
Part of the `git-validation` ruleset used in Podman’s vendored test tooling. It acts as a policy gate for commit hygiene, likely during CI or pre-merge validation flows.

### Risks / edge cases
- Case-sensitive and format-strict; variants like lowercase `signed-off-by:` or spacing differences fail.
- Uses only commit `body`; if sign-off appears elsewhere (e.g., unusual parsing layout), it won’t count.
- Merge detection depends on `c["parent"]` space-splitting; malformed parent strings could misclassify commits.
- Email regex is permissive but still excludes some unusual address/display formats.

### Study notes
- Rule behavior is binary: at least one valid sign-off line is enough.
- Merge commits are explicitly exempted.
- Since `Default: true`, consumers must opt out explicitly if they don’t want DCO enforcement.

