# Research: sources/base-system/linux-pam/modules/pam_time/tst-pam_time-retval.c

Source group: `group-003753-199024e573f7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/linux-pam/modules/pam_time/README.xml`
- **Purpose**: DocBook article wrapper that assembles module documentation into a readable README output.
- **Important symbols/config**: Uses XInclude pointers into `pam_time.8.xml` (`pam_time-name`, `pam_time-description`) and `time.conf.5.xml` (`time.conf-examples`).
- **Dependencies**: Requires DocBook/XInclude processing (`xmllint`, `xsltproc` as wired in build).
- **Integration role**: Input to Meson `custom_target` that generates `README.html` and installed `pam_time.txt`.
- **Risks**: Broken XML IDs in included docs will silently break doc assembly at build time.
- **Study notes**: This file intentionally avoids duplicating prose; it is a composition layer.

### FILE: `sources/base-system/linux-pam/modules/pam_time/meson.build`
- **Purpose**: Shared module build template used across PAM module subdirs; here it builds/installs `pam_time.so`, docs, config, and tests.
- **Important symbols/config**:
  - Generic module vars: `module`, `pam_module_src`, `pam_module_deps`, `pam_module_c_args`.
  - ABI export control: `module.map` passed via `-Wl,--version-script=...`.
  - Man/doc generation pipeline validates XML then transforms it.
  - For `pam_time`: adds `time.conf.5` man page and installs `time.conf`.
- **Dependencies**:
  - Core PAM internals (`libpam_internal_dep`, `libpam_dep`).
  - Toolchain/doc tools (`xmllint`, `xsltproc`, stylesheets).
  - Test harness executables (`tst_dlopen`, retval tests when present).
- **Integration role**: Central glue between source, docs, packaging layout (`securedir`, `vendor_sconfigdir`, `docdir`), and CI tests.
- **Risks**:
  - High conditional complexity across modules; regressions can come from unrelated edits.
  - Doc generation is a hard build dependency; tool/version mismatches can fail build.
- **Study notes**: `module = fs.name(meson.current_source_dir())` means same script adapts behavior by directory name (`pam_time` in this case).

### FILE: `sources/base-system/linux-pam/modules/pam_time/module.map`
- **Purpose**: Linker version-script export map for the PAM module.
- **Important symbols/config**: Exports only `pam_sm_acct_mgmt`; hides everything else (`local: *;`).
- **Dependencies**: Consumed by linker via Meson `link_args`.
- **Integration role**: Enforces minimal public ABI expected by PAM loader.
- **Risks**: Missing/incorrect exported symbol would make module unusable at runtime.
- **Study notes**: Confirms `pam_time` is account-phase-only by ABI surface.

### FILE: `sources/base-system/linux-pam/modules/pam_time/pam_time.8.xml`
- **Purpose**: Authoritative manpage for module behavior, options, return codes, and usage.
- **Important symbols/config**:
  - Options: `conffile=...`, `debug`, `noaudit`.
  - Default config path `/etc/security/time.conf`; vendor fallback documented.
  - Module type: only `account`.
  - Return values include `PAM_SUCCESS`, `PAM_PERM_DENIED`, `PAM_USER_UNKNOWN`, etc.
- **Dependencies**: Rendered through DocBook toolchain.
- **Integration role**: User/admin contract for how to configure and interpret module outcomes.
- **Risks**: Drift between code and docs (especially fallback/audit semantics).
- **Study notes**: Good quick map to expected runtime behaviors before reading C implementation.

### FILE: `sources/base-system/linux-pam/modules/pam_time/pam_time.c`
- **Purpose**: Implements time-based access control during PAM account management.
- **Important symbols/config**:
  - Config paths: `PAM_TIME_CONF`, optional `VENDOR_PAM_TIME_CONF`.
  - CLI/options parser: `_pam_parse` sets `PAM_DEBUG_ARG`, `PAM_NO_AUDIT`, resolves `conffile`.
  - Parsing core: `read_field`, `logic_member`, `logic_field`, `check_time`.
  - Matching: `is_same` supports single `*` wildcard behavior.
  - Entry point: `pam_sm_acct_mgmt`.
