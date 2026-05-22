# Research: sources/base-system/attr/doc/CHANGES

## Purpose
Chronological changelog for the `attr` project, spanning `attr-1.0.0` through `attr-2.4.44`. It records feature additions, portability fixes, packaging updates, translation additions, and bug fixes across CLI tools and `libattr`.

## Important Symbols/Config
- Version milestones: `attr-2.4.0` (symbol versioning in `libattr`), `attr-2.3.0` (trusted namespace transition), `attr-2.0.0` (new syscall interface + `getfattr`/`setfattr` integration).
- APIs and tools repeatedly referenced: `attr_copy_file`, `attr_copy_fd`, `attr_copy_check_permissions`, `attr(1)`, `attr(5)`, `getfattr(1)`, `setfattr(1)`.
- Compatibility toggles/behaviors: `COMPAT_XFSROOT` environment behavior, `PATH_MAX` handling, `ENOATTR`/`ENODATA` handling notes.
- Build/distribution context: Debian/RPM packaging changes, cross-compile and architecture syscall-number support.

## Dependencies
- Tightly coupled to Linux extended-attribute/syscall behavior and filesystem namespace conventions (including XFS compatibility behavior).
- Mentions integration points with build tooling (`configure`, packaging scripts, m4 macro updates) and localization workflow.

## Integration Role
Acts as historical provenance for maintainers and downstream packagers. It explains why compatibility code and build behavior exist, and helps correlate old behavior with current interfaces and package versions.

## Risks
- Not normative: entries are concise and may omit implementation details needed for exact behavioral reconstruction.
- Historical naming and legacy assumptions (e.g., old namespace compatibility and syscall pathways) can be misapplied if treated as current policy.
- One contributor name line shows a character-encoding artifact in this copy, which can reduce citation clarity.

## Study Notes
- For API/ABI research, start at `2.4.0` (symbol versioning) and `2.3.0` (namespace transition), then trace forward.
- For filesystem copy semantics, track entries around recursive walking, symlink behavior, and `ENOTSUP` noise reduction.
- For portability archaeology, use the architecture and build-system entries in early `2.0.x` releases.

