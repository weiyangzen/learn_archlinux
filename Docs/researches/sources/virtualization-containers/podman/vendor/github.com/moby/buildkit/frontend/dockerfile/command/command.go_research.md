# Research: sources/virtualization-containers/podman/vendor/github.com/moby/buildkit/frontend/dockerfile/command/command.go

Source group: `group-035325-d95cfdd7438f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/moby/buildkit/frontend/dockerfile/command/command.go`

### Purpose
Defines the canonical set of Dockerfile instruction names (lowercase strings) used by BuildKit’s Dockerfile frontend, plus a lookup set for command membership checks.

### Important Symbols / Configuration
- Constants for supported commands:
  - `Add`, `Arg`, `Cmd`, `Copy`, `Entrypoint`, `Env`, `Expose`, `From`, `Healthcheck`, `Label`, `Maintainer`, `Onbuild`, `Run`, `Shell`, `StopSignal`, `User`, `Volume`, `Workdir`.
- `var Commands map[string]struct{}`
  - Set-like map containing all above constants for fast `O(1)` existence checks.
  - Uses `struct{}` values for zero-size set entries (idiomatic Go memory optimization).

### Dependencies
- No external imports.
- Pure data-definition module; depends only on Go built-ins (`string`, `map`).

### Integration Role
- Serves as a shared source of truth for valid Dockerfile instruction tokens in this vendored BuildKit frontend.
- Likely consumed by parser/validator/dispatcher logic elsewhere to:
  - normalize command handling,
  - reject unknown instructions,
  - avoid duplicated literal strings.

### Risks / Caveats
- `Maintainer` is included although modern Dockerfile usage deprecates it; downstream behavior may accept legacy syntax intentionally.
- Any mismatch between this list and parser behavior elsewhere can create subtle validation drift.
- Constants are lowercase; call sites must normalize input consistently (e.g., case-insensitive parsing before lookup).

### Study Notes
- This file is intentionally minimal and stable: it is a vocabulary module, not execution logic.
- For deeper behavior, follow references to where `Commands` is queried (parse/AST validation paths) to confirm case handling and error reporting semantics.


