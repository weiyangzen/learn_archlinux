# Research: sources/desktop/kwin/src/plugins/logout/CMakeLists.txt

Source group: `group-011349-7f681392cbed`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/kwin/src/plugins/logout/CMakeLists.txt`

#### Purpose
Defines the build-system registration for the `logout` KWin scripted effect package.

#### Important symbols / configuration
- `kwin_add_scripted_effect(logout package)`
  - Registers a scripted effect named `logout`.
  - Uses `package` as the source layout/type indicator expected by KWin’s CMake macros.

#### Dependencies
- Relies on KWin’s CMake infrastructure providing `kwin_add_scripted_effect(...)`.
- Implicitly depends on the effect package contents existing in the expected directory structure (not shown in this chunk).

#### Integration role
- Acts as the plugin’s build entrypoint.
- Connects this effect into the larger KWin plugin/effects build so it can be installed/discovered with other effects.

#### Risks
- If the macro is unavailable (wrong CMake include/order), configuration fails.
- If package metadata/files are missing or malformed, build/install may succeed partially but runtime loading can fail.
- Minimal local validation here; correctness is delegated to macro behavior and package contents.

#### Study notes
- Next verification point is where `kwin_add_scripted_effect` is defined (top-level KWin CMake modules) to confirm install paths, required metadata, and runtime registration behavior.
- Review sibling effect plugin `CMakeLists.txt` files to confirm naming and packaging conventions.

