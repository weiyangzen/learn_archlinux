# Research: sources/base-system/linux-pam/modules/pam_issue/pam_issue.8.xml

Source group: `group-003730-d4a7b4981fe9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/linux-pam/modules/pam_issue/README.xml`
- **Purpose:** DocBook wrapper that assembles module README content by XIncluding selected sections from `pam_issue.8.xml`.
- **Important symbols/config:** `xi:include` with `xpointer(id(...))` targets: name, description, options, examples, author.
- **Dependencies:** Requires `pam_issue.8.xml` IDs to stay stable; processed by build-time XML/XSL tooling.
- **Integration role:** Feeds Meson `README.html -> pam_issue.txt` documentation generation path.
- **Risks:** If referenced XML IDs change or are removed, README build breaks or silently omits content.
- **Study notes:** This README is intentionally curated and does **not** include all manpage sections (e.g., return values, see also).

### FILE: `sources/base-system/linux-pam/modules/pam_issue/meson.build`
- **Purpose:** Generic per-module Meson recipe used in module dirs; in this dir it builds/install/docs/tests for `pam_issue`.
- **Important symbols/config:**
  - `module = fs.name(meson.current_source_dir())` drives all conditionals.
  - `shared_module(module, name_prefix: '', ...)` builds `pam_issue.so`.
  - `pam_module_link_args` uses `module.map` version script.
  - For `pam_issue`, `pam_module_deps += [logind_dep]`.
  - Man and README generation via `xmllint` + `xsltproc`.
- **Dependencies:** `libpam_internal_dep`, `libpam_dep`, `logind_dep`, XML toolchain (`prog_xmllint`, `prog_xsltproc`), stylesheets/params.
- **Integration role:** Central glue for compile, symbol visibility, docs install, and test registration (`dlopen` test and optional retval tests).
- **Risks:** Large shared template has many conditionals; accidental edits can impact unrelated PAM modules. Build depends on XML validation and XInclude correctness.
- **Study notes:** Even though file contains all module branches, only `module == "pam_issue"` path is active here.

### FILE: `sources/base-system/linux-pam/modules/pam_issue/module.map`
- **Purpose:** Linker version script controlling exported symbols of `pam_issue.so`.
- **Important symbols/config:** Exports only `pam_sm_authenticate` and `pam_sm_setcred`; `local: *;` hides everything else.
- **Dependencies:** Consumed by linker via Meson `-Wl,--version-script=...`.
- **Integration role:** Enforces PAM ABI surface and prevents accidental symbol leakage.
- **Risks:** Missing required PAM entry points would break module loading; extra exports are intentionally blocked.
- **Study notes:** Matches this module’s declared behavior (auth-only functional path, setcred stub).

### FILE: `sources/base-system/linux-pam/modules/pam_issue/pam_issue.8.xml`
- **Purpose:** Canonical manpage describing `pam_issue` behavior, options, escapes, return values, and usage.
- **Important symbols/config:**
  - Options: `noesc`, `issue=<file>`.
  - Declares only `auth` module type provided.
  - Return values documented: `PAM_BUF_ERR`, `PAM_IGNORE`, `PAM_SERVICE_ERR`, `PAM_SUCCESS`.
  - Escape list (`\d \l \m \n \o \r \t \s \u \U \v`).
- **Dependencies:** DocBook schema/tooling; section IDs reused by `README.xml`.
- **Integration role:** Source for installed manpage and derived README text.
- **Risks:** Documentation drift vs C implementation (notably module returns `PAM_IGNORE` on success path in code).
- **Study notes:** Example integration line targets `/etc/pam.d/login`: `auth optional pam_issue.so issue=/etc/issue`.

### FILE: `sources/base-system/linux-pam/modules/pam_issue/pam_issue.c`
- **Purpose:** PAM auth module that prepends issue text to `PAM_USER_PROMPT`, optionally expanding getty-like escapes.
- **Important symbols/config:**
  - Static guard: `_user_prompt_set` (prevents repeated prompt mutation in-process).
  - Core functions: `read_issue_raw`, `read_issue_quoted`, `pam_sm_authenticate`, `pam_sm_setcred`.
  - Default file: `/etc/issue`; options parse `issue=` and `noesc`.
  - Conditional backends:
    - `USE_LIBSYSTEMD`/`USE_LIBELOGIND` for `sd-login` session counting (`\u`, `\U`).
    - Fallback `utmp` counting otherwise.
- **Dependencies:** PAM APIs (`pam_get_item`, `pam_set_item`, `pam_syslog`), libc/syscalls (`fstat`, `uname`, `localtime`, `ttyname`), optional logind headers/libs.
- **Integration role:** Runs early in auth stack to modify login prompt before other modules consume it.
- **Risks:**
  - `_user_prompt_set` is process-global, not per-`pamh`; can cause cross-session suppression and thread-safety concerns.
  - Reads entire issue file into memory in raw mode (`st_size + 1`); large file could stress memory.
  - Limited error hardening in time/OS helpers (assumes `localtime` success).
  - Returns `PAM_IGNORE` on success intentionally; stack semantics depend on PAM control flags.
- **Study notes:** If existing prompt exists, module concatenates `issue + current_prompt`; on success it sets item then returns ignore to avoid affecting auth result.

### FILE: `sources/base-system/linux-pam/modules/pam_issue/tst-pam_issue`
- **Purpose:** Minimal shell smoke test script for dynamic loading.
- **Important symbols/config:** Executes `../../tests/tst-dlopen .libs/pam_issue.so`.
- **Dependencies:** Test helper `tst-dlopen`, built module at `.libs/pam_issue.so`.
- **Integration role:** Verifies module is loadable/link-correct at test time.
- **Risks:** Only checks `dlopen`; does not validate prompt mutation logic, option parsing, or escape expansion behavior.
- **Study notes:** Complements Meson `test('dlopen ' + module, ...)` style checks; functional tests would need PAM harness coverage.

