# Research: sources/security/libcap/pam_cap/capability.conf

Source group: `group-026771-329152b48ab4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/libcap/pam_cap/.gitignore`
- **Purpose:** Excludes local build/test artifacts for `pam_cap` from version control.
- **Important symbols/config:** Ignores `pam_cap.so`, test binaries (`testlink`, `test_pam_cap`), probe outputs (`lazylink.so`, `pam_cap_linkopts`), marker/config files (`LIBCAP`, `incapable.conf`).
- **Dependencies:** Tied to `Makefile` targets that generate these files.
- **Integration role:** Keeps tree clean during module build, link-probing, and test runs.
- **Risks:** If new generated artifacts are added but not ignored, accidental commits can pollute source history.
- **Study notes:** `incapable.conf` is test-generated and intentionally ephemeral.

### `sources/security/libcap/pam_cap/License`
- **Purpose:** Defines dual licensing terms for this module release.
- **Important symbols/config:** SPDX header `BSD-3-Clause OR LGPL-2.0-or-later`; BSD-style conditions + LGPL alternative clause.
- **Dependencies:** Legal dependency for downstream distribution/packaging choices.
- **Integration role:** Allows consumers to select compatible license path (BSD or LGPL) based on project constraints.
- **Risks:** Compliance risk if redistributors miss notice retention and disclaimer requirements.
- **Study notes:** Explicitly documents conflict-avoidance rationale for dual-license wording.

### `sources/security/libcap/pam_cap/Makefile`
- **Purpose:** Builds `pam_cap.so`, link-probe helpers, tests, and install artifacts.
- **Important symbols/config:**  
  - `CFLAGS += -fPIC` for shared object build.  
  - `FORCELINKPAM` controls whether `-lpam` is forced into link flags.  
  - `pam_cap_linkopts` generated dynamically using `lazylink.so` probe.  
  - `LIBCAP` stamp target builds `../libcap`.  
  - `test`, `sudotest` validate behavior with config files.
- **Dependencies:** `../Make.Rules`, `../libcap` (loader text, static and shared libs), PAM/libdl, compiler/linker behavior.
- **Integration role:** Encodes portability workaround for distro/toolchain differences in undefined-symbol/lazy-link behavior.
- **Risks:**  
  - Probe logic (`./lazylink.so || echo "-lpam"`) can vary by environment and affect runtime linkage.  
  - Static test link choices differ from module link path, so test parity is partial.
- **Study notes:** The build intentionally supports executable `.so` behavior via `execable.c` and linker entry point `__so_start`.

### `sources/security/libcap/pam_cap/capability.conf`
- **Purpose:** Sample policy file for mapping users/groups to capability-IAB expressions.
- **Important symbols/config:**  
  - Example effective rule: `none  *` (default restrictive wildcard).  
  - Documented module args: `debug`, `config=`, `keepcaps`, `autoauth`, `default=`.
- **Dependencies:** Parsed by `read_capabilities_for_user()` in `pam_cap.c`.
- **Integration role:** Primary administrator-facing policy interface for pam_cap behavior.
- **Risks:** Missing `*` rule (and no `default=` argument) yields permissive inheritance behavior as documented; easy misconfiguration vector.
- **Study notes:** Clarifies that module modifies inheritable/IAB state, not a generic “grant all effective caps” model.

### `sources/security/libcap/pam_cap/execable.c`
- **Purpose:** Provides executable mode for `pam_cap.so` (version/help output).
- **Important symbols/config:**  
  - `SO_MAIN(...)` from `../libcap/execable.h`.  
  - Uses compile-time `LIBCAP_VERSION`.  
  - Supports only optional `--help`.
- **Dependencies:** `execable.h` shared loader/executable shim.
- **Integration role:** Enables direct invocation of module binary for diagnostics/documentation without PAM stack execution.
- **Risks:** Minimal; behavior is informational only, but argument handling exits nonzero on unsupported options.
- **Study notes:** Help text includes `defer` option, matching logic in `pam_cap.c`.

### `sources/security/libcap/pam_cap/lazylink.c`
- **Purpose:** Tiny runtime probe used by build to detect whether lazy linking behavior is acceptable.
- **Important symbols/config:**  
  - Deliberately unresolved `nothing_sets_this()` referenced through unused path.  
  - `SO_MAIN` exits `0` if loader accepts binary.
