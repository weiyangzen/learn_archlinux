# Research: sources/base-system/systemd/mkosi/mkosi.conf.d/extra-search-path.conf

Source group: `group-008466-9ef6d9222c82`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/systemd/mkosi/mkosi.conf.d/build.conf`

- **Purpose**: Conditionally add the `build` image as a dependency when `NO_BUILD` is not set to `1`.
- **Important symbols/config**:
  - `[Match] Environment=!NO_BUILD=1`: activate this fragment unless env exactly equals `NO_BUILD=1`.
  - `[Config] Dependencies=build`: inject `build` into dependency set.
- **Dependencies**: Explicitly references a subimage/profile named `build`.
- **Integration role**: Acts as a gating rule so normal runs pull in build-related inputs, while `NO_BUILD=1` can skip that behavior.
- **Risks / edge cases**:
  - Behavior depends on exact env matching; unexpected env formats may not disable it.
  - Assumes `build` dependency is valid/defined elsewhere.
- **Study notes**:
  - Verify how mkosi merges multiple `Dependencies=` assignments across fragments.
  - Confirm whether “ephemeral sources” behavior is entirely implied by `Dependencies=build` or also implemented in other files/scripts.

---

### `sources/base-system/systemd/mkosi/mkosi.conf.d/extra-search-path.conf`

- **Purpose**: Add `%D/build` to build-time search paths, but only if that directory exists.
- **Important symbols/config**:
  - `[Match] PathExists=%D/build`: conditional activation based on directory presence.
  - `[Build] ExtraSearchPaths=%D/build`: extends path lookup for build resources.
- **Dependencies**: Depends on `%D/build` being created/populated by earlier steps.
- **Integration role**: Bridges generated/build artifacts into later mkosi build resolution without hard-failing when absent.
- **Risks / edge cases**:
  - If `%D/build` is stale, wrong artifacts may be picked up.
  - Search-path precedence could unintentionally shadow default resources.
- **Study notes**:
  - Check ordering/precedence of `ExtraSearchPaths` relative to defaults.
  - Trace what writes `%D/build` and lifecycle/cleanup guarantees.

---

### `sources/base-system/systemd/mkosi/mkosi.conf.d/none.conf`

- **Purpose**: Optimize “build script rerun” mode (`Format=none`) by clearing dependencies and re-adding only `build`.
- **Important symbols/config**:
  - `[Match] Format=none`: applies only in `none` format mode.
  - `[Config] Dependencies=`: clears inherited dependencies.
  - `[Config] Dependencies=build`: sets minimal dependency set afterward.
- **Dependencies**: Final intended dependency is only `build`.
- **Integration role**: Performance-focused override to avoid unnecessary subimage resolution in a no-image-output workflow.
- **Risks / edge cases**:
  - Clearing dependencies may drop required side dependencies if assumptions change.
  - Correctness relies on `build` being sufficient for this mode.
- **Study notes**:
  - Confirm mkosi semantics of empty assignment as “reset list”.
  - Identify which workflows set `Format=none` and validate they truly need only `build`.

