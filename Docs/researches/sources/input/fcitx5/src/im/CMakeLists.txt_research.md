# Research: sources/input/fcitx5/src/im/CMakeLists.txt

Source group: `group-022564-ccbb244e0ae5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/input/fcitx5/src/im/CMakeLists.txt`

### Purpose
This CMake fragment conditionally includes the `keyboard` input-method module in the build. It acts as a feature gate at the `src/im` level.

### Important Symbols / Configuration
- `ENABLE_KEYBOARD`: Boolean CMake option/variable controlling whether keyboard IM code is compiled.
- `add_subdirectory(keyboard)`: Pulls `src/im/keyboard` into the build graph when enabled.

### Dependencies
- Depends on `ENABLE_KEYBOARD` being defined upstream (top-level or parent CMake logic).
- Requires a valid `keyboard/CMakeLists.txt` and associated sources when enabled.

### Integration Role
- Serves as a modular build switch for the keyboard input method.
- Keeps the IM subsystem optional and configurable for different packaging/runtime targets.

### Risks
- If `ENABLE_KEYBOARD` is unset unexpectedly, keyboard IM may be silently excluded.
- If enabled but `keyboard/` content is missing or broken, configuration/build fails at subdirectory inclusion.

### Study Notes
- Trace where `ENABLE_KEYBOARD` is declared (`option(...)` or cache variable) to understand default behavior.
- Check whether downstream modules assume keyboard IM presence, which could create feature-coupling issues when disabled.

