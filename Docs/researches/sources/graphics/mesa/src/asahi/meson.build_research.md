# Research: sources/graphics/mesa/src/asahi/meson.build

Source group: `group-020789-1bc8498e9123`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/asahi/.clang-format`

**Purpose**
- Defines local clang-format behavior for the Asahi subtree, inheriting parent style while overriding a few formatting rules.

**Important symbols/configuration**
- `BasedOnStyle: InheritParentConfig`: reuse top-level repo formatting as baseline.
- `DisableFormat: false`: formatting is active.
- `AlignConsecutiveBitFields: Consecutive`: vertically aligns adjacent bit-field declarations.
- `ColumnLimit: 80`: wraps lines at 80 chars.
- `BreakStringLiterals: false`: avoids auto-splitting string literals.
- `SpaceBeforeParens: ControlStatementsExceptControlMacros`: spacing before parentheses for control statements, with macro exception.

**Dependencies**
- Depends on `clang-format` supporting these keys/version semantics.
- Implicitly depends on a parent `.clang-format` in the directory hierarchy.

**Integration role**
- Keeps style consistent for generated/manual Asahi C/C++ code while allowing Asahi-specific readability choices (notably bit-field alignment and 80-column limit).

**Risks**
- Formatter-version drift can change behavior or reject options.
- `BreakStringLiterals: false` may preserve overlong strings, conflicting with `ColumnLimit`.
- Parent config changes can silently alter effective style.

**Study notes**
- If formatting diffs look unexpected, inspect both this file and inherited parent config.
- Verify clang-format version used in CI/dev matches expected option set.

---

## FILE: `sources/graphics/mesa/src/asahi/meson.build`

**Purpose**
- Top-level Meson orchestration for Asahi components in Mesa: conditionally includes subdirectories based on enabled drivers/tools and platform capability.

**Important symbols/configuration**
- `dep_iokit = dependency('IOKit', required : false)`: optional macOS IOKit probe (comment says used for r/e tooling on macOS).
- `inc_asahi = include_directories([...])`: shared include path set for `.`/`layout`/`lib`/`genxml`/`compiler`.
- Always enters `subdir('isa')`.
- Feature-gated subdirs:
  - If `with_gallium_asahi or with_asahi_vk or with_tools.contains('asahi')`:
    - `genxml`, `libagx`, `compiler`, `clc`
  - If `with_gallium_asahi or with_asahi_vk`:
    - `layout`, `lib`
  - Else if `dep_iokit.found()`:
    - minimal `genxml`, `lib` (for `libwrap.dylib`)
  - If `with_asahi_vk`: `vulkan`
  - If `with_tools.contains('drm-shim')`: `drm-shim`

**Dependencies**
- Meson feature/options variables from higher-level build (`with_gallium_asahi`, `with_asahi_vk`, `with_tools`).
- Optional system framework `IOKit`.
- Internal subprojects/modules: `isa`, `genxml`, `libagx`, `compiler`, `clc`, `layout`, `lib`, `vulkan`, `drm-shim`.

**Integration role**
- Acts as build graph switchboard for Asahi: selects full driver stacks, Vulkan-specific parts, tooling-only paths, or macOS minimal wrapper path.

**Risks**
- Mis-set Meson options can exclude required subdirs without obvious compile-time intent.
- `with_tools` string membership checks require consistent option naming.
- macOS fallback path (`IOKit`-gated minimal build) may diverge from main Linux driver paths and receive less coverage.
- Ordering assumptions across subdirs could matter if one subdir expects artifacts from another.

**Study notes**
- To reason about actual build outputs, inspect where `with_*` options are defined and defaults set in parent Meson files.
- Validate which targets each subdir exports (libraries/generated headers) to understand dependency edges.
- For tooling/debug issues, confirm whether build entered full Asahi path vs minimal `IOKit` path.

