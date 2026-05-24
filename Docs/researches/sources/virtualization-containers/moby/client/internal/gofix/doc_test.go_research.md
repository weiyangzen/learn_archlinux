# Research: sources/virtualization-containers/moby/client/internal/gofix/doc_test.go

Source group: `group-032347-9d61b7ca173c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/client/internal/gofix/doc_test.go`

**Purpose**
- Acts as an in-repo research/test note for Go’s `//go:fix inline` behavior against deprecated Moby client APIs.
- Documents expected `go fix` rewrites and explicitly records known failure patterns, so maintainers can reproduce and reason about tool limitations.

**Important symbols / configuration**
- File-level package: `package gofix`.
- Core directives under test (in commented examples):
  - `//go:fix inline` on deprecated alias/type/function shims.
  - Deprecated targets:
    - `StrSlice` alias -> `[]string`
    - `NewClientWithOpts(...Opt)` -> `New(...Opt)`
    - `WithVersion(string)` -> `WithAPIVersion(string)`
    - `WithVersionFromEnv()` -> `WithAPIVersionFromEnv()`
- Repro commands:
  - `go fix -mod=readonly ./...`
  - `go fix -mod=readonly -diff ./...`

**Dependencies**
- Conceptual dependency on Go toolchain fixer (`go fix`) supporting `//go:fix inline`.
- Example imports show dependency surface in consumer code (`github.com/moby/moby/client`, `api/types/container`, deprecated `api/types/strslice`).
- No executable test logic in this snippet; dependency is documentation-driven.

**Integration role**
- Serves as living documentation for `client/internal/gofix` behavior and edge cases.
- Provides package-level examples (`a`..`k`) that likely map to sibling fixture directories used to validate migration ergonomics.
- Bridges API deprecation policy and automated source migration expectations.

**Risks**
- The documented failing cases (`f`..`k`) indicate non-trivial limitations in inline fix composition:
  - Multiple related rewrites in same package/file set.
  - Nested inline scenarios.
  - Multi-package test layouts (`main` vs `main_test`).
- Risk for downstream users: partial migrations that appear “successful” but leave deprecated usage.
- Since this is comment-based documentation, drift risk exists if tool behavior changes without updating notes.

**Study notes**
- Key observation: successful single-step rewrites work when inlines are non-nested and isolated.
- Re-running `go fix` does not converge for listed failing patterns, suggesting algorithmic constraints rather than conflict retries.
- Useful next investigation axis: whether failures stem from AST rewrite ordering, package boundary handling, or idempotency checks in Go fix passes.

