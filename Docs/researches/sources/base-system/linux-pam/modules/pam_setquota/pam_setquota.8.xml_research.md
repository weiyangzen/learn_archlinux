# Research: sources/base-system/linux-pam/modules/pam_setquota/pam_setquota.8.xml

Source group: `group-003749-080442f47878`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/linux-pam/modules/pam_setquota/README.xml`
- **Purpose:** DocBook article wrapper that assembles module documentation by XIncluding named sections from `pam_setquota.8.xml`.
- **Important symbols/configuration:** `<xi:include ... xpointer(id("...")/*)>` pulls `name`, `description`, `options`, `examples`, `author`.
- **Dependencies:** DocBook/XInclude processing (`xmllint`/`xsltproc` in build pipeline).
- **Integration role:** Source for generated `README.html` and then installed module text doc via `meson.build`.
- **Risks:** If IDs in `pam_setquota.8.xml` change, includes break silently at authoring time and fail/empty at build render time.
- **Study notes:** This file is intentionally thin; actual content authority is the manpage XML.

### `sources/base-system/linux-pam/modules/pam_setquota/meson.build`
- **Purpose:** Generic per-module Meson recipe used in many PAM module directories; in this directory, `module == 'pam_setquota'`.
- **Important symbols/configuration:**
  - `module = fs.name(meson.current_source_dir())`
  - For `pam_setquota`: gated by `if cdata.get('HAVE_QUOTACTL', 0) == 0 subdir_done()`.
  - Builds shared module with version script: `module.map` via `-Wl,--version-script=...`.
  - Generates man pages from XML; generates README text from `README.xml`.
  - Installs docs and runs tests (`dlopen` test + optional retval tests if source exists).
- **Dependencies:** Core PAM deps (`libpam_internal_dep`, `libpam_dep`), toolchain (`xmllint`, `xsltproc`), and project-wide Meson variables/macros.
- **Integration role:** Controls whether `pam_setquota` is built at all, exports man/docs, and hooks module into test/install flows.
- **Risks:** Feature gating on `HAVE_QUOTACTL` can exclude module unexpectedly on misdetected platforms; doc generation depends on XML validity.
- **Study notes:** Most conditionals are cross-module boilerplate; for this module, the critical branch is only the `HAVE_QUOTACTL` gate.

### `sources/base-system/linux-pam/modules/pam_setquota/module.map`
- **Purpose:** Linker version script defining exported PAM entry points.
- **Important symbols/configuration:**
  - Global exports: `pam_sm_open_session`, `pam_sm_close_session`.
  - `local: *;` hides all other symbols.
- **Dependencies:** GNU ld-compatible version-script behavior.
- **Integration role:** Enforces clean shared-module ABI surface expected by PAM loader.
- **Risks:** Missing/incorrect exported symbols would make module unusable at runtime.
- **Study notes:** Matches module type support in docs: session-only handlers.

### `sources/base-system/linux-pam/modules/pam_setquota/pam_setquota.8.xml`
- **Purpose:** Canonical manpage/spec for module behavior and parameters.
- **Important symbols/configuration:**
  - Options: `fs`, `overwrite`, `debug`, `startuid`, `enduid`, `bsoftlimit`, `bhardlimit`, `isoftlimit`, `ihardlimit`.
  - Constraints: soft/hard pairs must be set together for blocks and inodes.
  - Module type: only `session`.
  - Return values document `PAM_SUCCESS`, `PAM_IGNORE`, `PAM_USER_UNKNOWN`, `PAM_PERM_DENIED`.
- **Dependencies:** References `quotactl(2)` semantics and PAM config files (`pam.conf`, `pam.d`).
- **Integration role:** Source for installed man page and README composition; acts as behavioral contract for `pam_setquota.c`.
- **Risks:** Docs include `btime/itime` behavior indirectly in code but these options are not listed in synopsis/options, which can cause operator mismatch.
- **Study notes:** Example clarifies “last matching PAM line wins” behavior for layered UID ranges.

### `sources/base-system/linux-pam/modules/pam_setquota/pam_setquota.c`
- **Purpose:** PAM session module that reads current user quota and sets/updates it on session open according to policy.
- **Important symbols/configuration:**
  - Entry points: `pam_sm_open_session`, `pam_sm_close_session`.
  - Config parsing:
    - `parse_params()` handles `startuid`, `enduid`, `fs`, `overwrite`, `debug`.
    - `parse_dqblk()` handles quota fields (`b/ihard`, `b/isoft`, plus `btime/itime`) and enforces paired limits.
    - `str_to_uid()` and `str_to_dqb_num()` validate numeric inputs.
  - Defaults:
    - `start_uid` from `UID_MIN` in `/etc/login.defs` if available, else compile-time `PAM_USERTYPE_UIDMIN`.
    - `end_uid=0` means open-ended.
    - `fs` defaults to filesystem containing user home.
  - Quota operations: `quotactl(Q_GETQUOTA)` then conditional `quotactl(Q_SETQUOTA)`.
- **Dependencies:**
  - Linux quota interfaces: `<sys/quota.h>`, `<linux/quota.h>`, `quotactl`.
  - Mount parsing via `/proc/mounts` and `getmntent(_r)`.
  - PAM APIs/utilities (`pam_get_item`, `pam_modutil_getpwnam`, `pam_modutil_search_key`, logging helpers).
- **Integration role:** Runtime policy executor in PAM stack for `session` phase; cooperates with central identity backends by setting local FS quotas at login/session start.
- **Risks:**
  - Mount matching logic is string-based; unusual mount namespaces/bind mounts may produce surprising device selection.
  - If limits are absent in config, module returns `PAM_IGNORE` (easy to misread as success in policy debugging).
  - Existing nonzero quota is preserved unless `overwrite=1`; operationally safe but can mask policy drift.
  - Requires privileges/capabilities for `quotactl`; failures map to `PAM_PERM_DENIED`.
- **Study notes:** Good defensive behavior around parse errors and paired-limit validation reduces partial-quota race/inconsistency risk.

### `sources/base-system/linux-pam/modules/pam_setquota/tst-pam_setquota`
- **Purpose:** Minimal shell test wrapper to verify module can be dynamically loaded.
- **Important symbols/configuration:** Calls `../../tests/tst-dlopen .libs/pam_setquota.so`.
- **Dependencies:** Build artifact path `.libs/pam_setquota.so` and shared test helper script.
- **Integration role:** Smoke test in module test suite; validates linker/export correctness rather than functional quota behavior.
- **Risks:** Does not exercise option parsing or `quotactl` paths; only catches load-time issues.
- **Study notes:** Complements `module.map` ABI control by ensuring resulting `.so` is loadable.

