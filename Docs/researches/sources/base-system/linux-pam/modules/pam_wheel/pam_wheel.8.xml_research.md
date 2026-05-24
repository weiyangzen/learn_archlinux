# Research: sources/base-system/linux-pam/modules/pam_wheel/pam_wheel.8.xml

Source group: `group-003761-13e2ebe770ea`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/linux-pam/modules/pam_wheel/README.xml`
- **Purpose**: DocBook wrapper that assembles module documentation for `pam_wheel` by including selected sections from `pam_wheel.8.xml`.
- **Important symbols/config**: Uses XInclude with stable `xml:id` targets (`pam_wheel-name`, `-description`, `-options`, `-examples`, `-author`).
- **Dependencies**: Requires DocBook/XInclude processing (`xsltproc`/`xmllint` pipeline configured in Meson).
- **Integration role**: Feeds the build step that generates `README.html` and then `pam_wheel.txt` installable docs.
- **Risks**: Tight coupling to IDs in `pam_wheel.8.xml`; renaming IDs breaks doc generation.
- **Study notes**: This file is mostly composition glue, not source-of-truth content.

### FILE: `sources/base-system/linux-pam/modules/pam_wheel/meson.build`
- **Purpose**: Shared per-module build script used in each module directory; for `pam_wheel`, it builds the PAM shared module, manpage, README text, and tests.
- **Important symbols/config**:
  - `module = fs.name(meson.current_source_dir())` → resolves to `pam_wheel` here.
  - Core build path: `pam_module_src = [module + '.c']`, `pam_module_map = 'module.map'`, `shared_module(...)`.
  - Symbol versioning via linker arg `-Wl,--version-script=.../module.map`.
  - Man/doc pipeline via `xmllint` + `xsltproc`; README converted HTML→txt via `browser` helper.
- **Dependencies**:
  - Base deps: `libpam_internal_dep`, `libpam_dep`.
  - For `pam_wheel`, no special-case extra deps appear active (module-specific conditionals mostly target other modules).
- **Integration role**:
  - Produces installed module in `securedir`.
  - Installs man page(s) and module txt docs.
  - Registers tests: generic `dlopen` test and optional retval tests if source exists.
- **Risks**:
  - Highly conditional script: edits can unintentionally affect many PAM modules.
  - Toolchain/doc tooling (`xmllint`, `xsltproc`, stylesheet params) is a build-time fragility point.
- **Study notes**: Treat this as a template-like cross-module build spec; analyze `if module == 'pam_wheel'` effective path when debugging.

### FILE: `sources/base-system/linux-pam/modules/pam_wheel/module.map`
- **Purpose**: Linker version script controlling exported symbols from `pam_wheel.so`.
- **Important symbols/config**:
  - Global exports: `pam_sm_acct_mgmt`, `pam_sm_authenticate`, `pam_sm_setcred`.
  - `local: *;` hides all other symbols.
- **Dependencies**: Consumed by linker through Meson `link_args` and `link_depends`.
- **Integration role**: Enforces PAM module ABI surface and reduces symbol leakage/collision risk.
- **Risks**: Missing required PAM entry points here would break module loading behavior.
- **Study notes**: Quick ABI checklist file when entry-point changes are made.

### FILE: `sources/base-system/linux-pam/modules/pam_wheel/pam_wheel.8.xml`
- **Purpose**: Canonical manpage source defining behavior, options, return values, and usage example.
- **Important symbols/config**:
  - Options documented: `debug`, `deny`, `group=name`, `root_only`, `trust`, `use_uid`.
  - Module types: `auth` and `account`.
  - Example stack shows typical `su` usage with `pam_rootok`, `pam_wheel`, `pam_unix`.
- **Dependencies**: DocBook toolchain for rendering; referenced by `README.xml`.
- **Integration role**: User/admin contract for runtime semantics and PAM stack configuration.
- **Risks**:
  - Semantic combinations (`deny` + `trust`, `root_only`) are subtle and easy to misconfigure.
  - Docs mention fallback to GID 0 group if `wheel` missing, which may surprise admins.
- **Study notes**: Read alongside `perform_check()` to verify option interaction and return-code mapping.

### FILE: `sources/base-system/linux-pam/modules/pam_wheel/pam_wheel.c`
- **Purpose**: Implements PAM wheel-group authorization logic for auth/account phases.
- **Important symbols/config**:
  - Flags from `_pam_parse`: `PAM_DEBUG_ARG`, `PAM_USE_UID_ARG`, `PAM_TRUST_ARG`, `PAM_DENY_ARG`, `PAM_ROOT_ONLY_ARG`.
  - Core decision function: `perform_check(...)`.
  - PAM entry points: `pam_sm_authenticate`, `pam_sm_acct_mgmt`, `pam_sm_setcred`.
- **Dependencies**:
  - PAM APIs: `pam_get_user`, `pam_get_item`, `pam_strerror`, `pam_syslog`.
  - PAM modutil helpers: user/group lookup, login lookup, group membership by uid/gid.
  - System identity DB (`passwd`/`group`) via libc/NSS-backed calls through modutil.
- **Integration role**:
  - Acts as policy gate in PAM stacks (commonly `su`); return values influence stack control flow (`PAM_SUCCESS`, `PAM_IGNORE`, deny/error codes).
  - Honors module arguments passed from `pam.d` configuration.
- **Risks**:
  - `trust` can permit passwordless root transitions when stack control flags make this module sufficient.
  - Default fallback to GID 0 group broadens trust boundary if `wheel` group naming differs.
  - Identity source ambiguity (`use_uid` vs login session / `PAM_RUSER`) can produce unexpected actor resolution in atypical session contexts.
  - Return semantics are intentionally nuanced (`PAM_IGNORE` in multiple branches), making stack-order correctness critical.
- **Study notes**:
  - Build a truth table for (`deny`, `trust`, membership) to avoid misreading behavior.
  - Validate how caller identity is resolved in your target service (`su`, `sudo`-like wrappers, remote sessions).

### FILE: `sources/base-system/linux-pam/modules/pam_wheel/tst-pam_wheel`
- **Purpose**: Minimal shell test wrapper to verify module loadability.
- **Important symbols/config**: Calls `../../tests/tst-dlopen .libs/pam_wheel.so`.
- **Dependencies**: Relies on shared test helper `tst-dlopen` and libtool build output path `.libs/`.
- **Integration role**: Smoke test for successful build/link/export correctness.
- **Risks**: Only checks `dlopen`; does not validate runtime authorization semantics.
- **Study notes**: Useful early failure signal for ABI/linker issues; insufficient for policy logic regression coverage.

