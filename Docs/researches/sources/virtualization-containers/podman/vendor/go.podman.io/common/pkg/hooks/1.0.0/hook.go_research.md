# Research: sources/virtualization-containers/podman/vendor/go.podman.io/common/pkg/hooks/1.0.0/hook.go

Source group: `group-035626-3ff6c57d84ba`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/common/pkg/hooks/1.0.0/hook.go`

**Purpose**
- Defines Podman/common’s OCI hook config schema for version `1.0.0`.
- Provides parse (`Read`) and load-time validation (`Validate`) for hook JSON files.

**Important symbols / configuration**
- `const Version = "1.0.0"`: strict version gate.
- `type Hook`:
  - `Version string`
  - `Hook rspec.Hook` (OCI hook object; especially `hook.path`)
  - `When When` (matching conditions from sibling file)
  - `Stages []string` (lifecycle injection points)
- `Read(content []byte)`: JSON unmarshal only; no semantic checks.
- `(*Hook).Validate(extensionStages []string)` checks:
  - non-nil object
  - exact version match
  - non-empty and existing `hook.path` (`fileutils.Exists`)
  - regex-compilable annotation keys/values and command patterns
  - `stages` must be present (non-nil)
  - stage names must be in built-ins or caller-supplied extensions

**Dependencies**
- `encoding/json` for decoding.
- `regexp` for pre-validating pattern syntax.
- `github.com/opencontainers/runtime-spec/specs-go` (`rspec.Hook`).
- `go.podman.io/storage/pkg/fileutils` for filesystem existence checks.

**Integration role**
- Acts as the schema/validation gate before hook configs are accepted into runtime hook processing.
- Accepts extension stage names from higher-level caller, allowing runtime-specific lifecycle expansion without changing this package.

**Risks / edge cases**
- `Read` does not call `Validate`; callers must enforce validation explicitly.
- `Stages == []` passes (only nil is rejected), so a “valid” hook may never run.
- `fileutils.Exists` at load time can fail in differing host/container mount contexts.
- Regexes are only syntax-checked here; performance/security characteristics depend on later matching behavior.

**Study notes**
- Compare stage vocabulary here with upstream OCI/runtime hook phases to understand compatibility.
- Track where `Validate` is invoked in Podman/common to confirm enforcement path.


## FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/common/pkg/hooks/1.0.0/when.go`

**Purpose**
- Implements hook condition matching logic (`When.Match`) against OCI spec, annotations, and bind-mount presence.

**Important symbols / configuration**
- `type When` condition fields:
  - `Always *bool`
  - `Annotations map[string]string` (regex key/value patterns)
  - `Commands []string` (regex patterns, matched to `process.args[0]`)
  - `HasBindMounts *bool`
  - `Or bool` (deprecated compatibility behavior; not serialized)
- `(*When).Match(config, annotations, hasBindMounts)`:
  - Default behavior is AND-like for configured conditions.
  - If `Or` is true, any satisfied condition short-circuits to `true`.
  - Annotation matching: for each configured pattern pair, needs at least one actual annotation key/value match.
  - Command matching:
    - Requires `config.Process != nil` and non-empty `when.Commands`.
    - Errors if `process.args` is empty.
    - Returns true on first regex match of argv[0], else false.

**Dependencies**
- `regexp` for runtime regex matching.
- `github.com/opencontainers/runtime-spec/specs-go` for `rspec.Spec`.
- Standard `errors`, `fmt` for structured error returns.

**Integration role**
- Core predicate engine deciding whether a validated hook should be injected/executed for a given container spec/context.
- Consumes the condition object embedded in `Hook.When` from `hook.go`.

**Risks / edge cases**
- Deprecated `Or` changes semantics significantly; mixed old/new configs may be hard to reason about.
- Command path returns immediately and can override prior `matches` accumulation semantics.
- Regex matching is done repeatedly at runtime; expensive or complex patterns can impact performance.
- If `config.Process == nil` and only `Commands` are configured, function falls back to `matches > 0` (likely false unless other conditions matched), which may be surprising.
- Uses `regexp.MatchString` directly each call (no precompiled cache).

**Study notes**
- Verify how callers set `Or` for legacy 0.1.0 compatibility.
- Review higher-level hook selection flow to confirm expected precedence between command and non-command conditions.


