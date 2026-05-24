# Research: sources/base-system/polkit/src/meson.build

Source group: `group-004335-bd5d8fda85c1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/polkit/src/meson.build`

- **Purpose**
  - Top-level Meson build orchestration for `src/` in polkit: sets include path, linker symbol-export policy input, and conditionally includes component subdirectories.

- **Important symbols/configuration**
  - `src_inc = include_directories('.')`: exposes current source dir headers to sub-builds.
  - `symbol_map = meson.current_source_dir() / 'symbol.map'`: resolves linker version-script file.
  - `ldflags = cc.get_supported_link_arguments('-Wl,--version-script,@0@'.format(symbol_map))`: probes whether the compiler/linker supports `--version-script` and stores compatible link args.
  - `subdir('polkit')`: always builds core polkit library/module.
  - `if not get_option('libs-only')`: gates non-library pieces (`polkitbackend`, `polkitagent`, `programs`).
  - `enable_examples = get_option('examples')` + conditional `subdir('examples')`: optional example build toggle.

- **Dependencies**
  - Meson built-ins (`include_directories`, `subdir`, `get_option`, `meson.current_source_dir`).
  - Toolchain support for linker argument probing via `cc.get_supported_link_arguments`.
  - Relies on sibling directories and build definitions: `polkit/`, `polkitbackend/`, `polkitagent/`, `programs/`, `examples/`.
  - Relies on `src/symbol.map`.

- **Integration role**
  - Acts as a control point for feature/profile builds:
    - **Library-only packaging** via `libs-only`.
    - **Developer/demo artifacts** via `examples`.
  - Prepares `ldflags` that downstream targets can apply to enforce public symbol boundaries.

- **Risks**
  - `ldflags` is only computed here; if subtargets don’t actually apply it, symbol visibility policy may not be enforced.
  - Behavior depends on linker support; unsupported toolchains may silently skip version-script hardening if not handled elsewhere.
  - Option-driven subdir exclusion can hide runtime components in minimal builds if packagers misconfigure options.

- **Study notes**
  - Verify where `ldflags` is consumed in subdir `meson.build` files.
  - Check project-level `meson_options.txt` definitions for `libs-only` and `examples` defaults.
  - Confirm packaging/build profiles align with expected components (core libs vs agents/programs).

---

## FILE: `sources/base-system/polkit/src/symbol.map`

- **Purpose**
  - Linker version script controlling exported symbols from shared objects.

- **Important symbols/configuration**
  - `global: polkit_*;` exports only symbols matching the `polkit_` prefix.
  - `local: *;` hides all other symbols by default.

- **Dependencies**
  - Consumed by linker through `-Wl,--version-script,<path>` (prepared in `src/meson.build`).
  - Effective only when toolchain/linker supports GNU-style version scripts and build targets apply the flag.

- **Integration role**
  - Enforces a narrow ABI surface: public API remains `polkit_*`, internal symbols stay non-exported.
  - Supports ABI stability and reduces accidental symbol collisions/leakage.

- **Risks**
  - Over-broad pattern (`polkit_*`) may export unintended prefixed internals if naming discipline slips.
  - New intended public symbols without `polkit_` prefix will be hidden unless map/policy is updated.
  - If not consistently applied to all relevant shared libraries, symbol visibility guarantees become uneven.

- **Study notes**
  - Cross-check actual exported symbols (`nm -D`/`readelf -Ws`) against intended API.
  - Track ABI changes by diffing this map and public headers together.

