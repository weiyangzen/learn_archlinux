# Research: sources/base-system/polkit/subprojects/packagecache/mocklibc-1.0-2-wrap.zip

Source group: `group-004344-5d4af902d35f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/polkit/subprojects/packagecache/mocklibc-1.0-2-wrap.zip`

### Purpose
Vendored Meson wrap source archive for `mocklibc` v1.0 used by the `polkit` tree (`subprojects/packagecache`). It builds a preloadable shared library plus helper scripts to mock libc identity/group/netgroup lookups for tests.

### Important symbols / configuration
- Top-level `meson.build`:
  - `project('mocklibc', 'c', version: '1.0', default_options: 'c_std=none', meson_version: '>= 0.36.0')`
  - ABI/version vars: `soversion`, `current`, `revision`, `libversion`.
  - Includes `src` and `bin` subdirs.
- `src/meson.build`:
  - Builds `libmocklibc` shared library from: `grp.c`, `netdb.c`, `netgroup.c`, `pwd.c`.
  - Exposes `libmocklibc_dep = declare_dependency(link_with: libmocklibc)`.
  - Builds debug utility: `mocklibc-debug-netgroup`.
- `bin/meson.build`:
  - Generates `mocklibc` from template with `@libpath@ = libmocklibc.full_path()`.
  - Conditional test registration only if `innetgr` exists.
  - Uses `bash` explicitly due to zip permission-loss workaround.
  - Generates and runs `mocklibc-test` with configured `@bindir@` and `@etcdir@`.
- `bin/mocklibc.in` runtime behavior:
  - Exports `LD_LIBRARY_PATH` with built lib dir (if lib file exists).
  - Executes target command with `LD_PRELOAD="$LIBNAME"`.
- `bin/mocklibc-test.in`:
  - Sets `MOCK_PASSWD`, `MOCK_GROUP`, `MOCK_NETGROUP`.
  - Validates `id` and `innetgr` behavior via assertions.

### Dependencies
- Build: Meson (`>=0.36.0`), C toolchain, `bash`.
- Test/runtime tools: `innetgr` (optional gate for test enablement), `id`, `grep`.
- Platform assumption: ELF/`LD_PRELOAD`-style dynamic linking semantics.

### Integration role
Acts as a pinned cached subproject payload for reproducible offline-ish Meson dependency resolution in `polkit` builds/tests. Its primary role is test isolation by faking NSS-like user/group/netgroup responses without changing host system data.

### Risks
- `LD_PRELOAD` can be blocked/ignored in some execution contexts (setuid binaries, hardened envs), causing silent behavior differences.
- Zip permission stripping required Meson bash workaround; packaging/tooling changes could break script executability expectations.
- Tests depend on host having `innetgr`; otherwise netgroup coverage is skipped.
- Runtime relies on shell-script argument handling (`exec $@` unquoted), which may mis-handle edge-case arguments with spaces/globbing.

### Study notes
- This work item exposes build/test scaffolding and script templates, not the actual C implementations (`grp.c`, `pwd.c`, etc.), so symbol-level libc hook behavior cannot be verified from this file alone.
- `LICENSE.build` is MIT-style text from Meson team for build helper material; script headers cite Apache 2.0 (Google-origin scripts).

