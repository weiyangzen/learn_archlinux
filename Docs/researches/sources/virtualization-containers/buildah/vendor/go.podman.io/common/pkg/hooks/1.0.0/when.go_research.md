# Research: sources/virtualization-containers/buildah/vendor/go.podman.io/common/pkg/hooks/1.0.0/when.go

Source group: `group-027919-abc1d22df0d2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/common/pkg/hooks/1.0.0/hook.go`

**Purpose**
Defines the v`1.0.0` hook configuration model and load-time validation for Podman/common OCI hook JSON files.

**Important symbols / configuration**
- `const Version = "1.0.0"`: strict schema/version gate.
- `type Hook`: top-level hook config with:
  - `Version`
  - `Hook rspec.Hook` (OCI runtime hook payload, especially `hook.path`)
  - `When` (match conditions, defined in `when.go`)
  - `Stages []string` (injection points)
- `Read(content []byte)`: JSON unmarshal helper; does not validate.
- `(*Hook).Validate(extensionStages []string)`:
  - rejects `nil` hooks and wrong version.
  - requires non-empty `hook.path` and verifies filesystem existence.
  - precompiles regexes in `when.annotations` keys/values and `when.commands`.
  - requires `stages` to be present (`nil` rejected).
  - allows built-in stages plus caller-provided `extensionStages`.

**Dependencies**
- `encoding/json` for parsing.
- `regexp` for regex pre-validation.
- `github.com/opencontainers/runtime-spec/specs-go` (`rspec.Hook`).
- `go.podman.io/storage/pkg/fileutils` for executable/path existence checks.

**Integration role**
Acts as the gatekeeper between on-disk hook JSON and runtime hook selection/execution logic. Ensures invalid hooks are rejected early before match/evaluation time.

**Risks / edge cases**
- `Read` does not call `Validate`; callers must enforce validation explicitly.
- `Stages` check only rejects `nil`; empty-but-non-nil slice passes.
- `fileutils.Exists` confirms existence, not executability/permissions semantics.
- Regex complexity is unchecked; pathological patterns could still hurt match-time performance.

**Study notes**
- Distinguish “syntax/load-time validation” here from “runtime matching” in `When.Match`.
- `extensionStages` is an explicit extension seam for non-standard lifecycle hooks.

---

### FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/common/pkg/hooks/1.0.0/when.go`

**Purpose**
Implements conditional matching logic (`When`) that decides whether a hook applies to a given OCI spec + annotations context.

**Important symbols / configuration**
- `type When` fields:
  - `Always *bool`
  - `Annotations map[string]string` (regex key/value patterns)
  - `Commands []string` (regex list matched against `process.args[0]`)
  - `HasBindMounts *bool`
  - `Or bool` (deprecated compatibility behavior; not serialized)
- `(*When).Match(config, annotations, hasBindMounts)`:
  - supports AND-like semantics by default.
  - supports OR semantics when `Or == true` (early return on first true condition).
  - validates regex at match time via `regexp.MatchString` (with wrapped errors).
  - command matching requires `config.Process != nil` and non-empty `config.Process.Args`.

**Dependencies**
- `github.com/opencontainers/runtime-spec/specs-go` for `rspec.Spec`.
- `regexp`, `errors`, `fmt` for pattern matching and error reporting.

**Integration role**
Runtime predicate engine for hook injection; consumes validated hook conditions from `hook.go` and current container context to produce apply/skip decisions.

**Risks / edge cases**
- Command branch behavior differs from other branches:
  - if commands are configured and `Process` exists, function returns based on command matching directly, bypassing final `matches > 0`.
  - if `Process == nil`, commands are effectively ignored.
- `regexp.MatchString` recompiles patterns each call; higher runtime overhead versus precompiled regex.
- With default AND mode and no conditions set, result is `false` (`matches > 0`), so “empty condition” does not match.
- `Or` is deprecated compatibility state; mixed semantics can be subtle during migration from older hook versions.

**Study notes**
- Matching behavior depends on pointer fields (`*bool`) being nil vs false; nil means “condition not specified,” not false.
- Error on empty `process.args` is explicit and can propagate as hook-evaluation failure rather than simple non-match.

