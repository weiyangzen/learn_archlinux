# Research: sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/frontend/dockerfile/command/command.go

Source group: `group-033578-fb402631d0cd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/frontend/dockerfile/command/command.go`

**Purpose**
- Defines canonical Dockerfile instruction keywords (lowercase strings) used by BuildKit’s Dockerfile frontend.
- Provides a centralized allowlist (`Commands`) for quick command membership checks.

**Important Symbols / Configuration**
- String constants for instructions: `Add`, `Arg`, `Cmd`, `Copy`, `Entrypoint`, `Env`, `Expose`, `From`, `Healthcheck`, `Label`, `Maintainer`, `Onbuild`, `Run`, `Shell`, `StopSignal`, `User`, `Volume`, `Workdir`.
- `var Commands = map[string]struct{}{...}`:
  - Set-like structure (zero-size value type) keyed by command string.
  - Includes all constants above; effectively the parser/validator command universe at this layer.

**Dependencies**
- No external imports; pure constant/data definition.
- Implicitly depended on by Dockerfile parsing/validation code in BuildKit frontend logic.

**Integration Role**
- Acts as a shared source of truth for recognized Dockerfile command names.
- Supports case-normalized matching (values are lowercase), likely after lexer/parser normalization.
- Reduces drift versus scattering literal instruction strings across parser code.

**Risks / Edge Cases**
- Coverage lag: newer Dockerfile instructions would be rejected/ignored until added here and in consumers.
- Legacy command presence (`Maintainer`) may preserve compatibility but could conflict with stricter modern policy expectations.
- Runtime mutability risk: `Commands` is a `var` map, so other package code could mutate it (accidentally or in tests), unlike an immutable compile-time construct.

**Study Notes**
- Good example of Go “set via `map[string]struct{}`” pattern for O(1) membership.
- If tracing parse behavior, next step is to inspect where `Commands` is consulted (token validation, dispatch, or AST construction).
- Check whether command normalization (e.g., upper/lowercase handling) happens before lookup to avoid mismatch bugs.

