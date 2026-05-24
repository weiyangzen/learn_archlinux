# Research: sources/virtualization-containers/podman/vendor/github.com/openshift/imagebuilder/dockerfile/command/command.go

Source group: `group-035438-4401fe978559`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/openshift/imagebuilder/dockerfile/command/command.go`

### Purpose
Defines the canonical Dockerfile instruction names used by this vendored `openshift/imagebuilder` package, and exposes a membership set (`Commands`) for quick validation/checking of supported instructions.

### Important symbols / configuration
- Constants for instruction keywords (all lowercase), e.g.:
  - `Add`, `Arg`, `From`, `Run`, `Cmd`, `Entrypoint`, etc.
- `var Commands = map[string]struct{}{...}`
  - Acts as a set of all supported commands.
  - `struct{}` value keeps memory overhead minimal for set membership.

### Dependencies
- No imports; pure data declaration.
- Downstream parser/validator code in the imagebuilder stack likely depends on these exact constant values and set contents.

### Integration role
- Serves as a shared single source of truth for command names.
- Helps avoid string duplication/typos across parser logic.
- Enables O(1) checks like `if _, ok := command.Commands[token]; ok { ... }`.

### Risks / edge cases
- Command coverage can drift from Dockerfile spec evolution (`STOPSIGNAL` present as `StopSignal`, but newer directives like `platform`-related parser behaviors are not represented here as commands).
- `Maintainer` remains listed although deprecated in modern Dockerfile practice; could preserve legacy compatibility but may confuse strict-spec users.
- Case assumptions: constants are lowercase; callers must normalize input before lookup.

### Study notes
- This file is intentionally minimal and foundational; behavior comes from consumers.
- When investigating parsing bugs, verify:
  1. input normalization (case folding/trim),
  2. membership checks against `Commands`,
  3. whether unsupported directives are expected by target Dockerfile dialect/version.

