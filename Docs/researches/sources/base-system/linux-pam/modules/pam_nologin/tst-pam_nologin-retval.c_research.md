# Research: sources/base-system/linux-pam/modules/pam_nologin/tst-pam_nologin-retval.c

Source group: `group-003741-de9efb4d2aaa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/linux-pam/modules/pam_nologin/README.xml`
- **Purpose**: DocBook wrapper that assembles module README content by XIncluding sections from `pam_nologin.8.xml`.
- **Important symbols/config**: Pulls specific IDs: `pam_nologin-name`, `-description`, `-options`, `-examples`, `-note`, `-author`.
- **Dependencies**: Requires DocBook/XInclude-capable toolchain (validated/rendered in Meson via `xmllint`/`xsltproc`).
- **Integration role**: Keeps README and manpage content synchronized from one source (`pam_nologin.8.xml`).
- **Risks**: If XML IDs in the manpage change, README generation breaks or silently drops sections.
- **Study notes**: This file is composition-only; behavioral truth is in `pam_nologin.8.xml` + `pam_nologin.c`.

### `sources/base-system/linux-pam/modules/pam_nologin/meson.build`
- **Purpose**: Shared per-module build script; for this directory (`module == "pam_nologin"`), builds `.so`, man/readme docs, install targets, and tests.
- **Important symbols/config**:
  - `module = fs.name(meson.current_source_dir())` drives all naming.
  - Default source list: `pam_module_src = [module + '.c']` ⇒ `pam_nologin.c`.
  - Symbol export control: `module.map` via `-Wl,--version-script=...`.
  - Docs: validates `*.xml` with `xmllint`, renders manpages/README via `xsltproc`, emits `pam_nologin.txt`.
  - Tests: generic `dlopen` test + optional `tst-pam_nologin-retval` if source exists.
- **Dependencies**: For `pam_nologin`, core deps are `libpam_internal_dep` and `libpam_dep`; many conditionals are for other modules.
- **Integration role**: Central glue connecting source, ABI map, docs pipeline, installation layout, and CI tests.
- **Risks**: Script complexity is high because it is multi-module; refactors can accidentally affect unrelated modules. Doc build failures block full module build.
- **Study notes**: Distinguish module-specific paths from generic conditionals to avoid over-attributing behavior to `pam_nologin`.

### `sources/base-system/linux-pam/modules/pam_nologin/module.map`
- **Purpose**: ELF version script limiting exported symbols from the shared module.
- **Important symbols/config**: Exports only `pam_sm_acct_mgmt`, `pam_sm_authenticate`, `pam_sm_setcred`; hides all others (`local: *;`).
- **Dependencies**: Consumed by linker through Meson `link_args`.
- **Integration role**: Enforces PAM module ABI surface and prevents accidental symbol leakage.
- **Risks**: Missing required PAM entrypoints would make module unusable for corresponding management groups.
- **Study notes**: Matches code-manpage claim that module provides `auth` and `account`; `setcred` is also implemented/exported.

### `sources/base-system/linux-pam/modules/pam_nologin/pam_nologin.8.xml`
- **Purpose**: Authoritative module documentation (man 8), also source for README assembly.
- **Important symbols/config**:
  - Options: `file=/path/nologin`, `successok`.
  - Default checked files: `/var/run/nologin`, fallback `/etc/nologin`.
  - Declared module types: `auth`, `account`.
  - Return values documented: `PAM_AUTH_ERR`, `PAM_BUF_ERR`, `PAM_IGNORE`, `PAM_SUCCESS`, `PAM_USER_UNKNOWN`.
  - Notes warn `successok` can weaken stack semantics with `sufficient` modules.
- **Dependencies**: DocBook consumers (`xsltproc`, man build pipeline).
- **Integration role**: Defines operational/stacking expectations for PAM integrators.
- **Risks**: Misconfiguration risk is explicitly documented (`successok` behavior in mixed control flags).
- **Study notes**: Compare docs with tests: stack-level outcomes (e.g., `PAM_IGNORE` becoming `PAM_PERM_DENIED`) are validated in `tst-pam_nologin-retval.c`.

