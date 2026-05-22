# Research: sources/base-system/btrfs-progs/common/box.h

- Purpose: Macro layer supporting “single binary / many tools” mode where command entrypoints are switched by executable name.
- Important symbols/config: `ENABLE_BOX` gate; `BOX_MAIN(name)` maps to `name##_main` when boxed, otherwise `main`; `DECLARE_BOX_MAIN` declarations for built-in tools (`mkfs`, `image`, `convert`, `btrfstune`, `find_root`).
- Dependencies: Build-time flag (`ENABLE_BOX`) and matching function definitions in command modules.
- Integration role: Allows dual build strategy (standalone tool vs multiplexed busybox-like binary) without changing command source signatures.
- Risks: Declaration/definition mismatch can break link; tool list in header must stay aligned with compiled command set.
- Study notes: This file is compile-time dispatch glue, not runtime logic.
