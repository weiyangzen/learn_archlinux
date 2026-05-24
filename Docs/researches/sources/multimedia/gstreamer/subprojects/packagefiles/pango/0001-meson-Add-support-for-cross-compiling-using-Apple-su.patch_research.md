# Research: sources/multimedia/gstreamer/subprojects/packagefiles/pango/0001-meson-Add-support-for-cross-compiling-using-Apple-su.patch

Source group: `group-025327-888ecf8a972c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/packagefiles/pango/0001-meson-Add-support-for-cross-compiling-using-Apple-su.patch`

**Purpose**  
Adjust Pango’s Meson logic so Apple-platform cross builds distinguish `macOS` from other Darwin targets (for example iOS-family SDKs), instead of treating all `darwin` hosts as macOS.

**Important symbols/configuration**  
- `subsystem = ''` introduced in top-level `meson.build`.
- `subsystem = host_machine.subsystem()` set when `host_system == 'darwin'`.
- CoreText probe gate changed:  
  `if host_system == 'darwin'` → `if host_system == 'darwin' and subsystem == 'macos'`.
- Quartz backend source inclusion gate changed similarly in `pango/meson.build`.
- Test flag gate changed similarly in `tests/meson.build` for `-DHAVE_CARBON`.

**Dependencies / platform assumptions**  
- Relies on Meson machine introspection: `host_machine.system()` and `host_machine.subsystem()`.
- Apple frameworks/features affected: CoreText/Quartz/Carbon-related code paths.
- Patch touches build-time behavior only; no C runtime logic changes.

**Integration role in repo**  
- This is a downstream packaging patch under GStreamer’s `subprojects/packagefiles/pango`, applied to vendored Pango source during build.
- It narrows macOS-specific backend/test activation to prevent invalid feature checks when targeting non-macOS Darwin platforms.

**Risks / caveats**  
- Potential Meson-version sensitivity if `host_machine.subsystem()` behavior differs across versions.
- If a target reports unexpected subsystem strings, macOS-specific paths may be skipped unintentionally.
- Test coverage for Apple non-macOS targets may still be limited beyond these guards.

**Study notes**  
- The patch modifies three files: top-level `meson.build`, `pango/meson.build`, and `tests/meson.build`.
- Also observed: `.meson-subproject-wrap-hash.txt` appears only in the `.new` tree, likely packaging metadata rather than functional build logic.

