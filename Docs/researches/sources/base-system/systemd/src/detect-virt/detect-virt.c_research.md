# Research: sources/base-system/systemd/src/detect-virt/detect-virt.c

Source group: `group-008632-750a571b7d23`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/systemd/src/detect-virt/detect-virt.c`

**Purpose**  
Implements `systemd-detect-virt`, a CLI probe tool that reports virtualization context (VM, container, chroot, user namespace, confidential VM) and uses exit status for scripting.

**Important symbols / configuration**
- `arg_quiet` toggles stdout output while preserving exit-status behavior.
- `arg_mode` enum selects detection scope:
  - `ANY_VIRTUALIZATION`, `ONLY_VM`, `ONLY_CONTAINER`, `ONLY_CHROOT`, `ONLY_PRIVATE_USERS`, `ONLY_CVM`.
- `help()` builds and prints option table using systemd’s `OptionParser`/table helpers.
- `parse_argv()` handles:
  - common `--help`/`--version`
  - `-q/--quiet`, `-c/--container`, `-v/--vm`, `-r/--chroot`, `--private-users`, `--cvm`
  - `--list`, `--list-cvm` string-table dumps.
- `run()` dispatches to detectors:
  - `detect_virtualization`, `detect_vm`, `detect_container`
  - `running_in_chroot`, `running_in_userns`
  - `detect_confidential_virtualization`
- Exit semantics: returns `0` when requested virtualization condition is present, non-zero when absent (via `DEFINE_MAIN_FUNCTION_WITH_POSITIVE_FAILURE`).

**Dependencies**
- Internal systemd utility layers: logging (`log.h`), options parsing (`options.h`), string-table dumps (`string-table.h`), pretty/ANSI/table output.
- Virtualization detection backends from `virt.h` and `confidential-virt.h`.

**Integration role**
- Thin frontend over shared detection APIs; intended for scripts and diagnostics.
- Produces normalized string labels via `virtualization_to_string()` / `confidential_virtualization_to_string()`.

**Risks / notable quirks**
- `--cvm` path in `parse_argv()` does `arg_mode = ONLY_CVM; return 1;` instead of `break;`.  
  This makes parsing order-dependent and can skip later options/validation (e.g., trailing args not checked if `--cvm` appears early).
- Mode setting is last-wins for most flags; mixed mode flags are not rejected, so behavior follows final parsed mode.
- Output includes `"none"` when not virtualized unless `--quiet`, which callers must handle if parsing stdout.

**Study notes**
- Good file to trace systemd CLI style patterns: `OptionParser`, `_cleanup_` ownership macros, and “string + exit code” dual interface.
- Compare behavior of `--list`/`--list-cvm` versus detection modes when reviewing script compatibility.

---

### `sources/base-system/systemd/src/detect-virt/meson.build`

**Purpose**  
Registers `systemd-detect-virt` in the systemd Meson build as a public executable.

**Important symbols / configuration**
- Appends to `executables` using `executable_template`.
- Fields:
  - `'name': 'systemd-detect-virt'`
  - `'public': true`
  - `'sources': files('detect-virt.c')`

**Dependencies**
- Relies on shared Meson template/configuration from higher-level build files (`executable_template`, global linker/compile settings).

**Integration role**
- Connects the single C source into the overall systemd build/install surface.
- `public: true` indicates user-facing tool packaging/exposure.

**Risks / study notes**
- Minimal file; behavior and linkage complexity live in top-level Meson templates, not here.
- Any feature expansion of the tool likely requires only source changes unless new deps need explicit build wiring.

