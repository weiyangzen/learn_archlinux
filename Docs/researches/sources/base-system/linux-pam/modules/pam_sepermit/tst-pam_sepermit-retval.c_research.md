# Research: sources/base-system/linux-pam/modules/pam_sepermit/tst-pam_sepermit-retval.c

Source group: `group-003748-fa0e8025d59c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/linux-pam/modules/pam_sepermit/README.xml`
- Purpose: DocBook wrapper that builds module README content by XIncluding sections from `pam_sepermit.8.xml`.
- Important symbols/configuration: Pulls specific XML IDs (`pam_sepermit-name`, `-description`, `-options`, `-examples`, `-author`), so section identity depends on those IDs staying stable.
- Dependencies: DocBook/XInclude toolchain; source manpage XML.
- Integration role: Input to Meson README generation pipeline (`README.xml` -> `README.html` -> `pam_sepermit.txt`).
- Risks: Broken/missing XML IDs in `pam_sepermit.8.xml` will break doc build or produce incomplete README.
- Study notes: This file is mostly composition glue, not authoritative content.

## FILE: `sources/base-system/linux-pam/modules/pam_sepermit/meson.build`
- Purpose: Shared per-module Meson logic for building PAM modules, manpages, docs, configs, helper binaries, and tests.
- Important symbols/configuration:  
  - `module = fs.name(meson.current_source_dir())` drives module-specific branching.  
  - For `pam_sepermit`: requires `libselinux`, adds `-DSEPERMIT_LOCKDIR=".../run/sepermit"`, installs `sepermit.conf`, creates lock directory, installs `sepermit.conf.5` manpage.  
  - Symbol versioning enforced via `module.map` (`-Wl,--version-script=...`).
- Dependencies: Core PAM deps (`libpam_internal_dep`, `libpam_dep`), conditional deps per module; for `pam_sepermit` specifically `libselinux`.
- Integration role: Central build contract for producing `pam_sepermit.so`, documentation artifacts, config defaults, and tests (`dlopen` + optional retval test).
- Risks:  
  - Module build skipped when SELinux dev libs unavailable (`subdir_done()` path).  
  - Compile-time path macro mismatch can break lockfile behavior at runtime.  
  - Large shared logic increases regression surface when edited.
- Study notes: This is a template-like build script reused across many modules; isolate `if module == 'pam_sepermit'` blocks when auditing module-specific behavior.

## FILE: `sources/base-system/linux-pam/modules/pam_sepermit/module.map`
- Purpose: Linker version script controlling exported symbols from `pam_sepermit.so`.
- Important symbols/configuration: Exports only `pam_sm_acct_mgmt`, `pam_sm_authenticate`, `pam_sm_setcred`; hides everything else (`local: *;`).
- Dependencies: Consumed by linker through Meson `link_args`.
- Integration role: Enforces PAM ABI surface and prevents accidental symbol leakage.
- Risks: Missing required PAM entrypoints here can produce runtime module load/dispatch failures.
- Study notes: Keep this in sync with implemented PAM hooks in `pam_sepermit.c`.

## FILE: `sources/base-system/linux-pam/modules/pam_sepermit/pam_sepermit.8.xml`
- Purpose: Authoritative manpage for module behavior, options, return values, and example stack usage.
- Important symbols/configuration:  
  - Options: `debug`, `conf=/path/to/config/file`.  
  - Matching semantics for usernames, `@group`, `%seuser`.  
  - Return contract: `PAM_SUCCESS`, `PAM_AUTH_ERR`, `PAM_IGNORE`, `PAM_USER_UNKNOWN`, `PAM_SERVICE_ERR`.  
  - Mentions vendor fallback config location when enabled.
- Dependencies: DocBook build chain; logically tied to code and `sepermit.conf` semantics.
- Integration role: User/admin-facing contract for PAM stack integration.
- Risks: Documentation drift from C implementation can cause operational misconfiguration.
- Study notes: Cross-check especially `ignore`/`exclusive` behavior and SELinux-disabled edge cases against code/tests.

