# Research: sources/base-system/linux-pam/modules/pam_stress/pam_stress.8.xml

Source group: `group-003751-5e8491364db9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/linux-pam/modules/pam_stress/README.xml`
- **Purpose:** Minimal DocBook article wrapper that assembles module README content by XIncluding selected sections from `pam_stress.8.xml`.
- **Important symbols/config:** Uses `xi:include` with `xpointer(id(...))` for `pam_stress-name`, `pam_stress-description`, and `pam_stress-options`.
- **Dependencies:** Relies on valid XML IDs in `pam_stress.8.xml` and build tooling (`xmllint`/`xsltproc`) defined in Meson.
- **Integration role:** Keeps README output synchronized with man-page source, avoiding duplicated prose.
- **Risks/study notes:** If referenced IDs change or are removed, README generation will fail or become incomplete.

## FILE: `sources/base-system/linux-pam/modules/pam_stress/meson.build`
- **Purpose:** Generic per-module Meson recipe used in each PAM module directory to build shared module, docs/manpages, optional helpers/config, and tests.
- **Important symbols/config (for `pam_stress` path):**
  - `module = fs.name(meson.current_source_dir())` resolves to `pam_stress`.
  - `pam_module_src` defaults to `pam_stress.c`.
  - `pam_module_deps` defaults to `[libpam_internal_dep, libpam_dep]`.
  - Links with `module.map` via `-Wl,--version-script=...`.
  - Generates `pam_stress.8` and `pam_stress.txt` from XML.
  - Always adds test `dlopen pam_stress`.
- **Dependencies:** Meson, PAM internal/public libs, XML/doc toolchain (`xmllint`, `xsltproc`), linker version-script support.
- **Integration role:** Standardizes module build/install/test behavior across Linux-PAM modules while allowing module-specific branches.
- **Risks/study notes:** File contains many conditional branches for other modules; for `pam_stress` most are inactive, so understanding effective config requires evaluating `module == 'pam_stress'` only.

## FILE: `sources/base-system/linux-pam/modules/pam_stress/module.map`
- **Purpose:** ELF symbol version script controlling exports of the shared PAM module.
- **Important symbols/config:** Exposes only PAM service entry points:
  - `pam_sm_authenticate`, `pam_sm_setcred`, `pam_sm_acct_mgmt`, `pam_sm_open_session`, `pam_sm_close_session`, `pam_sm_chauthtok`
  - `local: *;` hides everything else.
- **Dependencies:** GNU/compatible linker support for `--version-script`.
- **Integration role:** Enforces PAM ABI surface and prevents accidental symbol leakage.
- **Risks/study notes:** Missing any required `pam_sm_*` export would break runtime dispatch by PAM.

## FILE: `sources/base-system/linux-pam/modules/pam_stress/pam_stress.8.xml`
- **Purpose:** Canonical DocBook man page for module behavior, options, return values, examples, and notes.
- **Important symbols/config:** Documents option flags used in code: `debug`, `no_warn`, `use_first_pass`, `try_first_pass`, `rootok`, `expired`, `fail_1`, `fail_2`, `prelim`, `required`; notes `stress_new_pwd` PAM data key.
- **Dependencies:** DocBook schema; consumed by man/README generation in Meson.
- **Integration role:** Operator-facing contract for how to configure and test `pam_stress.so` in PAM stacks.
- **Risks/study notes:** Explicitly warns `debug` logs passwords to syslog; this is intentional for stress testing but high-risk outside isolated environments.

## FILE: `sources/base-system/linux-pam/modules/pam_stress/pam_stress.c`
- **Purpose:** Implements a synthetic/stress PAM module that simulates success/failure paths across auth/account/password/session flows.
- **Important symbols/config:**
  - Bitmask controls: `PAM_ST_*` flags parsed by `_pam_parse`.
  - Logging helper `_pam_report` emits call context when `debug` enabled.
  - Conversation path: `converse()` + `stress_get_password()` obtains tokens from prior PAM item or prompt.
  - PAM entry points: `pam_sm_authenticate`, `pam_sm_setcred`, `pam_sm_acct_mgmt`, `pam_sm_open_session`, `pam_sm_close_session`, `pam_sm_chauthtok`.
  - Data passing: `pam_set_data(..., "stress_new_pwd", "yes", wipe_up)` used to coordinate expired-password flow.
- **Dependencies:** PAM module API (`pam_modules.h`, `pam_ext.h`), PAM items/data APIs, syslog, libc/string/memory helpers, `pam_inline.h` helpers (`pam_asprintf`, `pam_drop_response`, etc.).
- **Integration role:** Test/demonstration module for PAM stack behavior, especially conversation handling and controlled failure codes.
- **Risks/study notes:**
  - `debug` path logs plaintext passwords (`PAM_AUTHTOK`) to syslog.
  - Module intentionally returns failure codes under flag controls; unsafe for production authentication paths.
  - Handles sensitive memory with overwrite/free, but stores tokens in PAM items by design.
  - `required`+`rootok` logic gates old-password prompt based on `getuid()==0`.

## FILE: `sources/base-system/linux-pam/modules/pam_stress/tst-pam_stress`
- **Purpose:** Simple shell test wrapper invoking shared `tst-dlopen` logic against `.libs/pam_stress.so`.
- **Important symbols/config:** `../../tests/tst-dlopen .libs/pam_stress.so`.
- **Dependencies:** POSIX shell, built module in `.libs`, shared test helper script.
- **Integration role:** Quick runtime-load sanity check complementing Meson `test('dlopen ...')`.
- **Risks/study notes:** Path is layout-sensitive (`.libs` and relative traversal), so it may fail if run outside expected build tree.

