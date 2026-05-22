# Research: sources/base-system/btrfs-progs/common/path-utils.h

- Purpose: Public path/device helper declarations.
- Important symbols/config: canonicalization, path concatenation/copy, type checks, loop comparison, containment check, basename/dirname wrappers, subvolume name validator.
- Dependencies: system path limits/types.
- Integration role: Shared utility boundary for modules that handle user-supplied paths and device names.
- Risks: Some APIs return mixed semantic ranges (0/1 or negative errno); misuse can cause inverted logic.
- Study notes: Exposes small but broad utility surface used across many command entrypoints.
