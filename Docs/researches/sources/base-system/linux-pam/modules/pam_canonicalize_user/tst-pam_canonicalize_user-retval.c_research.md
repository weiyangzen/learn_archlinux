# Research: sources/base-system/linux-pam/modules/pam_canonicalize_user/tst-pam_canonicalize_user-retval.c

Source group: `group-003718-feb313476d7e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/linux-pam/modules/pam_canonicalize_user/README.xml`
- **Purpose:** DocBook wrapper that assembles module README content by XIncluding specific sections from `pam_canonicalize_user.8.xml`.
- **Important symbols/config:** Uses `<xi:include>` with `xpointer(id("...")/*)` for `name`, `description`, `options`, `examples`, and `author`.
- **Dependencies:** Depends on stable XML IDs in the manpage file and build-time XInclude/XSLT tooling.
- **Integration role:** Feeds Meson doc pipeline (`README.xml` -> `README.html` -> installed `pam_canonicalize_user.txt`).
- **Risks:** Any refentry ID drift in the manpage breaks include resolution; content is split across files, so edits must keep IDs synchronized.
- **Study notes:** Treat this as generated-doc glue, not authoritative behavior spec; primary semantics live in `pam_canonicalize_user.8.xml` and `.c`.

## FILE: `sources/base-system/linux-pam/modules/pam_canonicalize_user/meson.build`
- **Purpose:** Shared per-module build script template used in each PAM module directory; here `module = "pam_canonicalize_user"`.
- **Important symbols/config:** Builds `shared_module(module, ...)` from `pam_canonicalize_user.c`, links with `--version-script=module.map`, installs into `securedir`.
- **Dependencies:** Core deps for this module are `libpam_internal_dep` and `libpam_dep`; doc toolchain uses `xmllint`, `xsltproc`; tests use `tst_dlopen` and optional retval test source detection.
- **Integration role:** Produces the runtime PAM `.so`, manpage/readme artifacts, and test targets; central junction between source, docs, and install layout.
- **Module-specific nuance:** For `pam_canonicalize_user`, retval test gets `-Wl,--export-dynamic` so test-side `getpwnam[_r]` interposition works.
- **Risks:** File is highly conditional across many modules; accidental global edits can impact unrelated modules. Linker-script and export-dynamic behavior are easy to regress silently.
- **Study notes:** When debugging this module, ignore most condition blocks and focus on the default path plus the `pam_canonicalize_user` test-link special case.

## FILE: `sources/base-system/linux-pam/modules/pam_canonicalize_user/module.map`
- **Purpose:** Linker version script controlling exported symbols of the module shared object.
- **Important symbols/config:** Exports only `pam_sm_authenticate` and `pam_sm_setcred`; all others are local (`local: *;`).
- **Dependencies:** Consumed by Meson link args `-Wl,--version-script=...`.
- **Integration role:** Enforces PAM module ABI surface and hides internal symbols.
- **Risks:** Missing required PAM entrypoints or misnaming exports causes runtime module load/dispatch failures.
- **Study notes:** Keep this aligned with implemented `pam_sm_*` functions in the C file.

## FILE: `sources/base-system/linux-pam/modules/pam_canonicalize_user/pam_canonicalize_user.8.xml`
- **Purpose:** Authoritative manpage for module behavior and operator-facing semantics.
- **Important symbols/config:** Documents no options; module type `auth` only; key return codes include `PAM_IGNORE`, `PAM_USER_UNKNOWN`, `PAM_INCOMPLETE`, `PAM_SYSTEM_ERR`, `PAM_CONV_ERR`, `PAM_ABORT`, `PAM_BUF_ERR`.
- **Dependencies:** References PAM APIs (`pam_get_user`, `pam_get_item`, `pam_set_item`) and libc identity lookup (`getpwnam`).
- **Integration role:** Source for both installed man page and README extraction via `README.xml` XIncludes.
- **Risks:** Return-value wording must stay consistent with implementation details (especially conversation/error mapping).
- **Study notes:** Operationally important point: success path returns `PAM_IGNORE`, so stack control flags determine final auth outcome.

## FILE: `sources/base-system/linux-pam/modules/pam_canonicalize_user/pam_canonicalize_user.c`
- **Purpose:** Implements username canonicalization in PAM auth phase by rewriting `PAM_USER` to canonical `pw_name`.
- **Important symbols/config:**  
  `pam_sm_authenticate`: calls `pam_get_user` -> `pam_modutil_getpwnam` -> optional `pam_set_item(PAM_USER, pw->pw_name)`; logs via `pam_syslog`.  
  `pam_sm_setcred`: always returns `PAM_IGNORE`.
- **Dependencies:** `security/pam_modules.h`, `pam_modutil.h`, `pam_ext.h`; NSS/passwd backend through `pam_modutil_getpwnam`.
- **Integration role:** Intended to run early in `auth` stack so downstream modules evaluate canonicalized usernames.
- **Risks:**  
  `PAM_IGNORE` on success can cause denial if stack has only `required` modules without a success-producing module.  
  Canonicalization depends on system passwd/NSS behavior; unknown user always maps to `PAM_USER_UNKNOWN`.  
  Converts `PAM_CONV_AGAIN` to `PAM_INCOMPLETE`, which callers must handle correctly.
- **Study notes:** The module is intentionally side-effect-only on success (rewrite user, do not grant auth).

## FILE: `sources/base-system/linux-pam/modules/pam_canonicalize_user/tst-pam_canonicalize_user`
- **Purpose:** Minimal loader smoke test script for module shared object.
- **Important symbols/config:** Invokes `../../tests/tst-dlopen .libs/pam_canonicalize_user.so`.
- **Dependencies:** Relies on test helper `tst-dlopen` and legacy `.libs` output layout.
- **Integration role:** Quick runtime-linkability check (module can be `dlopen`’d).
- **Risks:** Path/layout assumptions may be build-system specific; limited behavioral coverage.
- **Study notes:** Complements, but does not replace, retval behavior tests in the C test file.

## FILE: `sources/base-system/linux-pam/modules/pam_canonicalize_user/tst-pam_canonicalize_user-retval.c`
- **Purpose:** Regression test matrix for module return semantics and canonicalization effects in PAM stacks.
- **Important symbols/config:**  
  Overrides `getpwnam_r`/`getpwnam` (via export-dynamic) so `"ROOT"` resolves to uid 0 entry (`"root"`).  
  Uses generated temporary PAM service file `tst-pam_canonicalize_user-retval.service`.  
  Custom conv function `again_conv_func` returns `PAM_CONV_AGAIN`.
- **Dependencies:** PAM app/test APIs (`pam_start_confdir`, `pam_authenticate`, etc.), local built modules (`pam_canonicalize_user`, `pam_permit`, `pam_succeed_if`), libc passwd APIs.
- **Integration role:** Validates documented behavior under realistic stack control scenarios, including downstream module interaction after username rewrite.
- **Risks:**  
  Test behavior depends on root account canonical name `"root"` and PAM control semantics.  
  Symbol interposition may not mirror full NSS edge cases.  
  Temporary service file in cwd can be brittle in constrained test environments.
- **Study notes:** Key learning is control-flow interaction: module success as `PAM_IGNORE` needs companion modules (`pam_permit`/policy modules) to yield overall `PAM_SUCCESS`.