### `sources/base-system/linux-pam/modules/pam_nologin/pam_nologin.c`
- **Purpose**: PAM module implementation that blocks non-root login when a nologin marker file exists.
- **Important symbols/config**:
  - Paths: `DEFAULT_NOLOGIN_PATH` (`/var/run/nologin`), `COMPAT_NOLOGIN_PATH` (`/etc/nologin`).
  - `struct opt_s`: `retval_when_nofile` (default `PAM_IGNORE`), `nologin_file`.
  - `parse_args`: handles `successok` and `file=...`; logs unknown options.
  - `perform_check` flow:
    1. Resolve user via `pam_get_user`.
    2. Open chosen nologin file (or defaults).
    3. If file exists: root (`uid==0`) allowed; non-root gets `PAM_AUTH_ERR`; unknown user gets `PAM_USER_UNKNOWN`.
    4. Reads and displays file content via `pam_prompt`.
    5. Handles directory/oversized/OOM/read failures as system/buffer errors.
  - PAM entrypoints: `pam_sm_authenticate`, `pam_sm_setcred`, `pam_sm_acct_mgmt`.
- **Dependencies**: PAM APIs (`pam_modules`, `pam_modutil`, `pam_ext`), libc/syscalls (`open`, `fstat`, `passwd` DB).
- **Integration role**: Gatekeeper module intended early in PAM stacks to enforce maintenance lockout semantics.
- **Risks**:
  - `successok` changes no-file return to `PAM_SUCCESS`, potentially altering control-flow in insecure ways.
  - If nologin file is a directory or unreadable, may return `PAM_SYSTEM_ERR`.
  - User-lookup failures produce `PAM_USER_UNKNOWN`, which stack policy must handle correctly.
- **Study notes**: `pam_sm_setcred` does not perform file checks; it only returns configured no-file result, which explains test outcomes.

### `sources/base-system/linux-pam/modules/pam_nologin/tst-pam_nologin`
- **Purpose**: Shell smoke test to verify module is loadable.
- **Important symbols/config**: Runs `../../tests/tst-dlopen .libs/pam_nologin.so`.
- **Dependencies**: Built shared object in `.libs`, shared test helper script.
- **Integration role**: Fast sanity check for dynamic loader/ABI validity.
- **Risks**: Only tests loadability, not behavior.
- **Study notes**: Complemented by the C retval test for semantic coverage.

### `sources/base-system/linux-pam/modules/pam_nologin/tst-pam_nologin-retval.c`
- **Purpose**: Behavioral test matrix for module return values under different PAM stacks and runtime contexts.
- **Important symbols/config**:
  - Generates temporary PAM service config (`tst-pam_nologin-retval.service`) in cwd.
  - Uses `pam_start_confdir` and exercises `auth`, `setcred`, `acct_mgmt` (and confirms unsupported groups return `PAM_MODULE_UNKNOWN`).
  - Scenarios:
    - Missing nologin file with default (`PAM_IGNORE`) and stack implications.
    - `successok` mapping to `PAM_SUCCESS`.
    - Unknown user (`user_name = ""`) yielding `PAM_USER_UNKNOWN`.
    - Root-user path (`uid==0`) success even when file exists.
    - Directory as file path causing `PAM_SYSTEM_ERR`.
    - Non-root existing user yielding `PAM_AUTH_ERR`.
- **Dependencies**: PAM test harness (`test_assert.h`, `pam_appl.h`), runtime passwd database, module under test, optional `pam_permit`.
- **Integration role**: Guards documented semantics and, importantly, stack-level outcomes after PAM control flag processing.
- **Risks**:
  - Environment-sensitive branches (`uid==0` / `uid!=0`) can reduce scenario coverage depending on executor privileges.
  - Assumes writable cwd for service-file generation.
- **Study notes**: Useful for understanding difference between raw module return and final API return after PAM stack evaluation (`required` + `ignore` behavior).