- **Dependencies**:
  - PAM APIs (`pam_get_item`, `pam_get_user`, `pam_set_item`).
  - Optional audit (`libaudit` + `pam_modutil_audit_write`).
  - Optional netgroups (`innetgr` under `HAVE_INNETGR`).
  - Filesystem/time/syslog libc facilities.
- **Integration role**:
  - Called in account phase; reads `time.conf` rules (`services;ttys;users;times`).
  - Deny decision is `PAM_PERM_DENIED`; unknown/missing user -> `PAM_USER_UNKNOWN`.
  - Continues parsing full file even after deny match (security/cleanup robustness).
- **Risks**:
  - Time syntax is compact and error-prone; malformed rules are logged and may produce surprising allow/deny outcomes.
  - `check_time` returns `TRUE` on bad time parse (`"no/bad times specified"` path), which can weaken intended restriction if admins misconfigure rules.
  - No session cutoff daemon; enforcement is at access check, not ongoing session termination.
- **Study notes**:
  - Day tokens are XOR-combined (`MoMo` unsets Monday), matching documented semantics.
  - Overnight ranges handled by rolling day bitmask to next day.

### FILE: `sources/base-system/linux-pam/modules/pam_time/time.conf`
- **Purpose**: Example/default configuration file documenting rule grammar.
- **Important symbols/config**:
  - Record format: `services;ttys;users;times`.
  - Logic operators: `!`, `&`, `|`; wildcard `*` (single use per token context).
  - Time tokens: `Mo Tu We Th Fr Sa Su Wk Wd Al` + `HHMM-HHMM`.
- **Dependencies**: Read by `pam_time.so` unless overridden by `conffile=`.
- **Integration role**: Admin-facing template installed to vendor security config dir.
- **Risks**: Comments/examples can be misread as active policy if edited incorrectly.
- **Study notes**: Examples are intentionally commented out; module behavior depends entirely on admin-enabled rules.

### FILE: `sources/base-system/linux-pam/modules/pam_time/time.conf.5.xml`
- **Purpose**: Manpage for `time.conf` syntax and semantics.
- **Important symbols/config**:
  - Defines four-field grammar and logic-list model.
  - Clarifies netgroup constraint: no wildcards/operators in netgroup form.
  - Documents day token semantics and overnight range interpretation.
- **Dependencies**: DocBook build pipeline.
- **Integration role**: Primary policy authoring reference for administrators.
- **Risks**: Any mismatch with parser edge cases in `pam_time.c` can create policy surprises.
- **Study notes**: Explicitly notes current limitation: no daemon to enforce end-of-session cutoff.

### FILE: `sources/base-system/linux-pam/modules/pam_time/tst-pam_time`
- **Purpose**: Minimal shell smoke test for module loadability.
- **Important symbols/config**: Invokes shared test helper `../../tests/tst-dlopen .libs/pam_time.so`.
- **Dependencies**: Built shared object in `.libs`, common test script.
- **Integration role**: Fast check that module links/loads correctly.
- **Risks**: Does not validate policy logic; only detects load-time/link-time issues.
- **Study notes**: Complementary to retval functional test, not a substitute.

### FILE: `sources/base-system/linux-pam/modules/pam_time/tst-pam_time-retval.c`
- **Purpose**: Functional test of `pam_time` return codes in key scenarios.
- **Important symbols/config**:
  - Generates temporary PAM service file and module config.
  - Uses `pam_start_confdir` to run stack locally.
  - Validates outcomes: empty user -> `PAM_USER_UNKNOWN`; `root` allowed; `noone` denied (`PAM_PERM_DENIED`) with restrictive rule.
- **Dependencies**: PAM test harness (`test_assert.h`, `pam_appl.h`), runtime module path via `LTDIR`.
- **Integration role**: Regression test for account-phase contract and `conffile=` handling.
- **Risks**:
  - Covers only a narrow rule set; parser edge cases, netgroups, and audit/noaudit are not exercised.
  - Depends on generated local files and cwd assumptions.
- **Study notes**: Good baseline for expected control-flow: module only participates in `account` while other PAM phases return `PAM_MODULE_UNKNOWN`.

