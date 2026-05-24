# Research: sources/base-system/linux-pam/modules/pam_loginuid/pam_loginuid.8.xml

Source group: `group-003736-fc81d081e009`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/linux-pam/modules/pam_loginuid/README.xml`
- **Purpose**: Minimal DocBook wrapper that assembles module documentation by XIncluding sections from `pam_loginuid.8.xml`.
- **Important symbols/config**: Uses XInclude + `xpointer(id(...))` to pull `name`, `description`, `examples`, and `author`.
- **Dependencies**: DocBook toolchain (`xmllint`, `xsltproc`) and valid IDs in `pam_loginuid.8.xml`.
- **Integration role**: Source for generated `README.html` and installed text docs in build pipeline.
- **Risks**: Any ID rename/removal in `pam_loginuid.8.xml` breaks inclusion at build/doc generation time.
- **Study notes**: This file is intentionally thin; substantive content lives in the manpage XML.

## `sources/base-system/linux-pam/modules/pam_loginuid/meson.build`
- **Purpose**: Generic per-module build script used across many PAM module dirs; behavior keyed by `module = fs.name(...)`.
- **Important symbols/config (for `pam_loginuid`)**:
  - Adds `libaudit` dependency when `module == 'pam_loginuid'`.
  - Builds shared module with `module.map` version script.
  - Generates/installs manpages and README-derived docs.
  - Registers module load test (`tst-dlopen`).
- **Dependencies**:
  - Core: `libpam_internal_dep`, `libpam_dep`, Meson, toolchain.
  - Docs: `xmllint`, `xsltproc`, stylesheets/helpers.
  - `pam_loginuid`-specific: `libaudit`.
- **Integration role**: Central hook connecting source, symbol exports, docs, install paths, and tests.
- **Risks**:
  - Conditional-heavy script can hide module-specific behavior.
  - Missing doc tools or `libaudit` can fail or alter build behavior.
- **Study notes**: Most branches are irrelevant to `pam_loginuid`; focus on module-name-guarded clauses plus shared targets.

## `sources/base-system/linux-pam/modules/pam_loginuid/module.map`
- **Purpose**: Linker version script controlling exported symbols from `pam_loginuid.so`.
- **Important symbols/config**:
  - Exports only `pam_sm_acct_mgmt`, `pam_sm_open_session`, `pam_sm_close_session`.
  - Marks all other symbols `local`.
- **Dependencies**: Used by Meson `link_args` (`--version-script`).
- **Integration role**: Enforces stable/limited module ABI surface for PAM loader.
- **Risks**: Export mismatch with implemented entry points causes runtime load/dispatch issues.
- **Study notes**: Export set aligns with code’s explicit PAM hooks.

## `sources/base-system/linux-pam/modules/pam_loginuid/pam_loginuid.8.xml`
- **Purpose**: Canonical module manpage content (behavior, options, return codes, usage).
- **Important symbols/config**:
  - Option: `require_auditd`.
  - Declares module type as session-oriented.
  - Return values documented: `PAM_SUCCESS`, `PAM_IGNORE`, `PAM_SESSION_ERR`.
  - Guidance: use at login entry points; avoid `su`/`sudo`.
- **Dependencies**: DocBook schema/tooling; references PAM/audit manpages.
- **Integration role**: Feeds generated `pam_loginuid.8`, README snippets, and operator guidance.
- **Risks**: Drift between docs and C behavior (especially around namespace/audit edge cases).
- **Study notes**: Mentions namespace-related `PAM_IGNORE`, matching implementation intent.

## `sources/base-system/linux-pam/modules/pam_loginuid/pam_loginuid.c`
- **Purpose**: PAM module implementation that sets process `loginuid` and optionally enforces running `auditd`.
- **Important symbols/config**:
  - `set_loginuid(...)`: writes `/proc/self/loginuid`; handles namespace/ENOENT with `PAM_IGNORE`.
  - `check_auditd(...)` (under `HAVE_LIBAUDIT`): checks audit daemon status.
  - `_pam_loginuid(...)`: shared core for PAM hooks; parses `require_auditd`.
  - PAM exports: `pam_sm_acct_mgmt`, `pam_sm_open_session`, `pam_sm_close_session`.
- **Dependencies**:
  - PAM APIs: `pam_get_user`, `pam_modutil_getpwnam`, logging/modutil I/O.
  - Procfs: `/proc/self/loginuid`, `/proc/self/uid_map`.
  - Optional audit library (`libaudit`) and netlink status path.
- **Integration role**: Session/account-stage enforcement for audit attribution in login entry services.
- **Risks**:
  - In user namespaces, failures are often downgraded to `PAM_IGNORE`, potentially reducing enforcement.
  - `require_auditd` is meaningful only when built with `HAVE_LIBAUDIT`; otherwise option is effectively inert.
  - Audit check tolerates several kernel/audit socket errors as success, prioritizing login availability.
- **Study notes**:
  - Account hook exists mainly for consumers like vsftpd that skip session stack.
  - Return propagation preserves `PAM_IGNORE` semantics unless hard failures occur.

## `sources/base-system/linux-pam/modules/pam_loginuid/tst-pam_loginuid`
- **Purpose**: Shell test wrapper to verify module can be dynamically loaded.
- **Important symbols/config**: Calls shared test helper `../../tests/tst-dlopen .libs/pam_loginuid.so`.
- **Dependencies**: Built module in `.libs`, common test script.
- **Integration role**: Basic smoke test in module test strategy.
- **Risks**: Only validates loadability, not functional behavior (`loginuid` write or `require_auditd` logic).
- **Study notes**: Good candidate area for deeper behavior tests if regressions are a concern.

