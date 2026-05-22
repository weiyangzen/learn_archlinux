# Research: sources/arch-packaging/pacman/scripts/po/remove-potcdate.sin

## Purpose
Small `sed` program used during gettext/POT handling to remove the `"POT-Creation-Date: ..."` header line from POT content. This supports deterministic template normalization (avoids timestamp-only diffs).

## Important Symbols And Config
- Pattern match target:
- `/^"POT-Creation-Date: .*"$/`
- Control-flow labels and branching:
- `:a`, `:b`, `ta`, `bb`
- Hold-space logic:
- swaps pattern/hold space via `x`
- probes emptiness via `s/P/P/` + conditional branch
- deletes first matched line with `d`, keeps later matches unchanged.

## Dependencies
- Requires standard `sed` behavior with hold-space and branching support.
- Intended to be invoked by translation/build scripts in the pacman `scripts/po` workflow (alongside POT generation/update steps).

## Integration Role
- Acts as a post-processing filter on POT headers.
- Reduces noise in VCS history and helps reproducible translation artifacts by stripping volatile creation-date metadata.

## Risks
- Assumes exact quoted line format used by gettext POT headers; format drift would bypass removal.
- Logic intentionally removes only the first matching occurrence; unexpected duplicated header layout could preserve extra lines.

## Study Notes
- File is plain ASCII text, `432 bytes`, `19` lines.
- Comments clearly document first-occurrence detection via hold-space emptiness.
