# Research: sources/desktop/kwin/src/plugins/strip-effect-metadata.py

Source group: `group-011285-af070be34b99`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/kwin/src/plugins/CMakeLists.txt`

**Purpose**
- Central build/packaging entrypoint for KWin plugins/effects under `src/plugins`.
- Defines helper functions/macros to standardize effect config plugins, builtin effects, and scripted packages.
- Registers all effect/plugin subdirectories and gates optional ones by feature flags.

**Important symbols/configuration**
- `kwin_add_effect_config(name)`: wraps `kcoreaddons_add_plugin(... INSTALL_NAMESPACE "kwin/effects/configs")`; sets `TRANSLATION_DOMAIN="kwin"`.
- `find_package(Python3 COMPONENTS Interpreter)` + `add_feature_info(...)`: CMake-time dependency check for metadata stripping script.
- `KSEM_EXE`: path to `strip-effect-metadata.py`.
- `kwin_strip_builtin_effect_metadata(target, metadata)`:
  - Generates `${metadata}.stripped` via `add_custom_command`.
  - Appends output to target `AUTOGEN_TARGET_DEPENDS` so autogen waits for stripped file.
- `kwin_add_builtin_effect(name)`:
  - Adds static plugin in `kwin/effects/plugins`.
  - Invokes metadata stripping.
  - Installs original `metadata.json` renamed to `${name}.json` under `.../kwin-wayland/builtin-effects/`.
- `kwin_add_scripted_effect` / `kwin_add_script`:
  - Use `kpackage_install_package(...)`.
  - Copy `contents` and `metadata.json` into build tree for test discoverability without install.

**Dependencies**
- KDE/CMake APIs: `kcoreaddons_add_plugin`, `kpackage_install_package`, `add_feature_info`.
- Python3 interpreter for `strip-effect-metadata.py`.
- Numerous plugin subdirectories (effect modules), plus optional modules behind:
  - `KWIN_BUILD_NOTIFICATIONS`
  - `PipeWire_FOUND`
  - `KWIN_BUILD_RUNNERS`
  - `TARGET K::KGlobalAccelD`
  - `KWIN_BUILD_EIS`
  - `KWIN_BUILD_GAMECONTROLLER`

**Integration role**
- Acts as the orchestration layer connecting per-effect folders to the overall KWin build.
- Enforces consistent plugin namespace, translation domain, metadata processing, and install layout.

**Risks / edge cases**
- `kwin_strip_builtin_effect_metadata` depends only on `${metadata}` file; if script logic changes, rebuild may miss unless CMake reconfigures.
- `file(COPY ...)` for scripts/effects is noted FIXME (not incremental like `add_custom_command`), can produce stale test artifacts.
- Build feature variability (flags/deps) means plugin set differs across environments; tests/docs must account for conditional availability.

**Study notes**
- Verify where `${metadata}.stripped` is consumed at compile/runtime (this file only wires generation/dependency).
- Track interaction between stripped compile-time metadata and installed full JSON metadata.
- Optional plugin gates are key for reproducing distro/build differences.

---

## `sources/desktop/kwin/src/plugins/strip-effect-metadata.py`

**Purpose**
- Build helper that minimizes builtin effect metadata JSON to reduce executable size and JSON parse overhead.

**Important symbols/configuration**
- CLI args:
  - `--source` (required input JSON)
  - `--output` (required output JSON)
- Output shape is fixed to:
  - `{"KPlugin": {"EnabledByDefault": <value>}}`
- Entry point: `main()` guarded by `if __name__ == "__main__"`.

**Dependencies**
- Python stdlib only: `argparse`, `json`.
- Assumes input has `original_json["KPlugin"]["EnabledByDefault"]`.

**Integration role**
- Invoked by CMake custom command in plugins CMake file during builtin effect build flow.

**Risks / edge cases**
- No validation/error handling for missing keys or malformed JSON; build fails with Python exception.
- Non-atomic write to output file; interruption could leave partial file.
- Intentionally discards all metadata except `EnabledByDefault`; any future runtime need for additional fields must update script + build consumers.

**Study notes**
- Confirm downstream parser expects only `EnabledByDefault` for builtin effects.
- If metadata schema evolves, this script is a likely break point and should be versioned/tested with schema changes.

