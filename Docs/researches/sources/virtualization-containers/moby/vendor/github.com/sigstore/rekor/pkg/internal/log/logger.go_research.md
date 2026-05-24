# Research: sources/virtualization-containers/moby/vendor/github.com/sigstore/rekor/pkg/internal/log/logger.go

Source group: `group-033941-f120225b91b8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/sigstore/rekor/pkg/internal/log/logger.go`

**Purpose**
- Defines a minimal internal logging abstraction for Rekor code (`LoggerImpl`) and provides a default no-op implementation.
- Ensures logging calls are always safe to make even if no real logger is configured.

**Important symbols / configuration**
- `type LoggerImpl interface { Error, Errorf, Panic, Info, Infof }`
  - Standardized logging surface used by internal packages.
- `var Logger LoggerImpl = &discardLogger{}`
  - Global logger singleton, initialized to discard behavior by default.
- `type discardLogger struct{}`
  - Default implementation:
  - `Error/Errorf/Info/Infof` are no-ops.
  - `Panic(...any)` calls `panic(err)` directly.

**Dependencies**
- No external imports.
- Uses Go built-ins only (`panic`, `any`, variadics).

**Integration role**
- Acts as an internal seam for dependency injection: other package code can call `log.Logger.*` without coupling to a concrete logging backend.
- In vendored context under Moby, this preserves Rekor’s internal API shape while allowing host code/tests to swap `Logger` if needed.

**Risks / caveats**
- Global mutable `Logger` can be replaced at runtime; without discipline this can cause test cross-talk or unexpected behavior.
- Default no-op logger hides `Info/Error` output, which can reduce observability if caller forgets to install a real logger.
- `Panic(err ...any)` panics with a `[]any` payload, not formatted text; panic output may be less ergonomic than expected.

**Study notes**
- This file is intentionally tiny: abstraction + default.
- To trace actual logging behavior, look for assignments to `log.Logger` elsewhere in Rekor code.
- When auditing runtime diagnostics, verify whether this default was overridden during initialization.