- **Dependencies:** `execable.h`, linker/loader semantics under current `LDFLAGS`.
- **Integration role:** Drives conditional addition of `-lpam` in generated `pam_cap_linkopts`.
- **Risks:** Toolchain/loader edge cases can mis-detect and produce suboptimal link flags.
- **Study notes:** This is build-time environment detection, not production module logic.

### `sources/security/libcap/pam_cap/pam_cap.c`
- **Purpose:** PAM module implementing user/group-based capability IAB policy application.
- **Important symbols/config:**  
  - `USER_CAP_FILE` default `/etc/security/capability.conf`.  
  - `struct pam_cap_s` carries parsed module args and PAM context.  
  - Key functions: `parse_args`, `read_capabilities_for_user`, `set_capabilities`, `iab_apply`, `pam_sm_authenticate`, `pam_sm_setcred`.  
  - Supported args: `debug`, `config=`, `keepcaps`, `autoauth`, `default=`, `defer`.
- **Dependencies:** PAM APIs, `libcap` (`cap_get_proc`, `cap_iab_from_text`, `cap_iab_set_proc`, etc.), NSS/group lookup (`getpwnam`, `getgrouplist`, `getgrgid`), `prctl` keepcaps.
- **Integration role:**  
  - `pam_sm_authenticate` checks whether user has matching rule and can return `PAM_SUCCESS`/`PAM_IGNORE`.  
  - `pam_sm_setcred` applies IAB immediately or defers via `pam_set_data` cleanup hook.
- **Risks:**  
  - Security check only blocks world-writable config file, not owner/group trust model.  
  - Config is read in both auth and setcred phases (documented small race).  
  - Unknown option logging exists, but `debug` currently non-functional beyond macro use.  
  - Behavior for missing wildcard depends on fallback/default semantics and can surprise operators.
- **Study notes:** Parsing semantics support user, wildcard `*`, and group selectors `@group`; first matching line wins because scan stops on first match.

### `sources/security/libcap/pam_cap/sudotest.conf`
- **Purpose:** Test policy vectors for privileged regression checks (`make sudotest`).
- **Important symbols/config:** Exercises mixed IAB expressions (`cap_*`, `!`, `^` prefixes), direct user matches, and `@group` matching.
- **Dependencies:** Consumed by `test_pam_cap` calls in `Makefile` `sudotest` target.
- **Integration role:** Validates precedence/selection behavior across overlapping user/group rules.
- **Risks:** Comments describe expected matches; if parser semantics change, this file can silently drift from intent unless tests run as root.
- **Study notes:** Includes intentionally non-matching lines to verify negative cases.

### `sources/security/libcap/pam_cap/test.c`
- **Purpose:** Minimal link/runtime smoke test for `pam_sm_authenticate`.
- **Important symbols/config:** Calls `pam_sm_authenticate(NULL, 0, 0, NULL)` and expects `PAM_SUCCESS`.
- **Dependencies:** Linked against module object and PAM symbols.
- **Integration role:** Confirms basic symbol resolution and module callable behavior in test target `testlink`.
- **Risks:** Very shallow test; passes even if core policy logic is broken.
- **Study notes:** Uses null PAM handle, so it validates code path tolerance rather than real PAM session behavior.

### `sources/security/libcap/pam_cap/test_pam_cap.c`
- **Purpose:** In-process unit/integration test harness by directly including `pam_cap.c`.
- **Important symbols/config:**  
  - Replaces PAM/NSS functions (`pam_get_user`, `pam_get_item`, `pam_set_data`, `getgrouplist`, `getgrgid`, `getpwnam`) with deterministic stubs.  
  - `test_arg_parsing()` validates `parse_args`.  
  - `load_vectors()` reads ambient/bounding/inheritable vectors for diff checking.  
  - Main path validates `/dev/null`, unknown-user, and config-driven capability transitions.
- **Dependencies:** `libcap`, root privileges for full vector mutation tests, local configs (`capability.conf`, `incapable.conf`, optional sudo test configs).
- **Integration role:** Primary behavioral regression test for argument parsing, rule matching, and vector application.
- **Risks:**  
  - Includes source directly (`#include "./pam_cap.c"`), so test mirrors internals tightly and may hide interface-level breakage.  
  - Non-root mode skips privileged checks, reducing coverage in typical CI environments.
- **Study notes:** Expected values compare absolute ambient/inheritable and delta bounding behavior, aligning with module semantics.

