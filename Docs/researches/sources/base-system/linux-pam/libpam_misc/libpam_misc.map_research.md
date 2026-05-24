# Research: sources/base-system/linux-pam/libpam_misc/libpam_misc.map

Source group: `group-003707-6da5bbbb42c4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/linux-pam/libpam_misc/help_env.c`
- **Purpose**: Utility helpers for PAM environment lifecycle in `libpam_misc`: dropping copied env arrays, bulk pasting env vars into a PAM handle, and `setenv`-style wrapper behavior.
- **Important symbols**:
  - `pam_misc_drop_env(char **dump)`: securely wipes each string via `pam_overwrite_string`, frees each entry and the array, returns `NULL` for call-site convenience.
  - `pam_misc_paste_env(pam_handle_t *pamh, const char * const *user_env)`: iterates `NAME=VALUE` entries and calls `pam_putenv`.
  - `pam_misc_setenv(...)`: optional readonly mode (`pam_getenv` precheck), formats `name=value` with `pam_asprintf`, pushes via `pam_putenv`, then wipes/frees temp buffer.
- **Dependencies**: PAM app APIs (`pam_putenv`, `pam_getenv`, `pam_strerror`), linux-pam internals (`pam_overwrite_string`, `_pam_drop`, `pam_asprintf`), debug macro `D`.
- **Integration role**: Exposed misc API layer for PAM-aware applications/modules that want safer env handling without reimplementing memory hygiene.
- **Risks/edge cases**:
  - `pam_misc_drop_env` assumes non-`NULL` `dump`; null input would dereference.
  - `pam_misc_paste_env` stops at first `pam_putenv` failure (partial apply state possible).
  - `readonly` check in `pam_misc_setenv` is race-prone if shared handle is modified concurrently.
- **Study notes**: Security-conscious zeroization patterns are explicit and consistent; this file is mostly adapter logic around core PAM env primitives.

### `sources/base-system/linux-pam/libpam_misc/libpam_misc.map`
- **Purpose**: ELF version script controlling exported ABI from `libpam_misc`.
- **Important symbols/configuration**:
  - Version node: `LIBPAM_MISC_1.0`.
  - Explicit exports include `misc_conv`, timeout globals (`pam_misc_conv_warn_time`, etc.), binary prompt hooks, and env helpers (`pam_misc_paste_env`, `pam_misc_drop_env`, `pam_misc_setenv`).
  - `local: *;` hides all other symbols.
- **Dependencies**: Consumed by linker via `--version-script`.
- **Integration role**: Defines stable public surface and prevents accidental symbol leakage.
- **Risks**: Any export change is ABI-sensitive; removing/renaming entries breaks consumers at link/load time.
- **Study notes**: Matches symbols implemented in `help_env.c` and `misc_conv.c`, confirming intended public API.

### `sources/base-system/linux-pam/libpam_misc/meson.build`
- **Purpose**: Build definition for shared library `pam_misc`.
- **Important symbols/configuration**:
  - Sources: `help_env.c`, `misc_conv.c`.
  - Shared lib version: `0.82.1`.
  - Linker version script wiring: `libpam_misc.map` via `-Wl,--version-script=...`.
  - Declares `libpam_misc_dep` for internal Meson consumers.
  - Generates pkg-config metadata with `pkgconfig.generate(...)`.
- **Dependencies**:
  - Include dirs: local `include`, plus `libpamc_inc`.
  - Link deps: `libpam_internal_dep`, `libpam_dep`.
- **Integration role**: Central assembly point connecting source, ABI map, install, and downstream dependency metadata.
- **Risks**:
  - Tight coupling to GNU-style linker option for version scripts (portability concern on non-GNU linkers/toolchains).
  - Library `version` and project version can diverge; requires release discipline.
- **Study notes**: ABI governance is reinforced both in source map and build flags.

### `sources/base-system/linux-pam/libpam_misc/misc_conv.c`
- **Purpose**: Generic text/binary PAM conversation function implementation (`misc_conv`) plus timeout and binary-prompt extension hooks.
- **Important symbols/configuration**:
  - Globals configurable by applications: `pam_misc_conv_warn_time`, `pam_misc_conv_die_time`, warn/die lines, `pam_misc_conv_died`.
  - Binary prompt hooks: `pam_binary_handler_fn` and `pam_binary_handler_free`.
  - Input path: `read_string()` handles echo on/off, terminal mode changes, alarm-based timeout, and secure buffer wiping.
  - Main entry: `misc_conv(...)` processes `pam_message` styles including `PAM_PROMPT_ECHO_*`, `PAM_TEXT_INFO`, `PAM_ERROR_MSG`, `PAM_BINARY_PROMPT`.
- **Dependencies**:
  - POSIX runtime: `termios`, `sigaction/alarm`, `read`, `isatty`, `time`.
  - PAM headers/APIs and linux-pam helper macros (`PAM_BP_*`, overwrite helpers, i18n `_()/N_()`).
- **Integration role**: Default reusable conversation backend for CLI PAM-aware applications; bridges PAM prompts to terminal I/O and optional app-defined binary handling.
- **Risks/edge cases**:
  - Uses global mutable state for timeout config and died flag; not thread-safe across concurrent conversations.
  - Signal/alarm-based timeout logic can interact poorly with host application signal handling expectations.
  - Prints prompts/messages directly to stdio/stderr, limiting UI abstraction and potentially leaking prompt timing context.
  - Partial Solaris compatibility note: pointer interpretation for multi-prompt `msgm` differs from some Solaris implementations.
- **Study notes**: Strong cleanup discipline on failure paths (overwrite/free responses). Binary prompt support is extension-oriented but depends on caller-provided handler correctness.

### `sources/base-system/linux-pam/libpam_misc/pam_misc.pc.in`
- **Purpose**: Template for installed `pam_misc.pc` pkg-config file.
- **Important symbols/configuration**:
  - Exposes include path via `Cflags: -I${includedir}`.
  - Exposes linker flags via `Libs: -L${libdir} -lpam_misc`.
  - Substituted vars: `@prefix@`, `@libdir@`, `@pkgconfig_includedir@`, `@VERSION@`.
- **Dependencies**: Filled by build/install system variable substitution.
- **Integration role**: Enables external projects to discover and link `libpam_misc` consistently.
- **Risks**:
  - If `includedir` substitution is misconfigured, consumers may compile against wrong headers.
  - No explicit transitive libs in `Libs`; assumes direct `-lpam_misc` is sufficient for consumer link model.
- **Study notes**: Simple metadata surface, aligned with Meson `pkgconfig.generate` intent.