## FILE: `sources/base-system/linux-pam/modules/pam_sepermit/pam_sepermit.c`
- Purpose: PAM auth/account gate that allows/denies matched users based on SELinux enforcement state, with optional exclusive-session locking.
- Important symbols/configuration:  
  - `SEPERMIT_CONF_FILE`, optional `SEPERMIT_VENDOR_CONF_FILE`, compile-time `SEPERMIT_LOCKDIR`.  
  - Core flow in `pam_sepermit()` and `sepermit_match()`.  
  - Entry match prefixes: plain username, `@group`, `%seuser`; options `exclusive`, `ignore`.  
  - Exclusive lock lifecycle: `sepermit_lock()` + `pam_set_data(..., sepermit_unlock)` cleanup.  
  - SELinux checks via `is_selinux_enabled()`, `security_getenforce()`, `getseuserbyname()`.  
  - Module entrypoints: `pam_sm_authenticate`, `pam_sm_acct_mgmt`, `pam_sm_setcred` (`PAM_IGNORE`).
- Dependencies: PAM APIs (`pam_get_user`, logging, modutil helpers), SELinux library, `/proc` introspection, POSIX file locking/signals.
- Integration role: Policy module intended early in PAM auth/account stacks; often combined with control flags and follow-up modules (as in manpage example).
- Risks:  
  - `exclusive` path can SIGKILL all user processes on unlock; high operational impact if misapplied.  
  - Process scanning/killing relies on `/proc` parsing and UID matching; race and portability edge cases exist.  
  - If `conf=` points to missing/unreadable file, returns `PAM_SERVICE_ERR` (can hard-fail auth/account depending stack control flags).  
  - SELinux user matching unavailable when SELinux disabled (documented behavior).
- Study notes: Key semantics are “match triggers decision; non-match is `PAM_IGNORE`”, enabling composable PAM control-flow behavior.

## FILE: `sources/base-system/linux-pam/modules/pam_sepermit/sepermit.conf`
- Purpose: Shipped sample/default config template for `/etc/security/sepermit.conf`.
- Important symbols/configuration: Documents accepted selectors (`user`, `@group`, `%seuser`) and option `exclusive`.
- Dependencies: Parsed by `pam_sepermit.c`.
- Integration role: Admin starting point for enforcement policy entries.
- Risks: Template comments do not mention `ignore` option even though code/manpage support it, which may reduce discoverability.
- Study notes: Real behavior is defined by parser/manpages; this file is minimal guidance.

## FILE: `sources/base-system/linux-pam/modules/pam_sepermit/sepermit.conf.5.xml`
- Purpose: Manpage for config-file syntax and option semantics.
- Important symbols/configuration:  
  - Syntax `<user>[:<option>...]`.  
  - User forms: username, `@group`, `%seuser`.  
  - Options: `exclusive`, `ignore` with explicit behavior details.
- Dependencies: DocBook pipeline; semantic dependency on parser in `pam_sepermit.c`.
- Integration role: Admin/operator reference complementing `pam_sepermit(8)`.
- Risks: Any mismatch with parser/tokenization rules (`:` delimiter, trimming) can mislead users.
- Study notes: This page clarifies `ignore` meaning better than the sample `.conf` file.

## FILE: `sources/base-system/linux-pam/modules/pam_sepermit/tst-pam_sepermit`
- Purpose: Minimal shell test to ensure module shared object can be dynamically loaded.
- Important symbols/configuration: Calls shared test helper `../../tests/tst-dlopen .libs/pam_sepermit.so`.
- Dependencies: Build-produced `.so`, common test harness script.
- Integration role: Smoke test for build/link correctness.
- Risks: Does not validate behavior semantics; only loadability.
- Study notes: Complements, but does not replace, retval/functional tests.

## FILE: `sources/base-system/linux-pam/modules/pam_sepermit/tst-pam_sepermit-retval.c`
- Purpose: Behavioral test for return values and `conf=` override handling in PAM service stacks.
- Important symbols/configuration:  
  - Builds temporary PAM service file and config/missing files.  
  - Exercises scenarios: unknown user, matched/non-matched config, missing config, and downstream `pam_permit` composition.  
  - Uses `pam_start_confdir`, `pam_authenticate`, `pam_acct_mgmt`, and assertions on exact PAM codes.
- Dependencies: PAM test support (`test_assert.h`), runtime module path (`LTDIR`), `pam_permit` module for composition checks.
- Integration role: Guards module control-flow contracts relied on by PAM stack policy (`PAM_IGNORE` propagation and required-module failure behavior).
- Risks:  
  - Behavior depends on environment/user assumptions (`root`, SELinux mode influences matching outcome in real systems).  
  - Test focuses on conf/return mapping, not `exclusive` locking or process-kill side effects.
- Study notes: Good reference for expected interaction between module return codes and PAM control flags (`required` + additional modules).

