# Research: sources/base-system/pciutils/tools/build-man

Source group: `group-004324-e6b882d52d58`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/pciutils/tools/build-man`

### Purpose
Shell helper that generates a manpage (or similar templated text) by replacing placeholder tokens in a source file and writing the rendered output to a target file.

### Important symbols / configuration
- Positional args:
  - `$1`: source template path
  - `$2`: target output path
- Required environment variables (implicitly):
  - `DATE` → substitutes `@TODAY@`
  - `VERSION` → substitutes `@VERSION@` as `pciutils-$VERSION`
  - `IDSDIR` → substitutes `@IDSDIR@`
  - `PCI_IDS` → substitutes `@PCI_IDS@`
- Safety/flow:
  - `set -e` makes script fail on command errors.
  - Hard arg-count check (`[ $# != 2 ]`) with usage message.

### Dependencies
- Runtime tools: POSIX `sh`, `sed`.
- No internal repo imports; relies on caller-provided environment and file paths.

### Integration role
Likely used in build/install docs pipeline for `pciutils`, turning a template man source into final man content with build-time values (date/version/paths). It is a small glue step between packaging/build metadata and generated documentation artifacts.

### Risks / edge cases
- Unset/empty env vars silently produce broken substitutions.
- `sed` replacement is not escaped for special characters in env values (`&`, backslashes, delimiter conflicts), which can corrupt output.
- No validation that source exists/readable or target directory exists beyond shell/sed failure.
- Non-portable formatting or unexpected chars in path/version variables may break `sed` expressions.

### Study notes
- This script assumes controlled build inputs; robustness is minimal by design.
- If hardening is needed, add explicit env-var checks and escape replacement values before passing to `sed`.
- Token format indicates template-driven manpage generation (`@TOKEN@` convention).

