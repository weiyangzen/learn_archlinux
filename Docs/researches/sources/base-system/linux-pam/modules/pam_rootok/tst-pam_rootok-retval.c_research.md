# Research: sources/base-system/linux-pam/modules/pam_rootok/tst-pam_rootok-retval.c

Source group: `group-003745-07e61e4deeae`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/linux-pam/modules/pam_rootok/README.xml`
- **Purpose**: DocBook wrapper for module documentation; assembles a readable README by including selected sections from `pam_rootok.8.xml`.
- **Important symbols/config**: Uses `xi:include` + `xpointer(id(...))` to pull `name`, `description`, `options`, `examples`, `author`.
- **Dependencies**: Requires XInclude-capable XML tooling in build (`xmllint`, `xsltproc` path set in Meson).
- **Integration role**: Input to Meson `custom_target` that generates `README.html` then plain-text module docs.
- **Risks**: Tight coupling to XML IDs in `pam_rootok.8.xml`; ID drift breaks doc generation.
- **Study notes**: It is not authoritative content itself; it is a composition layer.

### FILE: `sources/base-system/linux-pam/modules/pam_rootok/meson.build`
- **Purpose**: Shared per-module build script for Linux-PAM modules (library, manpages, README conversion, optional helpers/config/tests).
- **Important symbols/config**:
  - `module = fs.name(meson.current_source_dir())` drives all per-module conditionals.
  - For `pam_rootok`: `pam_module_deps += [libselinux, libaudit]`.
  - Exports controlled by `module.map` via `-Wl,--version-script=...`.
  - Builds docs from `README.xml`; builds tests including optional `tst-<module>-retval`.
- **Dependencies**:
  - Core: `libpam_internal_dep`, `libpam_dep`.
  - `pam_rootok`-specific: SELinux and audit libs at build/link time.
  - Toolchain deps: `xmllint`, `xsltproc`, stylesheet targets, helper tools for doc conversion.
- **Integration role**: Central integration point connecting source, symbol map, docs, install locations, and module tests into system packaging.
- **Risks**:
  - `pam_rootok` is linked with SELinux/audit deps unconditionally in this branch; portability depends on how those deps are defined upstream.
  - Complex conditional logic can hide accidental cross-module regressions.
- **Study notes**: Most file content is generic; only a few `if module == 'pam_rootok'` branches are directly relevant.

### FILE: `sources/base-system/linux-pam/modules/pam_rootok/module.map`
- **Purpose**: ELF symbol version script limiting exported symbols for `pam_rootok.so`.
- **Important symbols/config**:
  - Exported: `pam_sm_authenticate`, `pam_sm_acct_mgmt`, `pam_sm_chauthtok`, `pam_sm_setcred`.
  - `local: *;` hides everything else.
- **Dependencies**: Consumed by linker via Meson `link_args`.
- **Integration role**: Defines PAM ABI surface for loader-discovered entry points.
- **Risks**: Missing required PAM entry points would cause runtime loader failures for corresponding stacks.
- **Study notes**: No session handlers exported, matching module’s documented/implemented types.

### FILE: `sources/base-system/linux-pam/modules/pam_rootok/pam_rootok.8.xml`
- **Purpose**: Canonical manpage source for module behavior and usage.
- **Important symbols/config**:
  - Module intent: authenticate only when **real UID == 0**.
  - Option: `debug`.
  - Declared types: `auth`, `account`, `password`.
  - Returns: `PAM_SUCCESS` for UID 0, `PAM_AUTH_ERR` otherwise.
  - Example stack for `su`: `pam_rootok.so` sufficient before `pam_unix.so`.
- **Dependencies**: Referenced by README composition and manpage generation pipeline.
- **Integration role**: User/admin-facing contract describing expected behavior in PAM policy.
- **Risks**: Docs omit SELinux enforcement nuance implemented in C (additional gate when SELinux enabled/enforcing).
- **Study notes**: Treat this as behavioral baseline; compare with source for edge-case differences.

### FILE: `sources/base-system/linux-pam/modules/pam_rootok/pam_rootok.c`
- **Purpose**: PAM module implementation that grants success only for root caller, with optional SELinux mediation.
- **Important symbols/config**:
  - `_pam_parse`: recognizes `debug`; logs unknown options.
  - `check_for_root`: primary decision path; checks `getuid() == 0`.
  - SELinux path (`WITH_SELINUX`):
    - `selinux_check_root()` uses `getprevcon_raw` + `selinux_check_access(..., "passwd", "rootok", ...)`.
    - Allows success if access check passes **or** SELinux is permissive (`security_getenforce()==0`).
    - Temporary SELinux log callback emits via audit (`audit_log_user_avc_message`) or syslog fallback.
  - PAM hooks implemented: `pam_sm_authenticate`, `pam_sm_acct_mgmt`, `pam_sm_chauthtok`, `pam_sm_setcred`.
- **Dependencies**:
  - PAM APIs (`pam_modules.h`, `pam_ext.h`), libc/syslog.
  - Optional compile-time SELinux (`WITH_SELINUX`) and audit (`HAVE_LIBAUDIT`) libraries.
- **Integration role**: Loaded by PAM stack (e.g., `su`) as a short-circuit/sufficient root check module.
- **Risks**:
  - Security-critical reliance on **real UID** semantics; setuid caller behavior must match admin expectations.
  - SELinux callback/logging path adds complexity and external failure modes.
  - If SELinux check errors while enforcing, root may be denied (intentional hard-fail posture).
- **Study notes**: Key behavior is “UID 0 + SELinux policy gate when enabled/enforcing,” not just UID check.

### FILE: `sources/base-system/linux-pam/modules/pam_rootok/tst-pam_rootok`
- **Purpose**: Legacy shell smoke test to ensure module can be dynamically loaded.
- **Important symbols/config**: Invokes `../../tests/tst-dlopen .libs/pam_rootok.so`.
- **Dependencies**: Test harness script and built shared object in expected `.libs` path.
- **Integration role**: Fast ABI/loadability sanity check.
- **Risks**: Path assumptions (`.libs`) may be build-system/layout sensitive.
- **Study notes**: Complements, but is weaker than, API-level retval tests.

### FILE: `sources/base-system/linux-pam/modules/pam_rootok/tst-pam_rootok-retval.c`
- **Purpose**: Behavioral test validating PAM return codes for root vs non-root execution.
- **Important symbols/config**:
  - Generates temporary PAM service file pointing all types to local `pam_rootok.so`.
  - Uses `pam_start_confdir(..., ".", ...)` to run against local config directory.
  - Assertions:
    - `pam_setcred` standalone returns `PAM_SUCCESS`.
    - As root: auth/account/password succeed.
    - As non-root: auth/account/password return `PAM_AUTH_ERR`; `pam_setcred` returns `PAM_PERM_DENIED`.
    - Session calls return `PAM_MODULE_UNKNOWN` (no session hooks).
- **Dependencies**: PAM app API, test assertion helpers, runtime UID context.
- **Integration role**: Guards documented module contract plus PAM-framework interaction details.
- **Risks**:
  - `pam_setcred` non-root expectation depends on broader PAM state semantics, not only module code.
  - Test writes service file in CWD; environment/path assumptions can affect reliability.
- **Study notes**: Valuable for understanding stack-level behavior differences between direct hook return values and framework-mediated outcomes.

