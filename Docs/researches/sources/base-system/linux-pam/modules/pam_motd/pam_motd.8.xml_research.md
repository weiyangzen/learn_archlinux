# Research: sources/base-system/linux-pam/modules/pam_motd/pam_motd.8.xml

Source group: `group-003739-8c431bbe3090`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/linux-pam/modules/pam_motd/README.xml`
- **Purpose**: DocBook wrapper that assembles module documentation by XIncluding named sections from `pam_motd.8.xml`.
- **Important symbols/config**: `xi:include` + `xpointer(id(...))` pulls `name`, `description`, `options`, `examples`, `author`.
- **Dependencies**: Requires XML IDs in `pam_motd.8.xml` to stay stable; build tools (`xmllint`/`xsltproc`) resolve includes.
- **Integration role**: Input to Meson doc pipeline (`README.xml` -> `README.html` -> installed `pam_motd.txt`).
- **Risks**: If referenced XML IDs change, doc generation breaks or sections go missing.
- **Study notes**: This file is composition-only; authoritative content lives in `pam_motd.8.xml`.

## FILE: `sources/base-system/linux-pam/modules/pam_motd/meson.build`
- **Purpose**: Generic per-module build script used in each PAM module directory; behavior switches by `module = fs.name(...)`.
- **Important symbols/config (pam_motd-specific path)**:
  - Builds shared module `pam_motd.so` from `pam_motd.c`.
  - Links with `libpam_internal_dep`, `libpam_dep`.
  - Applies version script via `module.map`.
  - Generates/installs manpage from `pam_motd.8.xml`.
  - Generates `README.html` from `README.xml`, then installs text doc `pam_motd.txt`.
  - Adds `test('dlopen ' + module, tst_dlopen, args: [pam_module])`.
- **Dependencies**: Meson, DocBook validation/transforms (`xmllint`, `xsltproc`), linker version-script support.
- **Integration role**: Connects source, ABI export policy, docs, and smoke tests into installable PAM artifact.
- **Risks**: Single shared script has many module conditionals; broad edits can regress unrelated modules.
- **Study notes**: For `pam_motd`, most conditional branches are inactive; active path is comparatively minimal.

## FILE: `sources/base-system/linux-pam/modules/pam_motd/module.map`
- **Purpose**: Linker version script controlling exported symbols.
- **Important symbols/config**: Exports only `pam_sm_open_session` and `pam_sm_close_session`; `local: *;` hides everything else.
- **Dependencies**: Used by Meson `-Wl,--version-script=...`.
- **Integration role**: Enforces PAM module ABI surface expected by loader/tests.
- **Risks**: Missing/renamed exports would break runtime module loading.
- **Study notes**: Confirms this module is session-only from an ABI perspective.

## FILE: `sources/base-system/linux-pam/modules/pam_motd/pam_motd.8.xml`
- **Purpose**: Authoritative manpage for runtime behavior and configuration.
- **Important symbols/config**:
  - Options: `motd=...` and `motd_dir=...` (colon-separated lists).
  - Defaults: `/etc/motd:/run/motd:/usr/lib/motd` and `/etc/motd.d:/run/motd.d:/usr/lib/motd.d`.
  - Ordering/override semantics across layered dirs.
  - Message size cap documented as 64KB.
  - Sets `MOTD_SHOWN=pam`.
  - Declares only `session` type and return values (`PAM_ABORT`, `PAM_BUF_ERR`, `PAM_IGNORE`).
- **Dependencies**: DocBook IDs are reused by `README.xml`.
- **Integration role**: User/admin contract for PAM stack usage (`session optional pam_motd.so ...`).
- **Risks**: Potential doc/code drift around exact error return behavior.
- **Study notes**: Includes suppression pattern via symlink to `/dev/null`, matching module behavior.

## FILE: `sources/base-system/linux-pam/modules/pam_motd/pam_motd.c`
- **Purpose**: PAM session module implementation that displays MOTD files/directories after login.
- **Important symbols/config**:
  - Exports: `pam_sm_open_session`, `pam_sm_close_session`.
  - Defaults: `DEFAULT_MOTD`, `DEFAULT_MOTD_D`.
  - `try_to_display_fd()`: reads file (non-empty, <= `0x10000` bytes), prints via `pam_info`.
  - `pam_split_string()`: tokenizes colon-separated option values.
  - `try_to_display_directories_with_overrides()`: scans dirs, filters to regular files/symlinks, sorts lexicographically, applies first-found override by directory order.
  - `drop_privileges()` / regain: reads files as authenticating user.
  - On successful display pass: sets `MOTD_SHOWN=pam`; returns `PAM_IGNORE`.
- **Dependencies**: Linux-PAM APIs (`pam_get_user`, `pam_info`, `pam_putenv`, `pam_modutil_*`), libc/fs APIs (`open`, `scandir`, `lstat`, `qsort`).
- **Integration role**: Runtime behavior used by `session optional pam_motd.so` in PAM service configs.
- **Risks**:
  - `pam_split_string()` counts delimiters with `strchr` but tokenizes with `strtok_r` (which collapses empty fields); malformed values like repeated `:` can leave `NULL` entries and feed invalid paths to later loops.
  - Error signaling is uneven: some setup failures can fall back to `PAM_IGNORE`, while privilege-drop/regain failures return `PAM_SESSION_ERR`.
  - Directory scan/open errors are mostly logged; user-facing behavior may silently skip content.
- **Study notes**: The `/dev/null` silencing mechanism works implicitly: symlink opens, zero-size check suppresses output, and override short-circuit prevents lower-priority duplicate from showing.

## FILE: `sources/base-system/linux-pam/modules/pam_motd/tst-pam_motd`
- **Purpose**: Minimal shell smoke test wrapper.
- **Important symbols/config**: Runs `../../tests/tst-dlopen .libs/pam_motd.so`.
- **Dependencies**: Built module in `.libs`, shared `tst-dlopen` harness.
- **Integration role**: Verifies module is dynamically loadable (basic build/link/ABI sanity).
- **Risks**: Does not validate functional MOTD behavior, privilege handling, or option parsing.
- **Study notes**: Complements Meson `test('dlopen ...')` style checks; coverage is intentionally shallow.

