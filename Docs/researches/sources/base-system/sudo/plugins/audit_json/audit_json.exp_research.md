# Research: sources/base-system/sudo/plugins/audit_json/audit_json.exp

Source group: `group-008313-e0b3f082c0c4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/sudo/plugins/audit_json/Makefile.in`

**Purpose**
Build/install recipe for the `audit_json` sudo audit plugin as a shared libtool module (`audit_json.la` -> `.so` plugin), plus static-analysis helper targets.

**Important symbols/configuration**
- Build/toolchain vars from `configure`: `CC`, `CPP`, `LIBTOOL`, `CPPFLAGS`, `CFLAGS`, `LDFLAGS`, `LT_LDFLAGS`.
- Hardening/sanitizer knobs: `ASAN_CFLAGS/LDFLAGS`, `PIE_CFLAGS/LDFLAGS`, `HARDENING_CFLAGS/LDFLAGS`.
- Install target path: `plugindir` (from configure), ownership `install_uid/install_gid` (0/0), mode `shlib_mode`.
- Export/symbol map generation:
  - `audit_json.exp` -> `audit_json.map` (ELF version script-like format via `awk`)
  - `audit_json.exp` -> `audit_json.opt` (sed `+e` format).
- Main target: `all: audit_json.la`.
- Analysis targets: `splint`, `cppcheck`, `pvs-studio` via intermediate `.i` and `.plog`.

**Dependencies**
- Links against `libsudo_util` (`$(top_builddir)/lib/util/libsudo_util.la`).
- Uses top-level scripts (`mkdep.pl`, `install-sh`, `mkinstalldirs`).
- Depends on generated `config.h`, `pathnames.h`, and many sudo headers (autodep block).

**Integration role**
Provides the plugin artifact installed under sudo’s plugin directory and ensures symbol export policy is constrained by `audit_json.exp`.

**Risks**
- Install is gated by `shlib_enable=yes`; misconfigured build may silently skip plugin install.
- Generated map/opt behavior depends on platform linker handling in broader build system.
- Static-analysis targets are optional/manual; CI must invoke them explicitly.

**Study notes**
- Compare with sibling plugin Makefiles for portability conventions and linker-export handling patterns.
- `-module -avoid-version -shrext .so` confirms plugin-style DSO, not versioned shared lib.

---

### `sources/base-system/sudo/plugins/audit_json/audit_json.c`

**Purpose**
Implements sudo audit plugin callbacks that emit audit events as JSON into a log file (`sudo_audit.json` by default), including accept/reject/error and process-exit records.

**Important symbols/configuration**
- Global state: `state` struct stores request context (`settings`, `user_info`, argv/envp), UUID, log path/FILE, and acceptance flag.
- Exported plugin descriptor: `sudo_dso_public struct audit_plugin audit_json`.
- Entry points:
  - `audit_json_open` initializes debug, UUID, logfile path/open.
  - `audit_json_accept/reject/error` emit event records.
  - `audit_json_close` emits final status-dependent record and cleans up.
  - `audit_json_show_version` prints plugin version.
- JSON helpers:
  - `add_key_value` parses `key=value` with type inference (`number`, `bool`, else `string`).
  - `add_key_value_object` + `settings_filter` omit non-option settings noise.
  - `add_array`, `add_timestamp`.
- File write path:
  - `audit_write_json` lock file (`sudo_lock_file`), append into top-level JSON object keyed by event name (`accept`, `reject`, `error`, `exit`).

**Dependencies**
- Sudo internal APIs: `sudo_json_*`, `sudo_uuid_*`, `sudo_gettime_real`, `sudo_debug_*`, `sudo_lock_file`, plugin ABI constants/types.
- System APIs: `open/fcntl/fstat/fseeko/fdopen`, `wait` macros (`WIFEXITED`, etc.), `sig2str`, `gmtime_r`, `strftime`.

**Integration role**
Acts as the audit backend in sudo plugin chain, serializing policy/front-end/IO/approval/audit events and final execution outcomes into structured JSON for downstream audit consumption.

**Risks**
- JSON file format is append-in-place with assumption trailing `\n}\n`; corruption/partial writes can break future appends.
- `audit_write_json` TODO notes partial-record recovery is unimplemented.
- `open(..., O_RDWR|O_CREAT|O_NOFOLLOW)` without `O_APPEND`; correctness relies on explicit seek+lock flow.
- Concurrency safety depends on `sudo_lock_file` semantics across processes.
- `state` is static/global; lifecycle assumes single plugin instance process context.
- Accept-event dedupe only filters `SUDO_FRONT_END`; other duplicate scenarios are not addressed.

**Study notes**
- `state.accepted` is set but not read in this file; check whether future hooks or external expectations use it.
- Timestamp includes numeric seconds/ns plus two formatted strings (`iso8601` and `localtime` label, though generated from `gmtime_r`).
- Good target for robustness review: crash-safe append strategy (temp file or structured log-per-line JSON).

---

### `sources/base-system/sudo/plugins/audit_json/audit_json.exp`

**Purpose**
Symbol export list for shared object: only exports `audit_json` symbol.

**Important symbols/configuration**
- Single line: `audit_json`.
- Consumed by Makefile rules to generate linker map/options files.

**Dependencies**
- Used indirectly by linker/libtool through generated `audit_json.map` / `audit_json.opt`.

**Integration role**
Enforces minimal public ABI surface for plugin DSO (entry struct symbol only).

**Risks**
- If plugin entry symbol changes and `.exp` is not updated, load/link failures can occur.

**Study notes**
- Matches plugin descriptor name in `audit_json.c`; this coupling is critical for runtime loading.

