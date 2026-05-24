# Research: sources/base-system/systemd/src/path/meson.build

Source group: `group-008760-1ec1a80c9b33`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/systemd/src/path/meson.build`

**Purpose**
- Registers the `systemd-path` CLI binary in systemd’s Meson build graph.

**Important symbols/configuration**
- Appends one entry to `executables` using `executable_template`.
- Sets:
  - `name: "systemd-path"`
  - `public: true` (installed/public-facing tool)
  - `sources: files("path-tool.c")`

**Dependencies**
- Relies on build-system conventions from the surrounding `executable_template` and `executables` list defined elsewhere in systemd Meson files.

**Integration role**
- This is the wiring layer that turns `path-tool.c` into an installable command (`systemd-path`), making the source file reachable from the global build.

**Risks**
- Mostly low-risk; failures here are build/integration failures (tool not built/installed), not runtime logic bugs.

**Study notes**
- To trace compile/link flags and install paths, inspect where `executable_template` is defined in parent Meson files.


## `sources/base-system/systemd/src/path/path-tool.c`

**Purpose**
- Implements `systemd-path`, a CLI that prints known systemd/user path locations via `sd_path_lookup()`.

**Important symbols/configuration**
- `arg_suffix`: optional suffix appended during lookups (`--suffix=SUFFIX`).
- `arg_pager_flags`: controls pager behavior (`--no-pager`).
- `path_table[_SD_PATH_MAX]`: enum-indexed map from `SD_PATH_*` constants to CLI names (e.g. `systemd-system-unit`, `user-runtime`, credential-store variants).
- `order_cmp()` + `typesafe_qsort()`: sorts displayed path names lexicographically for stable human output.
- `list_paths()`:
  - Opens pager.
  - Iterates all known path IDs.
  - Calls `sd_path_lookup(id, arg_suffix, &p)`.
  - Logs `-ENXIO` at debug and continues; aggregates other errors with `RET_GATHER`.
- `print_path(const char *n)`:
  - Exact name match against `path_table`.
  - Prints one resolved path or returns `EOPNOTSUPP` if unknown.
- `parse_argv()`:
  - Uses systemd `OptionParser` macros for common flags/help/version.
- `run()` + `DEFINE_MAIN_FUNCTION(run)`:
  - Entry point; list-all when no args, otherwise resolve each requested name.

**Dependencies**
- Public API: `sd-path.h` (`sd_path_lookup`, `SD_PATH_*`, `_SD_PATH_MAX`).
- Internal helpers: logging (`log.h`), option parsing (`options.h`), pager, formatting, sorting, string/strv utils, table help output.
- libc/stdio for output.

**Integration role**
- User-facing inspection/debug utility for systemd path resolution rules.
- Bridges libsystemd path API to shell workflows and diagnostics.

**Risks**
- **Enum/table drift risk**: correctness depends on `path_table` staying aligned with `_SD_PATH_MAX` / `SD_PATH_*`.
- **Silent partial failure behavior**: in list mode, `-ENXIO` is downgraded to debug and skipped, so missing categories may be easy to miss unless logging is enabled.
- **Name strictness**: CLI accepts only exact canonical names from `path_table`; no aliases.

**Study notes**
- Compare output semantics with `man systemd-path(1)` and `sd_path_lookup(3)` for expected `-ENXIO` cases.
- If researching path provenance, follow `sd_path_lookup()` implementation in libsystemd to see env/XDG/system defaults and precedence rules.

