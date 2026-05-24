# Research: sources/virtualization-containers/buildah/vendor/github.com/moby/buildkit/frontend/dockerfile/command/command.go

Source group: `group-027737-2f75908009ea`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/buildah/vendor/github.com/moby/buildkit/frontend/dockerfile/command/command.go`

**Purpose**
- Defines canonical string identifiers for supported Dockerfile instructions in BuildKit’s Dockerfile frontend.
- Provides a centralized allowlist (`Commands`) for command-name membership checks.

**Important symbols / configuration**
- Instruction constants: `Add`, `Arg`, `Cmd`, `Copy`, `Entrypoint`, `Env`, `Expose`, `From`, `Healthcheck`, `Label`, `Maintainer`, `Onbuild`, `Run`, `Shell`, `StopSignal`, `User`, `Volume`, `Workdir`.
- `var Commands = map[string]struct{}{...}`:
  - Set-like map keyed by command string.
  - Uses `struct{}` value for zero-size membership semantics.

**Dependencies**
- No imports; pure Go language constructs only.
- Upstream provenance: vendored from `github.com/moby/buildkit`, so behavior is tied to upstream BuildKit parser expectations.

**Integration role**
- Likely consumed by Dockerfile parsing/validation logic to:
  - Normalize or compare parsed instruction opcodes.
  - Validate whether an instruction token is recognized.
- Serves as a low-level shared vocabulary to avoid hardcoded literals spread across parser/executor code.

**Risks / caveats**
- Instruction coverage is finite and static:
  - If Dockerfile syntax evolves upstream, this vendored set can become stale.
- Includes legacy/deprecated `Maintainer`; compatibility-friendly but may permit non-recommended syntax.
- Case handling is not in this file:
  - Constants are lowercase; callers must normalize input before lookup.
- Because it is vendored, local edits can diverge from upstream and complicate upgrades.

**Study notes**
- Treat this file as authoritative for “recognized instruction names” in this vendored BuildKit snapshot.
- When tracing command handling, start from where parser extracts instruction tokens, then find lookups against `Commands` or comparisons against these constants.
- For feature gaps, compare this file against current upstream BuildKit Dockerfile command list to identify drift.

