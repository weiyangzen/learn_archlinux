# Research: sources/base-system/linux-pam/modules/pam_ftp/pam_ftp.8.xml

Source group: `group-003728-3e4e9067b9d6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/linux-pam/modules/pam_ftp/README.xml`
- **Purpose**: DocBook article wrapper that assembles module documentation by XIncluding sections from `pam_ftp.8.xml`.
- **Important symbols/config**: Uses XInclude pointers for `pam_ftp-name`, `-description`, `-options`, `-examples`, `-author`.
- **Dependencies**: DocBook/XInclude toolchain (`xmllint`, `xsltproc`) during build.
- **Integration role**: Source for generated `README.html` and installed module text doc (via Meson conversion pipeline).
- **Risks**: If IDs in `pam_ftp.8.xml` change, README assembly breaks silently at doc-generation time.
- **Study notes**: This file contains almost no standalone content; actual semantics live in the manpage XML.

## FILE: `sources/base-system/linux-pam/modules/pam_ftp/meson.build`
- **Purpose**: Generic per-module build script used in each PAM module directory; here it builds `pam_ftp.so`, docs, and tests.
- **Important symbols/config**:
  - `module = fs.name(meson.current_source_dir())` drives per-module branching.
  - Default module build path uses `pam_module_src = [module + '.c']` and deps `[libpam_internal_dep, libpam_dep]`.
  - Linker export control via `module.map` (`-Wl,--version-script=...`).
  - Man/README generation pipeline validates XML then transforms with XSLT.
- **Dependencies**:
  - For `pam_ftp` specifically: no extra branch deps; baseline PAM libs only.
  - Doc tooling: `prog_xmllint`, `prog_xsltproc`, stylesheets, `browser`/`redir_exe`.
  - Test harness: `tst_dlopen`.
- **Integration role**: Central integration point connecting code (`pam_ftp.c`), ABI map (`module.map`), docs (`*.xml`), and smoke tests.
- **Risks**:
  - Shared generic file is high blast-radius; changes affect many PAM modules.
  - Export map mismatch can break runtime symbol loading.
  - Doc build is strict (`check: true`), so malformed XML blocks build.
- **Study notes**: Most `if module == ...` blocks are irrelevant to `pam_ftp`; only default paths and doc/test blocks apply here.

## FILE: `sources/base-system/linux-pam/modules/pam_ftp/module.map`
- **Purpose**: Defines exported symbols for shared object ABI surface.
- **Important symbols/config**:
  - `global`: `pam_sm_authenticate`, `pam_sm_setcred`.
  - `local: *;` hides everything else.
- **Dependencies**: Consumed by linker through Meson `--version-script`.
- **Integration role**: Enforces PAM module plugin contract and minimizes symbol leakage.
- **Risks**: Missing required PAM entrypoints here would produce load/runtime failures.
- **Study notes**: Matches module type claim (“auth only” behavior plus setcred stub).

## FILE: `sources/base-system/linux-pam/modules/pam_ftp/pam_ftp.8.xml`
- **Purpose**: Canonical manpage content for `pam_ftp` behavior, options, return values, and example PAM stack.
- **Important symbols/config**:
  - Options documented: `debug`, `ignore`, and custom anonymous-user list (`users=` in synopsis, `ftp=` in options text).
  - States only `auth` module type is provided.
  - Example stack uses `pam_ftp.so` as `sufficient`, then `pam_unix.so`, then `pam_listfile.so`.
- **Dependencies**: Referenced by `README.xml` via XInclude and transformed into man/doc outputs by Meson.
- **Integration role**: User/operator-facing contract for configuring module in PAM service files.
- **Risks**:
  - Internal inconsistency: synopsis uses `users=...` while option prose says `ftp=...`; likely documentation drift.
  - Explicit warning says module is spoofable/unsafe; operational risk if used beyond legacy anonymous FTP scenarios.
- **Study notes**: Treat this as policy/intent source; verify against `pam_ftp.c` for real option parsing.

## FILE: `sources/base-system/linux-pam/modules/pam_ftp/pam_ftp.c`
- **Purpose**: Implements PAM auth behavior that grants anonymous FTP-style access for selected usernames and captures email-like password metadata.
- **Important symbols/config**:
  - Flags: `PAM_DEBUG_ARG`, `PAM_IGNORE_EMAIL`, `PAM_NO_ANON` (last appears unused in parsing path).
  - `_pam_parse(...)`: parses `debug`, `ignore`, and `users=...`; unknown options syslog error.
  - `lookup(...)`: matches entered username against custom comma list or default `{ftp, anonymous}`; rewrites PAM user to first list/default `ftp`.
  - `pam_sm_authenticate(...)`:
    - Gets username with `pam_get_user`.
    - If anonymous match: sets `PAM_USER`, prompts guest password, optionally splits at `@` into `PAM_RUSER`/`PAM_RHOST`, returns `PAM_SUCCESS`.
    - If non-anon: prompts for password, stores `PAM_AUTHTOK`, returns `PAM_AUTH_ERR` so later modules can authenticate.
  - `pam_sm_setcred(...)` returns `PAM_IGNORE`.
- **Dependencies**:
  - PAM APIs: `pam_get_user`, `pam_set_item`, `pam_prompt`, `pam_syslog`, item constants.
  - Internal helpers/macros: `_pam_drop`, `pam_overwrite_string`, `pam_str_skip_prefix`.
  - Standard C libs for string/token handling.
- **Integration role**: Front-of-stack auth module that can short-circuit success for anonymous logins and pass captured credentials to subsequent modules otherwise.
- **Risks**:
  - Security model is intentionally weak/spoofable (documented and evident: no real email validation).
  - Option-name drift vs docs (`users=` parsed in code; docs partly say `ftp=`).
  - `PAM_NO_ANON` and `BLOCK_PASSWORD` appear unused; potential dead code/confusing maintenance signals.
  - Uses `strtok_r`-based parsing on user input; malformed input may yield `NULL` `PAM_RHOST`/`PAM_RUSER` entries.
- **Study notes**: Key behavior is “success for anonymous names, fail-with-authtok otherwise”; this is designed for PAM stack composition, not standalone secure auth.

## FILE: `sources/base-system/linux-pam/modules/pam_ftp/tst-pam_ftp`
- **Purpose**: Minimal shell smoke test wrapper.
- **Important symbols/config**: Runs `../../tests/tst-dlopen .libs/pam_ftp.so`.
- **Dependencies**: Relies on shared `tst-dlopen` helper and libtool-style `.libs` output path.
- **Integration role**: Confirms module shared object can be dynamically loaded.
- **Risks**: Only tests loadability; no behavioral/auth logic coverage.
- **Study notes**: Complements Meson `test('dlopen ' + module, ...)`; useful as legacy/manual harness.

