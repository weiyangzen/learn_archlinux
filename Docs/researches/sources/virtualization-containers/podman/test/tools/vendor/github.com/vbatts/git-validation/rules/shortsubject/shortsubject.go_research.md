# Research: sources/virtualization-containers/podman/test/tools/vendor/github.com/vbatts/git-validation/rules/shortsubject/shortsubject.go

Source group: `group-035004-497223f814fa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/podman/test/tools/vendor/github.com/vbatts/git-validation/rules/shortsubject/shortsubject.go`

**Purpose**
- Implements and registers a git-validation rule (`short-subject`) that enforces commit subject length policy.
- Treats merge commits specially (skips length enforcement).

**Important symbols / configuration**
- `ShortSubjectRule` (`validate.Rule`)
  - `Name`: `"short-subject"`
  - `Description`: subject must be strictly `< 90` chars (GitHub ellipsis threshold)
  - `Run`: `ValidateShortSubject`
  - `Default`: `true` (enabled by default)
- `init()`: calls `validate.RegisterRule(ShortSubjectRule)` for auto-registration.
- `ValidateShortSubject(r, c)`:
  - Detects merge commit by `len(strings.Split(c["parent"], " ")) > 1`.
  - Fails if `len(c["subject"]) >= 90`.
  - Passes with advisory message if `73..89`.
  - Passes with positive message if `<=72`.

**Dependencies**
- Stdlib: `strings` (parent-field split).
- Internal/vendor modules:
  - `github.com/vbatts/git-validation/git` (`git.CommitEntry` input type).
  - `github.com/vbatts/git-validation/validate` (`Rule`, `Result`, rule registry).

**Integration role**
- Part of vendored Podman test tooling (`test/tools/vendor/...`), likely used in commit-message linting during validation workflows.
- Rule registration via `init` means importing this package is sufficient to activate it in a rule set.

**Risks / edge cases**
- Merge detection relies on textual `"parent"` field format and single-space splitting; unusual formatting could misclassify.
- Uses byte-length (`len(string)`), not rune/visual width; non-ASCII subjects may hit limits unexpectedly.
- Hardcoded thresholds (`72`, `90`) are not configurable in this file.

**Study notes**
- The function returns informative `vr.Msg` for all pass/fail paths, indicating this rule is both enforcement (`>=90`) and style guidance (`>72`).
- The unused `r validate.Rule` parameter suggests a common rule-runner signature across all validation rules.

