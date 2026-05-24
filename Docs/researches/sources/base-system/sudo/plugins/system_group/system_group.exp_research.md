# Research: sources/base-system/sudo/plugins/system_group/system_group.exp

Source group: `group-008382-20c7355b7fb1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/sudo/plugins/system_group/Makefile.in`

**Purpose**
Build/install recipe template (autoconf `@...@` substitutions) for the `system_group` sudo group plugin shared module.

**Important symbols/config**
- Build target: `all: system_group.la`
- Objects: `OBJS = system_group.lo`
- Export control inputs:
  - `shlib_exp = system_group.exp`
  - generated: `system_group.map` (ELF-style version script content via `awk`), `system_group.opt` (prefixed export list via `sed`)
- Security/build hardening flags wired in:
  - `ASAN_*`, `PIE_*`, `HARDENING_*`
- Install path: `plugindir = @plugindir@`
- Install gate: plugin install only when `shlib_enable == yes`

**Dependencies**
- Internal libtool archive: `$(top_builddir)/lib/util/libsudo_util.la`
- Toolchain and build infra: `libtool`, `config.status`, top-level scripts (`mkdep.pl`, `install-sh`, `mkinstalldirs`)
- Source dependency list ties `system_group.c` to sudo headers and generated `config.h`.

**Integration role**
- Produces loadable plugin `.so` (`-module -avoid-version -shrext .so`) for sudo plugin directory.
- Supports static analysis flows (`splint`, `cppcheck`, `pvs-studio`) used by repo quality tooling.

**Risks**
- Export-list generation is text-driven from `.exp`; mismatch can break runtime symbol visibility.
- Plugin installation is conditional; misconfigured `shlib_enable` can silently skip deployment.
- Hardening/sanitizer flags depend on configure-time correctness across platforms.

**Study notes**
- `depend` regenerates Makefile deps through `mkdep.pl` + `config.status`, showing classic sudo autoconf pipeline.
- `uninstall` also cleans optional backup suffix artifacts via `INSTALL_BACKUP`.

---

## `sources/base-system/sudo/plugins/system_group/system_group.c`

**Purpose**
Implements a sudoers group plugin that resolves group membership via system group database lookups by group name (and optional `#gid` syntax), restoring legacy behavior for environments where gid-based paths are problematic.

**Important symbols/config**
- Plugin entrypoint struct:
  - `sudo_dso_public struct sudoers_group_plugin group_plugin = { ... }`
- Core callbacks:
  - `sysgroup_init(version, plugin_printf, argv)`
  - `sysgroup_cleanup()`
  - `sysgroup_query(user, group, pwd)`
- Dynamic symbol hooks (optional reuse of sudo’s cached lookups):
  - `sudo_getgrnam`, `sudo_getgrgid`, `sudo_gr_delref` via `sudo_dso_findsym`
- State:
  - function pointers `sysgroup_getgrnam/getgrgid/gr_delref`
  - `need_setent` controls `setgrent()/endgrent()` lifecycle

**Dependencies**
- libc/NSS group APIs: `getgrnam`, `getgrgid`, `setgrent`, `endgrent`
- sudo plugin/runtime headers: `sudo_plugin.h`, `sudo_dso.h`, `sudo_util.h`, compat headers
- Conversion helper: `sudo_strtoid` for parsing `#gid`

**Integration role**
- Loaded by sudo as a `sudoers_group_plugin`.
- Shares sudo’s group cache if host process exports `sudo_getgr*`; otherwise falls back to direct system calls.
- Membership check is username match against `grp->gr_mem` with case-insensitive `strcasecmp`.

**Risks**
- `pwd` parameter is unused; logic relies only on group entry member list.
- Primary-group-only membership may be missed if not present in `gr_mem` data.
- Case-insensitive comparison may differ from strict account-name semantics on some systems.
- Global function pointers/state imply no explicit thread-safety guarantees in this file.

**Study notes**
- Version gate is strict on API major (`GROUP_API_VERSION_MAJOR`), with explicit error logging on mismatch.
- `sysgroup_gr_delref` is used defensively when available, avoiding cache/ref leaks with shared sudo internals.

---

## `sources/base-system/sudo/plugins/system_group/system_group.exp`

**Purpose**
Declares exported symbol list for the plugin shared object.

**Important symbols/config**
- Single export: `group_plugin`

**Dependencies**
- Consumed by `Makefile.in` to generate `system_group.map`/`system_group.opt`.

**Integration role**
- Ensures loader-visible ABI surface is minimal and explicit (plugin entry symbol only).

**Risks**
- If symbol name drifts from C definition, plugin may build but fail to load correctly.

**Study notes**
- Minimal `.exp` aligns with plugin pattern: one canonical exported entrypoint struct.

