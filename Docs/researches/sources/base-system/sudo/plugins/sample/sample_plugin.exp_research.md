# Research: sources/base-system/sudo/plugins/sample/sample_plugin.exp

Source group: `group-008318-fa2dfef5b907`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/sudo/plugins/sample/Makefile.in`
- **Purpose**: Autoconf-generated build/install recipe for the sample sudo plugin shared object (`sample_plugin.la` -> `.so`).
- **Important symbols/config**:
  - Toolchain/config placeholders: `@CC@`, `@CPPFLAGS@`, `@LDFLAGS@`, `@plugindir@`, etc.
  - Security/build flags are threaded through compile/link: `ASAN_*`, `PIE_*`, `HARDENING_*`.
  - Shared-export helpers: `sample_plugin.exp` -> generated `sample_plugin.map` / `sample_plugin.opt`.
  - Main target links `sample_plugin.la` against `libsudo_util.la`.
- **Dependencies**:
  - Sudo top-level scripts/tools (`mkdep.pl`, `install-sh`, `mkinstalldirs`, `config.status`).
  - Libtool and sudo util library.
  - Optional analyzers: `splint`, `cppcheck`, `pvs-studio`.
- **Integration role**:
  - Produces installable plugin module into `$(plugindir)` via libtool.
  - `install-plugin` is gated by `shlib_enable=yes`.
- **Risks**:
  - If `shlib_enable` is off, install target silently skips plugin install.
  - Root-owned install defaults (`install_uid/gid=0`) require privileged install path correctness.
  - Analyzer targets may drift from CI if top-level options differ.
- **Study notes**:
  - Good reference for how sudo plugins are packaged as modules (`-module -avoid-version -shrext .so`).
  - Export list is intentionally minimal and driven from `.exp`.

### FILE: `sources/base-system/sudo/plugins/sample/README`
- **Purpose**: Operator instructions for enabling the sample policy plugin manually.
- **Important symbols/config**:
  - `sudo.conf` policy line switch:
    - Disable: `Plugin sudoers_policy sudoers.so`
    - Enable: `Plugin sample_policy sample_plugin.so`
  - Explicit note: only one policy plugin may be defined.
- **Dependencies**:
  - Installed `sample_plugin.so` in sudo plugin path.
  - `/etc/sudo.conf` presence and correctness.
- **Integration role**:
  - Documents runtime wiring after build/install; this plugin is not enabled by default.
- **Risks**:
  - Mis-editing `/etc/sudo.conf` can break sudo access; README correctly warns to keep a root recovery shell.
- **Study notes**:
  - Useful for understanding plugin activation flow separate from build flow.

### FILE: `sources/base-system/sudo/plugins/sample/sample_plugin.c`
- **Purpose**: Demonstration sudo plugin implementing both:
  - Policy plugin (`sample_policy`)
  - I/O logging plugin (`sample_io`)
- **Important symbols/config**:
  - Exported plugin entry points:
    - `sudo_dso_public struct policy_plugin sample_policy`
    - `sudo_dso_public struct io_plugin sample_io`
  - Global state/callbacks: `plugin_state`, `sudo_conv`, `sudo_log`, `runas_uid`, `runas_gid`, `use_sudoedit`.
  - Key functions:
    - Policy lifecycle: `policy_open`, `policy_check`, `policy_list`, `policy_version`, `policy_close`
    - I/O lifecycle: `io_open`, `io_log_input`, `io_log_output`, `io_close`, `io_version`
    - Helpers: `find_in_path`, `check_passwd`, `build_command_info`, `find_editor`
- **Dependencies**:
  - Sudo plugin API (`sudo_plugin.h`) and util helpers (`sudo_util.h`, `sudo_new_key_val`, `initprogname`).
  - System account/group resolution (`getpwnam`, `getgrnam`), filesystem/process APIs.
  - Path constants from `pathnames.h` (`_PATH_DEFPATH`, `_PATH_VI`).
- **Integration role**:
  - `policy_open` validates API major version and consumes sudo `settings[]`.
  - `policy_check` authorizes command, resolves command/editor path, and returns `command_info` + argv/env outputs for sudo execution.
  - `io_*` hooks log input/output to per-PID files under `/var/tmp`.
- **Risks**:
  - Deliberately insecure auth: hardcoded password `"test"`; no credential caching.
  - Trusts user-controlled `PATH`/`EDITOR` for root-bound execution behavior.
  - `EDITOR` parsing is simplistic (whitespace split only; no shell quoting semantics).
  - I/O logs are created `0644` in `/var/tmp` (potential sensitive-output exposure).
  - Error handling gaps: limited checks on conversation result and `fdopen` failures.
  - `build_command_info()` appears to over-increment `i` after some `asprintf` calls, creating NULL holes that may truncate consumed key/value list early.
  - Content filter in `io_log_output` detects `"honk!"` only within single buffer chunks.
- **Study notes**:
  - Good map of sudo plugin contracts: return conventions (`true/false`, `-1`, `-2`) and ownership model for out-params.
  - Demonstrates dual policy+I/O plugin in one shared object.

### FILE: `sources/base-system/sudo/plugins/sample/sample_plugin.exp`
- **Purpose**: Symbol export allowlist for shared object.
- **Important symbols/config**:
  - Exports only:
    - `sample_policy`
    - `sample_io`
- **Dependencies**:
  - Consumed by `Makefile.in` to generate linker export controls (`sample_plugin.map` / `sample_plugin.opt`).
- **Integration role**:
  - Ensures plugin exposes only required sudo entry symbols.
- **Risks**:
  - Missing/renamed symbol here would break plugin loading at runtime.
- **Study notes**:
  - Minimal export surface is intentional and aligns with plugin ABI cleanliness.

