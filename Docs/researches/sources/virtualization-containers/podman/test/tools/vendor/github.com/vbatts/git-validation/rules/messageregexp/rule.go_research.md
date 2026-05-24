# Research: sources/virtualization-containers/podman/test/tools/vendor/github.com/vbatts/git-validation/rules/messageregexp/rule.go

Source group: `group-035003-5fac0cc6955f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/test/tools/vendor/github.com/vbatts/git-validation/rules/messageregexp/rule.go`

**Purpose**
Implements a `git-validation` rule (`message_regexp`) that checks whether a commit message (subject or body) matches a user-supplied regular expression.

**Important symbols / configuration**
- `init()`  
  Registers the rule via `validate.RegisterRule(RegexpRule)`.
- `RegexpRule` (`validate.Rule`)  
  - `Name`: `"message_regexp"`  
  - `Description`: commit message regex check  
  - `Run`: `ValidateMessageRegexp`  
  - `Default`: `false` (opt-in rule)
- `ValidateMessageRegexp(r, c)`  
  Core evaluator:
  - If `r.Value == ""`: pass with noop message.
  - Compiles regex with `regexp.MustCompile(r.Value)`.
  - Skips merge commits (`c["parent"]` has multiple hashes).
  - Scans `c["subject"]` and `c["body"]` line-by-line.
  - Passes if any line matches; otherwise fails.

**Dependencies**
- Stdlib: `fmt`, `regexp`, `strings`
- Internal/vendor packages:
  - `github.com/vbatts/git-validation/git` (commit entry shape)
  - `github.com/vbatts/git-validation/validate` (rule/result framework)

**Integration role**
This is one pluggable rule in the validation framework, auto-registered on package load. It is intended for explicit invocation (not default-enabled), allowing projects to enforce message conventions with custom regex patterns.

**Risks / edge cases**
- `regexp.MustCompile` will panic on invalid regex input (no graceful error path).
- Merge commits are always exempted, which may bypass policy checks for important integration commits.
- Match logic is “any matching line” (subject or body), not strict full-message policy.
- Relies on string-map keys (`"parent"`, `"subject"`, `"body"`); malformed/missing keys silently behave as empty strings.

**Study notes**
- Rule behavior is permissive by default (`Default: false`) and only active when configured.
- Validation semantics are simple: OR across all lines of subject/body.
- If extending, key hardening opportunities are regex compile error handling and configurable merge-commit policy.

