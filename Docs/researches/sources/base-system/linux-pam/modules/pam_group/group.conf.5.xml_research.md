# Research: sources/base-system/linux-pam/modules/pam_group/group.conf.5.xml

Source group: `group-003729-fb5c4ae7fa24`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/linux-pam/modules/pam_group/README.xml`
- **Purpose:** DocBook wrapper for module README output; assembles content via XInclude instead of duplicating text.
- **Important symbols/config:** Pulls title/description from `pam_group.8.xml` and examples from `group.conf.5.xml`.
- **Dependencies:** DocBook/XInclude processing in build (`xsltproc` pipeline from `meson.build`).
- **Integration role:** Source for generated `README.html` then converted to module text docs.
- **Risks:** If referenced XML IDs change, includes break silently at doc-generation time.
- **Study notes:** This file is composition-only; authoritative semantics live in the referenced manpage XMLs.

### FILE: `sources/base-system/linux-pam/modules/pam_group/group.conf`
- **Purpose:** Sample/default config and syntax guide for `pam_group` rules.
- **Important symbols/config:** Rule format `services;ttys;users;times;groups`; supports `!`, `&`, `|`, wildcard `*`; user field examples include `%admin`.
- **Dependencies:** Consumed by runtime parser in `pam_group.c`; installed as vendor config by Meson.
- **Integration role:** Operational policy file deciding when supplementary groups are granted.
- **Risks:** File itself warns about `setgid` persistence abuse if writable filesystems are not `nosuid`; mis-specified broad rules can over-grant access.
- **Study notes:** Comments mention netgroup support constraints; verify against actual parser behavior in C code when auditing policy correctness.

### FILE: `sources/base-system/linux-pam/modules/pam_group/group.conf.5.xml`
- **Purpose:** Manpage source documenting `group.conf` semantics and examples.
- **Important symbols/config:** Defines `%` (UNIX group) and `@` (netgroup) prefixes; explains day tokens `Mo..Su`, `Wk`, `Wd`, `Al`; rule activation requires service+tty+user match.
- **Dependencies:** Built to `group.conf.5` via `xmllint` + `xsltproc`.
- **Integration role:** Primary operator-facing contract for configuring `pam_group`.
- **Risks:** Documentation drift from parser implementation can mislead admins.
- **Study notes:** Includes richer user-field semantics than plain sample config comments; treat this as normative doc alongside code.

### FILE: `sources/base-system/linux-pam/modules/pam_group/meson.build`
- **Purpose:** Generic per-module build/install recipe used by `pam_group` subdir.
- **Important symbols/config:** Builds shared module with version script `module.map`; for `pam_group` adds `group.conf.5` manpage and installs `group.conf` to `vendor_sconfigdir`.
- **Dependencies:** `libpam_internal_dep`, `libpam_dep`, doc toolchain (`xmllint`, `xsltproc`), linker version-script support.
- **Integration role:** Ensures binary, docs, and config are packaged consistently; README generation uses `README.xml`.
- **Risks:** Build logic is cross-module; unintended edits can affect many PAM modules, not just `pam_group`.
- **Study notes:** `README.xml` -> `README.html` -> `pam_group.txt` conversion is part of installable docs path.

### FILE: `sources/base-system/linux-pam/modules/pam_group/module.map`
- **Purpose:** ELF symbol visibility control for the module shared object.
- **Important symbols/config:** Exports only `pam_sm_authenticate` and `pam_sm_setcred`; all else local.
- **Dependencies:** Used by linker arg `--version-script=module.map`.
- **Integration role:** Enforces PAM plugin ABI surface and reduces accidental symbol leakage.
- **Risks:** Missing/incorrect exported symbols would break PAM loader compatibility.
- **Study notes:** Confirms module type entry points expected by PAM stack.

### FILE: `sources/base-system/linux-pam/modules/pam_group/pam_group.8.xml`
- **Purpose:** Manpage source for `pam_group.so` behavior and return codes.
- **Important symbols/config:** No module options; effective in `auth` type via credential-setting path; config path `/etc/security/group.conf` with vendor fallback conditional.
- **Dependencies:** References `group.conf(5)`, `pam.d(5)`, `pam(8)`.
- **Integration role:** Documents runtime semantics, especially security caveat around `setgid` binaries and `nosuid`.
- **Risks:** Operators may underestimate filesystem mount requirements; module can become privilege-escalation aid if misused.
- **Study notes:** Return-code table maps directly to branches in `pam_group.c` (`PAM_IGNORE`, `PAM_ABORT`, `PAM_CRED_ERR`, etc.).

### FILE: `sources/base-system/linux-pam/modules/pam_group/pam_group.c`
- **Purpose:** PAM module implementation that conditionally adds supplementary groups during credential establishment.
- **Important symbols/config:**
  - Entry points: `pam_sm_authenticate` (returns `PAM_IGNORE`), `pam_sm_setcred` (main logic path).
  - Config paths: `PAM_GROUP_CONF` and optional `VENDOR_PAM_GROUP_CONF` fallback if `/etc/security/group.conf` missing.
  - Parser/evaluator: `read_field`, `logic_field`, `is_same`, `check_time`, `mkgrplist`, `check_account`.
  - Uses `setgroups()` to apply final group list.
- **Dependencies:** PAM APIs (`pam_get_item`, `pam_get_user`, `pam_set_item`), PAM util helpers (`pam_modutil_getgrnam`, user-in-group check), optional `innetgr`, libc time/group/syscalls.
- **Integration role:** Hooked in PAM `auth` stack but does work in setcred phase (`PAM_ESTABLISH_CRED`/`PAM_REINITIALIZE_CRED` only).
- **Risks:**
  - Security model depends on `nosuid` writable filesystems (explicitly documented).
  - `check_time()` logs malformed times then returns `TRUE`, which can make broken time expressions pass.
  - No deduplication of accumulated gids before `setgroups()`.
  - Netgroup handling only when user field starts with `@` and is passed directly to `innetgr`; no logical expression parsing in that case.
  - Requires privilege to call `setgroups`; failure yields `PAM_CRED_ERR`.
- **Study notes:** Field parsing normalizes whitespace/comments and supports line continuation `\` newline; tty path is normalized to basename before matching.

### FILE: `sources/base-system/linux-pam/modules/pam_group/tst-pam_group`
- **Purpose:** Minimal shell test wrapper to verify module can be dynamically loaded.
- **Important symbols/config:** Calls shared test helper `../../tests/tst-dlopen .libs/pam_group.so`.
- **Dependencies:** Build artifact `.libs/pam_group.so` and shared test harness script/binary.
- **Integration role:** Smoke test for linkage/loader correctness, not functional rule evaluation.
- **Risks:** Very low coverage; does not validate parsing, policy logic, or `setgroups` behavior.
- **Study notes:** Useful as packaging sanity check only; deeper behavior tests would need PAM stack simulation and config fixtures.

