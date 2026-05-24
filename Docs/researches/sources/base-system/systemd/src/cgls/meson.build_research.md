# Research: sources/base-system/systemd/src/cgls/meson.build

Source group: `group-008602-9235f59ef0c2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [sources/base-system/systemd/src/cgls/cgls.c](/home/sansha/Github/learn_archlinux/sources/base-system/systemd/src/cgls/cgls.c)

- **Purpose**
  - Implements `systemd-cgls`: recursively prints cgroup trees, optionally scoped to units, paths, current cgroup cwd, or a target machine.
  - Handles CLI parsing, output mode setup (pager/full width), bus lookup for units, and traversal/printing via shared cgroup display helpers.

- **Important symbols/configuration**
  - Global args/state:
    - `arg_pager_flags`, `arg_output_flags`
    - `arg_show_unit` (`SHOW_UNIT_NONE/SYSTEM/USER`)
    - `arg_names` (positional/unit names), `arg_full`, `arg_machine`
  - Entrypoints/helpers:
    - `help()` prints usage + common options table.
    - `parse_argv()` enforces option semantics and incompatibilities.
    - `run()` orchestrates runtime behavior and error handling.
    - `show_cg_info()` prints a normalized cgroup header.
  - Option behavior highlights:
    - `--unit` and `--user-unit` are mutually exclusive.
    - `--machine=` cannot be combined with `--unit/--user-unit`.
    - `--xattr[=BOOL]` / `-x` toggles `OUTPUT_CGROUP_XATTRS`.
    - `--cgroup-id[=BOOL]` / `-c` toggles `OUTPUT_CGROUP_ID`.
    - `-l` sets full-width output; auto-enabled when pager is active.

- **Dependencies**
  - Systemd internal libs/utilities:
    - CLI/options/logging: `options.h`, `log.h`, `main-func.h`
    - bus/runtime scope: `sd-bus.h`, `bus-util.h`, `runtime-scope.h`
    - cgroup resolution/render: `cgroup-show.h`, `cgroup-util.h`
    - string/path helpers: `strv.h`, `path-util.h`, `string-util.h`, `unit-name.h`
    - presentation: `pager.h`, `pretty-print.h`, `format-table.h`
  - Uses `show_cgroup*` and `show_cgroup_get_*` APIs for core tree lookup/rendering rather than implementing traversal locally.

- **Integration role**
  - This file is the CLI frontend layer for cgroup tree inspection; it translates user intent into calls to shared systemd cgroup and bus APIs.
  - It supports both system and user runtime scopes and optional machine targeting, fitting into systemd’s tooling suite alongside other inspection utilities.

- **Risks/edge cases**
  - Mixed error accumulation in loop (`r` retains first negative `q`) can hide later failures details.
  - Behavior differs by cwd when no args: inside `/sys/fs/cgroup` it prints that subtree, otherwise root tree; this can surprise users.
  - Legacy cgroup v1 controller spec is only warned/ignored, which may confuse scripts expecting strict failure.
  - Unit lookup depends on bus availability and unit name mangling; invalid/ambiguous names fail early.

- **Study notes**
  - Follow call chain for deeper understanding:
    - `show_cgroup_get_unit_path_and_warn()`
    - `show_cgroup_get_path_and_warn()`
    - `show_cgroup()` / `show_cgroup_by_path()`
  - Confirm output flag semantics in `cgroup-show.*` (`OUTPUT_*`) to understand exactly what each CLI switch changes.
  - Compare with other systemd tree/inspection tools for shared option patterns (pager/full-width/common options).

## [sources/base-system/systemd/src/cgls/meson.build](/home/sansha/Github/learn_archlinux/sources/base-system/systemd/src/cgls/meson.build)

- **Purpose**
  - Registers `systemd-cgls` in Meson build metadata.

- **Important symbols/configuration**
  - Appends one executable descriptor to `executables`:
    - `'name': 'systemd-cgls'`
    - `'public': true`
    - `'sources': files('cgls.c')`
  - Reuses shared `executable_template` (defined elsewhere), so compiler/link/install defaults come from project-level build logic.

- **Dependencies**
  - Build-time dependency on Meson variables `executables` and `executable_template`.
  - Source dependency is only `cgls.c` at this directory level; transitive link deps come from template/global systemd build definitions.

- **Integration role**
  - Connects the implementation file into systemd’s top-level executable generation pipeline and makes it a public installed tool.

- **Risks**
  - If `executable_template` changes globally, runtime/link/install characteristics of `systemd-cgls` change implicitly.
  - Minimal local build config means most behavior is non-local; debugging build issues requires tracing template expansion upstream.

- **Study notes**
  - Inspect top-level Meson files where `executable_template` is defined to understand linker flags, install paths, and conditional features affecting this binary.

