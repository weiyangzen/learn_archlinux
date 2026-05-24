# Research: sources/base-system/linux-pam/modules/pam_debug/tst-pam_debug-retval.c

Source group: `group-003719-09b0ff71f8d0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/linux-pam/modules/pam_debug/README.xml`
- **Purpose**: DocBook wrapper that assembles module README content by XIncluding selected sections from `pam_debug.8.xml`.
- **Important symbols/configuration**: Uses `xi:include` + `xpointer(id(...))` for `name`, `description`, `options`, `examples`, `author`.
- **Dependencies**: Requires `pam_debug.8.xml` IDs to stay stable; depends on XInclude-aware XML tooling in build.
- **Integration role**: Input to Meson doc pipeline (`README.xml -> README.html -> pam_debug.txt`).
- **Risks**: Fragile to section ID renames/removals in `pam_debug.8.xml`; README build can fail even if code compiles.
- **Study notes**: This file is composition-only; authoritative text lives in the manpage XML.

## FILE: `sources/base-system/linux-pam/modules/pam_debug/meson.build`
- **Purpose**: Generic per-module build script used in each PAM module directory; here it resolves to `module = pam_debug`.
- **Important symbols/configuration**:
  - Builds shared module from `pam_debug.c`.
  - Links with `libpam_internal_dep`, `libpam_dep`.
  - Applies symbol version script via `module.map` and `-Wl,--version-script=...`.
  - Generates manpage/doc artifacts from XML (`xmllint`, `xsltproc`).
  - Installs converted module doc as `docdir/modules/pam_debug.txt`.
  - Registers tests: mandatory `dlopen` test, optional retval test if `tst-pam_debug-retval.c` exists (it does).
- **Dependencies**: PAM internal/public libs, DocBook toolchain, linker version-script support, shared test helpers (`tst_dlopen`, `chdir_meson_build_subdir`).
- **Integration role**: Central glue connecting code, docs, install layout, and tests for the module.
- **Risks**: Shared script has many module-conditional branches; maintenance complexity can hide regressions. Doc/toolchain failures may block full build.
- **Study notes**: Most conditionals are irrelevant to `pam_debug`; focus on baseline module flow + docs/tests targets.

## FILE: `sources/base-system/linux-pam/modules/pam_debug/module.map`
- **Purpose**: Export-control map for the shared PAM module.
- **Important symbols/configuration**: Exports only PAM entrypoints:
  `pam_sm_authenticate`, `pam_sm_setcred`, `pam_sm_acct_mgmt`, `pam_sm_chauthtok`, `pam_sm_open_session`, `pam_sm_close_session`; `local: *;` hides everything else.
- **Dependencies**: Linker version-script support; symbol names must match implementations in `pam_debug.c`.
- **Integration role**: Enforces stable/minimal ABI surface expected by PAM loader.
- **Risks**: Missing/renamed exported symbol breaks runtime loading for corresponding PAM stack phase.
- **Study notes**: Good place to verify module type coverage quickly.

## FILE: `sources/base-system/linux-pam/modules/pam_debug/pam_debug.8.xml`
- **Purpose**: Canonical manual for `pam_debug` behavior and options.
- **Important symbols/configuration**:
  - Documents per-phase arguments: `auth=`, `cred=`, `acct=`, `prechauthtok=`, `chauthtok=`, `open_session=`, `close_session=`.
  - Enumerates accepted PAM return-token strings (mapped by code).
  - States default behavior is `PAM_SUCCESS` when not overridden.
  - Provides stack-control examples demonstrating control-flag interactions.
- **Dependencies**: Cross-references PAM APIs/manpages; reused by `README.xml` via IDs.
- **Integration role**: User/operator contract for configuring deterministic return paths in PAM stack debugging.
- **Risks**: Doc-code drift risk if token list or argument parsing changes in code. `cmdsynopsis` includes duplicated `auth=` entry (likely doc typo/no runtime effect).
- **Study notes**: Read alongside `parse_args()` in C source to confirm option-to-return-code mapping semantics.

## FILE: `sources/base-system/linux-pam/modules/pam_debug/pam_debug.c`
- **Purpose**: Implements a test/debug PAM module that returns configured status codes per PAM hook.
- **Important symbols/configuration**:
  - `parse_args(...)`: scans argv for `<event>=<token>`, maps token via `_pam_token_returns` table (`pam_tokens.h`), returns matching PAM code index.
  - Hook implementations: `pam_sm_authenticate`, `pam_sm_setcred`, `pam_sm_acct_mgmt`, `pam_sm_chauthtok`, `pam_sm_open_session`, `pam_sm_close_session`.
  - `pam_sm_chauthtok` switches key by `PAM_PRELIM_CHECK` (`prechauthtok` vs `chauthtok`).
  - `state()` emits selected option through `pam_info`.
- **Dependencies**: PAM module API headers, PAM token table from internal libpam include path.
- **Integration role**: Synthetic module for validating PAM stack control flow and return handling.
- **Risks**:
  - Unknown token or missing arg silently falls back to prior/default value (`PAM_SUCCESS`), which can mask config mistakes.
  - First matching event arg wins; duplicate event args are not merged.
  - `pam_info` logging depends on conversation channel and may be suppressed/fail.
- **Study notes**: `DEFAULT_USER` appears unused; `_PAM_ACTION_UNDEF` define is present for included token header context.

## FILE: `sources/base-system/linux-pam/modules/pam_debug/tst-pam_debug`
- **Purpose**: Minimal shell test wrapper that tries loading `.libs/pam_debug.so` via shared `tst-dlopen`.
- **Important symbols/configuration**: Calls `../../tests/tst-dlopen .libs/pam_debug.so`.
- **Dependencies**: Autotools-style `.libs` output layout and shared test script.
- **Integration role**: Legacy/simple loadability check outside Meson’s richer test definitions.
- **Risks**: Path/layout assumptions (`.libs`) can be brittle across build systems.
- **Study notes**: Meson already defines an equivalent dlopen test; verify which harness is authoritative in this repo’s CI path.

## FILE: `sources/base-system/linux-pam/modules/pam_debug/tst-pam_debug-retval.c`
- **Purpose**: Verifies that configured `pam_debug` arguments produce expected return codes across PAM phases.
- **Important symbols/configuration**:
  - Generates temporary PAM service file (`tst-pam_debug-retval.service`) referencing module in build dir.
  - Injects argument string mapping phase->expected result.
  - Executes `pam_start_confdir` and phase calls, asserting expected constants.
- **Dependencies**: PAM app API, test assertion framework, build macro `LTDIR`, writable cwd for temp service file.
- **Integration role**: Behavioral regression test for argument parsing + hook dispatch correctness.
- **Risks**:
  - Does not exercise `prechauthtok` path (calls `pam_chauthtok(..., 0)` only), leaving `PAM_PRELIM_CHECK` branch untested.
  - Assumes local filesystem write/delete success for service file.
- **Study notes**: Good executable spec of intended mapping semantics; extend with prelim-check case if coverage is needed.

