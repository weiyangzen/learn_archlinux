# Research: sources/base-system/linux-pam/modules/pam_faildelay/tst-pam_faildelay-retval.c

Source group: `group-003724-f04a44c27fcf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/linux-pam/modules/pam_faildelay/README.xml`
- **Purpose:** DocBook wrapper that assembles module documentation by XIncluding sections from `pam_faildelay.8.xml`.
- **Important symbols/configuration:** XInclude pointers to IDs `pam_faildelay-name`, `-description`, `-options`, `-examples`, `-author`.
- **Dependencies:** Requires XML tooling/XInclude support during build (wired via Meson in this directory).
- **Integration role:** Input for generated `README.html` then converted to installable `pam_faildelay.txt` docs.
- **Risks:** If referenced IDs in `pam_faildelay.8.xml` change or disappear, doc generation breaks.
- **Study notes:** This file is composition-only; authoritative content lives in the manpage XML.

## FILE: `sources/base-system/linux-pam/modules/pam_faildelay/meson.build`
- **Purpose:** Generic per-module build script used by all PAM module subdirs; in this directory `module == pam_faildelay`.
- **Important symbols/configuration:**  
  - `module = fs.name(meson.current_source_dir())` drives conditional branches.  
  - Builds `shared_module(module, ...)` with `module.map` version script.  
  - Man/doc pipeline: xmllint validation, xsltproc transforms, README txt generation.  
  - Test hooks: `dlopen` test and optional `tst-<module>-retval` executable.
- **Dependencies (for pam_faildelay path):** `pam_module_src = ['pam_faildelay.c']`; `pam_module_deps = [libpam_internal_dep, libpam_dep]`; no pam_faildelay-specific extra libs.
- **Integration role:** Produces installable `pam_faildelay.so`, manpage(s), module text docs, and test targets.
- **Risks:** Centralized multi-module logic is high-coupling; unrelated edits can affect pam_faildelay behavior/build unexpectedly.
- **Study notes:** For pam_faildelay-specific behavior, focus on default branch behavior plus generated `tst-pam_faildelay-retval` test wiring.

## FILE: `sources/base-system/linux-pam/modules/pam_faildelay/module.map`
- **Purpose:** ELF symbol version script restricting exported symbols.
- **Important symbols/configuration:** Exports only `pam_sm_authenticate` and `pam_sm_setcred`; all others local.
- **Dependencies:** Consumed by linker through Meson `-Wl,--version-script=...`.
- **Integration role:** Enforces PAM module ABI surface and avoids unintended symbol leakage.
- **Risks:** Missing required PAM entry points would cause runtime module load/dispatch issues.
- **Study notes:** Matches implementation in `pam_faildelay.c` (auth + setcred only).

## FILE: `sources/base-system/linux-pam/modules/pam_faildelay/pam_faildelay.8.xml`
- **Purpose:** Canonical manpage source for module behavior and usage.
- **Important symbols/configuration:** Options `debug` and `delay=<microseconds>`; fallback to `FAIL_DELAY` from `/etc/login.defs`; module type says auth-only.
- **Dependencies:** DocBook schema/toolchain and refs to related manpages (`pam_fail_delay(3)`, `pam.conf(5)`, etc.).
- **Integration role:** Feeds both installed manpage and README assembly (`README.xml` includes specific sections).
- **Risks:** Documentation/implementation drift: return-values section says invalid delay yields `PAM_SYSTEM_ERR`, but C code returns `PAM_IGNORE` on invalid delay paths.
- **Study notes:** Good quick reference for admin-facing config; verify behavior against C/tests for exact semantics.

## FILE: `sources/base-system/linux-pam/modules/pam_faildelay/pam_faildelay.c`
- **Purpose:** PAM auth module that sets per-application failure delay via `pam_fail_delay`.
- **Important symbols/configuration:**  
  - `parse_delay()` parses non-negative integer via `strtoll`.  
  - Args: `delay=...`, `debug`; unknown args logged.  
  - Fallback key: `FAIL_DELAY` from `LOGIN_DEFS` (`/etc/login.defs`), interpreted as seconds then multiplied by `S_TO_MICROS`.
- **Dependencies:** PAM APIs (`pam_sm_*`, `pam_fail_delay`, `pam_syslog`), PAM modutil (`pam_modutil_search_key`), libc (`strtoll`, `free`, etc.).
- **Integration role:** Exports `pam_sm_authenticate` and `pam_sm_setcred`; intended in PAM `auth` stack, returns `PAM_IGNORE` on success so stack control flags decide final auth result.
- **Risks:**  
  - Invalid `delay=` or invalid `FAIL_DELAY` logs error but returns `PAM_IGNORE` (non-fatal), which may hide misconfiguration.  
  - Integer-bound checks rely on `UINT_MAX` and conversion behavior; large values are rejected.
- **Study notes:** Core behavior is “set delay side-effect, don’t decide auth outcome”; that explains `PAM_IGNORE` success path and test expectations.

## FILE: `sources/base-system/linux-pam/modules/pam_faildelay/tst-pam_faildelay`
- **Purpose:** Minimal shell test to ensure module can be dynamically loaded.
- **Important symbols/configuration:** Calls `../../tests/tst-dlopen .libs/pam_faildelay.so`.
- **Dependencies:** Test helper `tst-dlopen`, built `.so` in `.libs`.
- **Integration role:** Fast smoke test in legacy/autotools-style test flow.
- **Risks:** Only checks loadability, not functional behavior.
- **Study notes:** Complements richer retval test; useful for catching link/export issues quickly.

## FILE: `sources/base-system/linux-pam/modules/pam_faildelay/tst-pam_faildelay-retval.c`
- **Purpose:** Verifies effective PAM return behavior when module returns `PAM_IGNORE`.
- **Important symbols/configuration:**  
  - Generates temporary PAM service file `tst-pam_faildelay-retval.service`.  
  - Scenario 1: only pam_faildelay in stacks => `pam_authenticate/pam_setcred` end as `PAM_PERM_DENIED`.  
  - Scenario 2: add `pam_permit` after pam_faildelay => auth/setcred become `PAM_SUCCESS`.
- **Dependencies:** PAM app-side APIs (`pam_start_confdir`, `pam_authenticate`, etc.), local test macros (`test_assert.h`), `LTDIR` path conventions.
- **Integration role:** Confirms module’s intended non-decisive `PAM_IGNORE` behavior under PAM stack control semantics.
- **Risks:** Test focuses on stack semantics, not invalid-delay/error paths from docs/code mismatch.
- **Study notes:** Strong evidence that current design intentionally treats pam_faildelay as side-effect-only in auth flow.

