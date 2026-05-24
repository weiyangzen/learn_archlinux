# Research: sources/base-system/linux-pam/modules/pam_listfile/tst-pam_listfile-retval.c

Source group: `group-003734-54912477a341`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/linux-pam/modules/pam_listfile/README.xml`
- Purpose: DocBook wrapper that assembles module docs into one article by including sections from `pam_listfile.8.xml`.
- Important symbols/configuration: Uses XInclude + XPointer IDs (`pam_listfile-name`, `-description`, `-options`, `-examples`, `-author`).
- Dependencies: DocBook/XInclude processing (`xmllint`, `xsltproc`) at build-doc time.
- Integration role: Source for generated `README.html` then installed text doc (`pam_listfile.txt`) via `meson.build`.
- Risks: If referenced IDs in `pam_listfile.8.xml` change or are removed, doc build fails or sections disappear.
- Study notes: This file is composition-only; semantic content lives in `pam_listfile.8.xml`.

### FILE: `sources/base-system/linux-pam/modules/pam_listfile/meson.build`
- Purpose: Shared per-module Meson recipe used in each module directory; builds PAM shared module, manpages, README text, optional helpers/config files, and tests.
- Important symbols/configuration:
  - `module = fs.name(meson.current_source_dir())` drives conditional behavior.
  - For this directory (`pam_listfile`), effective module source is `pam_listfile.c`; version script is `module.map`.
  - Exports docs from `README.xml` and `pam_listfile.8.xml`.
  - Defines test `dlopen pam_listfile` and conditionally builds `tst-pam_listfile-retval` if source exists.
- Dependencies:
  - Core: `libpam_internal_dep`, `libpam_dep`.
  - Build tools: `xmllint`, `xsltproc`, stylesheet variables/targets.
- Integration role: Central glue from source/docs/tests to installable `pam_listfile.so` + man/doc artifacts.
- Risks:
  - This is a large cross-module template; edits can unintentionally affect many modules.
  - Documentation generation is strict (schema validation), so malformed XML blocks packaging.
- Study notes: Many `if module == ...` branches do not apply to `pam_listfile`; focus on generic paths and test/doc pipeline for this module.

### FILE: `sources/base-system/linux-pam/modules/pam_listfile/module.map`
- Purpose: Linker version script controlling symbol visibility for the shared PAM module.
- Important symbols/configuration: Exposes only PAM service entry points (`pam_sm_authenticate`, `pam_sm_setcred`, `pam_sm_acct_mgmt`, `pam_sm_chauthtok`, `pam_sm_open_session`, `pam_sm_close_session`); `local: *;` hides everything else.
- Dependencies: GNU ld-compatible `--version-script`.
- Integration role: Enforces minimal ABI surface expected by PAM loader.
- Risks: Missing exported hook would break module loading for that PAM stack type.
- Study notes: Export set matches implementations in `pam_listfile.c`.

### FILE: `sources/base-system/linux-pam/modules/pam_listfile/pam_listfile.8.xml`
- Purpose: Canonical manpage content for `pam_listfile` behavior, options, return values, and examples.
- Important symbols/configuration:
  - Options: `item=`, `sense=`, `file=`, `onerr=`, optional `apply=`, `quiet`.
  - Supported items include `tty|user|rhost|ruser|group|shell`.
  - Module types: all four (`auth`, `account`, `password`, `session`).
  - Return values documented: `PAM_SUCCESS`, `PAM_AUTH_ERR`, `PAM_SERVICE_ERR`, `PAM_BUF_ERR`, `PAM_IGNORE`.
- Dependencies: Built via DocBook toolchain; consumed by both manpage and README include flow.
- Integration role: User/admin-facing contract for module configuration.
- Risks:
  - `sense=allow|deny` is easy to misread; examples highlight counterintuitive outcomes.
  - `onerr=succeed` can create fail-open policy.
- Study notes: Practical examples (`/etc/ftpusers`, `/etc/loginusers`) map directly to production PAM policy patterns.

### FILE: `sources/base-system/linux-pam/modules/pam_listfile/pam_listfile.c`
- Purpose: Implements policy check against line-based list files for all PAM stack types except credentials.
- Important symbols/configuration:
  - Core function: `pam_listfile(...)`.
  - Extended item flags: `EI_GROUP`, `EI_SHELL`.
  - `apply=` state machine: `APPLY_TYPE_*`.
  - Entry points: all `pam_sm_*` call `pam_listfile`, except `pam_sm_setcred` always returns `PAM_SUCCESS`.
  - Option parsing via `pam_str_skip_prefix`; logging via `pam_syslog`.
- Dependencies:
  - PAM APIs: `pam_get_item`, `pam_get_user`, module entrypoint ABI.
  - PAM utils: `pam_modutil_user_in_group_nam_nam`, `pam_modutil_getpwnam`.
  - libc/syscalls: `lstat`, `fopen`, `getline`, `strcspn`, `strcmp`.
- Integration role: Runtime policy gate module loaded by PAM service configs (`pam.d`).
- Risks:
  - `onerr=succeed` is fail-open by design.
  - TOCTOU window: `lstat()` then `fopen()` on same path.
  - File safety check only rejects world-writable/non-regular files; ownership/group-write hardening is not enforced here.
  - Non-sensical `apply=` combinations are downgraded to warning + ignored restriction.
  - Missing item values (`PAM_RHOST`, `PAM_TTY`, etc.) can invert outcome based on `sense`.
- Study notes:
  - TTY normalization strips `/dev/` on both runtime item and file lines.
  - `item=group` checks membership of current user in each listed group name (not literal string match).
  - Decision rule at end: success when `(sense=deny and not found)` or `(sense=allow and found)`.

### FILE: `sources/base-system/linux-pam/modules/pam_listfile/tst-pam_listfile`
- Purpose: Minimal loader test shell script that calls shared `tst-dlopen` helper on `.libs/pam_listfile.so`.
- Important symbols/configuration: Relative invocation `../../tests/tst-dlopen .libs/pam_listfile.so`.
- Dependencies: Shell, test helper script/binary, libtool-style `.libs` layout.
- Integration role: Legacy/simple smoke test for loadability.
- Risks: Path/layout assumptions can break outside expected build tree layout.
- Study notes: Meson also defines its own `dlopen` test path, so this may be historical compatibility.

### FILE: `sources/base-system/linux-pam/modules/pam_listfile/tst-pam_listfile-retval.c`
- Purpose: Exhaustive behavioral regression test for `pam_listfile` return codes across parsing errors, option ordering, apply semantics, list matching, and config parsing edge cases.
- Important symbols/configuration:
  - Defines `MODULE_NAME`, `TEST_NAME`, temp files `tst-pam_listfile-retval.service` and `.list`.
  - Uses `pam_start_confdir` with generated service definitions to drive all module types.
  - Asserts expected mapping across `pam_authenticate`, `pam_setcred`, `pam_acct_mgmt`, `pam_chauthtok`, `pam_open_session`, `pam_close_session`.
- Dependencies:
  - PAM app API (`pam_appl.h`), local `test_assert.h`.
  - libc user/group lookup (`getpwuid`, `getgrgid`), file I/O.
- Integration role: High-value safety net validating module contract and subtle parser/return-code behavior.
- Risks:
  - Test expectations encode current semantics tightly; behavior changes can require broad expectation updates.
  - Relies on environment having valid effective uid/gid account/group resolution.
- Study notes:
  - Demonstrates option-order sensitivity: unknown option before/after `onerr=succeed` yields different outcomes.
  - Confirms `PAM_IGNORE` from `apply=` non-applicability becomes `PAM_PERM_DENIED` under `required` control in stack evaluation.
  - Includes stress parsing case (continuations, comments, embedded NUL, very long lines) to validate PAM config parser robustness.

