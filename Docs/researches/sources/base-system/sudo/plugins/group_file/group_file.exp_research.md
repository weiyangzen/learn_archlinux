# Research: sources/base-system/sudo/plugins/group_file/group_file.exp

Source group: `group-008314-7f5fa8dc3274`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/sudo/plugins/group_file/Makefile.in`
- **Purpose:** Autoconf-generated build/install recipe for the `group_file` sudo group plugin shared object (`group_file.la` / `.so`).
- **Important symbols/config:** `OBJS=group_file.lo getgrent.lo`, `LT_LIBS` links against `libsudo_util.la`, `plugindir` install target, `shlib_exp`/`shlib_map`/`shlib_opt` control exported symbols, hardening knobs (`ASAN_*`, `PIE_*`, `HARDENING_*`).
- **Dependencies:** Libtool toolchain, top-level sudo build artifacts/config (`config.h`, `libsudo_util`), helper scripts (`mkdep.pl`, `install-sh`, `mkinstalldirs`), static-analysis tools (`cppcheck`, `splint`, `pvs-studio`).
- **Integration role:** Produces a loadable sudoers group plugin module and installs it under sudo plugin directory; export list is derived from `group_file.exp` so only intended entrypoint(s) are visible.
- **Risks:** Build behavior depends heavily on configure substitutions; mismatched `plugindir` or `shlib_enable` can silently skip usable install. Static-analysis targets exist but are opt-in and may not run in CI by default.
- **Study notes:** Pay attention to generated dependency footer and `.exp -> .map/.opt` flow; those are key for symbol visibility and platform linker behavior.

### `sources/base-system/sudo/plugins/group_file/getgrent.c`
- **Purpose:** Local replacement for libc `getgrent`-style APIs, reading group entries from a configurable group file (default `/etc/group`).
- **Important symbols/config:** Globals `grf`, `grfile`, `gr_stayopen`; APIs `mysetgrfile`, `mysetgroupent`, `mygetgrent`, `mygetgrnam`, `mygetgrgid`; parser limit `GRMEM_MAX=200`.
- **Dependencies:** Standard C/POSIX I/O/parsing (`fopen`, `fgets`, `strtok_r`, `fcntl`), `<grp.h>` struct layout, sudo utility conversion `sudo_strtoid`.
- **Integration role:** Backend data source used by the plugin query path to resolve group names and members without relying on NSS/libc group iteration.
- **Risks:** Static buffers and global state make it non-thread-safe/reentrant. Long lines can be truncated by `LINE_MAX`, potentially skipping malformed/oversized entries. Member list is capped at 200 names.
- **Study notes:** Parsing is tolerant by skipping bad lines (`goto next_entry`), and file descriptor is marked `FD_CLOEXEC` for safer process exec behavior.

### `sources/base-system/sudo/plugins/group_file/group_file.c`
- **Purpose:** Implements sudoers group plugin entrypoints that check user membership using an external group-format file.
- **Important symbols/config:** Exported `group_plugin` struct with `GROUP_API_VERSION`, callbacks `sample_init`, `sample_cleanup`, `sample_query`; uses `sudo_printf_t` for logging.
- **Dependencies:** Sudo plugin ABI (`sudo_plugin.h`), custom group-file reader functions from `getgrent.c`, filesystem checks via `stat`.
- **Integration role:** Loaded by sudo as a group provider; `init` validates API major version and group-file safety, then query compares `user` against `gr_mem` case-insensitively.
- **Risks:** Security check only enforces non-group/non-other writable mode; ownership/other policy checks are not present here. Query ignores `pwd` parameter and only checks explicit member list (no primary GID or nested group logic).
- **Study notes:** `mysetgroupent(1)` keeps file open for repeated lookups, favoring performance over isolation; cleanup closes handle via `myendgrent`.

### `sources/base-system/sudo/plugins/group_file/group_file.exp`
- **Purpose:** Export symbol list for shared object visibility control.
- **Important symbols/config:** Single exported symbol: `group_plugin`.
- **Dependencies:** Consumed by Makefile rules generating linker map/option files.
- **Integration role:** Ensures plugin exposes the ABI entrypoint sudo expects while hiding internal helper symbols.
- **Risks:** Missing/renamed symbol here would break dynamic loading (`dlsym("group_plugin")`).
- **Study notes:** Keep synchronized with actual exported variable name in `group_file.c`.

### `sources/base-system/sudo/plugins/group_file/plugin_test.c`
- **Purpose:** Standalone test driver for sudoers group plugins via `dlopen`/`dlsym`.
- **Important symbols/config:** `group_plugin_load/unload/query`, `plugin_printf`, CLI `-p "plugin.so plugin_args..."`, default plugin path `group_file.so`.
- **Dependencies:** Dynamic loader API (`dlopen`, `dlsym`, `dlclose`), sudo plugin ABI structs/version macros, libc account lookup (`getpwnam`).
- **Integration role:** Developer validation tool to exercise plugin init/query/cleanup outside full sudo runtime.
- **Risks:** Argument splitting is whitespace-based and mutates input string; no quoting/escaping semantics. Failure paths after `dlsym` mismatch do not always unload handle immediately. Passes `pwd` from `getpwnam` but plugin may ignore it.
- **Study notes:** Good reference for required plugin contract: symbol name, major-version check, and callback signatures expected by callers.

