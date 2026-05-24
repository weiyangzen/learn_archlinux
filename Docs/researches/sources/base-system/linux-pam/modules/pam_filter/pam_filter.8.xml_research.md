# Research: sources/base-system/linux-pam/modules/pam_filter/pam_filter.8.xml

Source group: `group-003726-71c91591d768`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/linux-pam/modules/pam_filter/README.xml`
- **Purpose**: DocBook wrapper that builds a module README by XIncluding selected sections from `pam_filter.8.xml`.
- **Important symbols/config**: Uses `xi:include` with `xpointer(id(...))` for `name`, `description`, `options`, `examples`, and `author`.
- **Dependencies**: Depends on DocBook/XInclude processing in build tooling (`xsltproc`, `xmllint` as seen in `meson.build`).
- **Integration role**: Source for generated `README.html` then converted into installable module text documentation.
- **Risks**: Tight coupling to XML IDs in `pam_filter.8.xml`; ID drift breaks README generation.
- **Study notes**: This file is intentionally skeletal; real content lives in the manpage XML.

### FILE: `sources/base-system/linux-pam/modules/pam_filter/meson.build`
- **Purpose**: Per-module Meson recipe template used across Linux-PAM modules; in this directory it builds `pam_filter` artifacts.
- **Important symbols/config**: 
  - `module = fs.name(meson.current_source_dir())` drives conditional logic.
  - Builds shared module with version script `module.map`.
  - Generates manpages and README-derived text docs from XML.
  - For `pam_filter`: installs `pam_filter.h` and descends into `upperLOWER` (`subdir('upperLOWER')`).
  - Adds `dlopen` smoke test and optional `tst-<module>-retval` test harness if source exists.
- **Dependencies**: Core PAM internal/shared deps (`libpam_internal_dep`, `libpam_dep`), XML toolchain (`xmllint`, `xsltproc`), and many conditional deps for other modules.
- **Integration role**: Central build/install/test contract for module binary, docs, headers, and helper assets.
- **Risks**: Highly branchy shared logic; regressions in common flow can impact many modules. XML/toolchain failures break docs/man install even if C build succeeds.
- **Study notes**: For `pam_filter` specifically, only a small subset of branches applies; ignore unrelated module conditionals during focused debugging.

### FILE: `sources/base-system/linux-pam/modules/pam_filter/module.map`
- **Purpose**: Linker version script controlling symbol exports for `pam_filter.so`.
- **Important symbols/config**: Exports only PAM service entry points (`pam_sm_*` for auth/account/password/session) and marks all others `local`.
- **Dependencies**: Consumed by linker via `-Wl,--version-script=...` in `meson.build`.
- **Integration role**: Enforces stable/limited ABI surface expected by PAM loader.
- **Risks**: Missing/extra exported symbols can cause module load/runtime failures or unintended ABI leakage.
- **Study notes**: Export list matches implemented functions in `pam_filter.c`.

### FILE: `sources/base-system/linux-pam/modules/pam_filter/pam_filter.8.xml`
- **Purpose**: Authoritative manpage for `pam_filter` behavior, options, timing semantics, and usage.
- **Important symbols/config**:
  - Options: `debug`, `new_term`, `non_term`, `run1|run2`, `filter ...`.
  - Explicit timing mapping of `run1/run2` to PAM phases/functions.
  - States all module types are provided and documents return values (`PAM_SUCCESS`, `PAM_ABORT`).
- **Dependencies**: DocBook toolchain; references PAM API manpages (`pam`, `pam_authenticate`, `pam_setcred`, etc.).
- **Integration role**: User/operator contract for configuring module lines in PAM stacks.
- **Risks**: Operational risk is explicit: filter executes with application privileges, can be hard for user to kill, and is suitable mainly for tty/stdin-stdout apps.
- **Study notes**: Example uses `session required pam_filter.so run1 .../upperLOWER`, aligning with bundled sample filter subdir.

### FILE: `sources/base-system/linux-pam/modules/pam_filter/pam_filter.c`
- **Purpose**: Implementation of PAM filter module that interposes a filter process between user I/O and application I/O.
- **Important symbols/config**:
  - Control flags: `FILTER_DEBUG`, `FILTER_RUN1`, `FILTER_RUN2`, `NEW_TERM`, `NON_TERM`.
  - Key functions: `process_args`, `set_filter`, `set_the_terminal`, `need_a_filter`, and six `pam_sm_*` entry points.
  - `process_args` builds env for filter: `ARGS=...`, `SERVICE=...`, `USER=...`, `TYPE=...`.
  - `set_filter` enforces absolute filter path, uses PTY (`/dev/ptmx`) for terminal case or `socketpair` for non-terminal, forks app-side child and filter child, wires FDs via `dup2`, then parent waits and exits.
- **Dependencies**: PAM APIs (`pam_get_item`, `pam_set_item`, `pam_get_user`), libc/UNIX process + tty APIs (`fork`, `setsid`, `grantpt`, `unlockpt`, `ptsname`, `termios`, `wait`, `execle`), `pam_filter.h` FD contracts.
- **Integration role**: Runtime core that decides whether to run filter based on PAM phase (`run1/run2`) and module type.
- **Risks**:
  - Very invasive process model: parent process calls `exit(status)` after orchestration.
  - Raw terminal mode transitions are fragile; failure paths can affect UX/session behavior.
  - Filter runs with caller privileges; security depends on trusted filter binary and absolute path requirement.
  - Sensitive-token clearing is partial (`PAM_AUTHTOK`, `PAM_OLDAUTHTOK`) and comments acknowledge residual process-memory risk.
- **Study notes**: `pam_sm_acct_mgmt` passes `"setcred"` as `TYPE` string (likely intentional legacy quirk or possible naming inconsistency worth verification against behavior expectations).

### FILE: `sources/base-system/linux-pam/modules/pam_filter/pam_filter.h`
- **Purpose**: Public interface header for filter helper programs, defining FD protocol between filter and application stream.
- **Important symbols/config**:
  - `APPIN_FILENO=3`, `APPOUT_FILENO=4`, `APPERR_FILENO=5`, `APPTOP_FILE=6`.
  - Comments define directionality: filter reads/writes stdio with user, and uses APP* FDs to communicate with app side.
- **Dependencies**: Included by module C and expected by external filter implementations.
- **Integration role**: Contract boundary that lets separate filter executables interoperate correctly.
- **Risks**: Hard-coded FD numbers are ABI-like; changing them breaks external/custom filters.
- **Study notes**: Header warns consumers to use macros, not literals.

### FILE: `sources/base-system/linux-pam/modules/pam_filter/tst-pam_filter`
- **Purpose**: Minimal shell smoke test that attempts to `dlopen` built `pam_filter.so`.
- **Important symbols/config**: Calls shared test helper `../../tests/tst-dlopen .libs/pam_filter.so`.
- **Dependencies**: Relies on test helper script/binary and `.libs` layout (likely non-Meson/libtool-oriented pathing).
- **Integration role**: Quick loadability check; complements Meson `test('dlopen ' + module, ...)`.
- **Risks**: Path/layout assumptions may be build-system-specific and brittle outside expected test environment.
- **Study notes**: Keep in mind there are two testing pathways in tree (this script and Meson tests); failures may be harness-specific rather than module-specific.

