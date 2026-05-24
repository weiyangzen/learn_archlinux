# Research: sources/virtualization-containers/podman/pkg/seccomp/seccomp.go

Source group: `group-034770-ffc342d5cb6d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/pkg/seccomp/seccomp.go`

### Purpose
Defines the seccomp policy selection primitives for Podman: policy enum values, accepted string forms, and validation/lookup logic for user-facing policy input.

### Important symbols and configuration
- `ContainerImageLabel = "io.containers.seccomp.profile"`
  - Annotation key used to reference an embedded seccomp profile in container images.
- `type Policy int`
  - Enum-like policy type.
- `const` policies:
  - `PolicyDefault`: use `SecurityConfig.SeccompProfilePath` if set; otherwise default profile.
  - `PolicyImage`: use `SecurityConfig.SeccompProfileFromImage`; otherwise fallback to default behavior.
- `supportedPolicies map[string]Policy`
  - Accepted inputs: `""`, `"default"`, `"image"`.
  - Empty string intentionally aliases to default behavior.
- `LookupPolicy(s string) (Policy, error)`
  - Converts string input to `Policy`.
  - On invalid input, returns error with sorted valid policy names (excluding empty string).

### Dependencies
- Standard library only:
  - `fmt` for formatted errors.
  - `sort` to make error output deterministic.

### Integration role
- Likely called by CLI/config parsing paths that accept a seccomp policy string.
- Provides a single canonical mapping from external string values to internal `Policy`, reducing drift across callers.
- Error determinism (`sort.Strings`) helps stable tests and consistent UX.

### Risks / edge cases
- Input matching is exact and case-sensitive; values like `"Default"` or `" image "` will fail unless normalized upstream.
- Empty string being valid can hide misconfigurations if callers unintentionally pass unset values.
- `supportedPolicies` is mutable package state (`var` map), so accidental runtime mutation in-package could alter behavior.
- Error text uses `%+q` with a string slice; output format is quoted but may be slightly unusual for end users.

### Study notes
- This file is intentionally minimal and policy-focused; enforcement behavior is elsewhere.
- Key relationship to trace next: where `LookupPolicy` is called and how `PolicyImage` fallback to default is implemented in runtime config resolution.

