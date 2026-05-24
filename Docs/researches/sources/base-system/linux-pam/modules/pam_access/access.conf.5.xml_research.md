# Research: sources/base-system/linux-pam/modules/pam_access/access.conf.5.xml

Source group: `group-003717-9b2574718a6d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/linux-pam/modules/pam_access/README.xml`
- **Purpose**: DocBook wrapper for module README output; it assembles content from manpage XML sources rather than duplicating text.
- **Important symbols/config**: Uses `xi:include` + `xpointer` IDs (`pam_access-name`, `pam_access-description`, `pam_access-options`, `access.conf-examples`).
- **Dependencies**: Depends on `pam_access.8.xml` and `access.conf.5.xml` ID stability; breakage in referenced IDs will break generated docs.
- **Integration role**: Consumed by Meson `custom_target` to generate `README.html` then `pam_access.txt` installable docs.
- **Risks**: Tight coupling to XML IDs; silent doc drift if source sections change semantics.
- **Study notes**: This file is composition-only; authoritative content lives in the included man XML files.

## FILE: `sources/base-system/linux-pam/modules/pam_access/access.conf`
- **Purpose**: Shipped example/default access policy file for `pam_access`.
- **Important symbols/config**: Rule format `permission:users:origins`; `+` allow, `-` deny; first matching rule wins; supports `EXCEPT`, `ALL`, `LOCAL`, netgroups, optional `fieldsep` behavior note.
- **Dependencies**: Parsed by `pam_access.c` with separators controlled by module args (`fieldsep`, `listsep`).
- **Integration role**: Installed as vendor config by Meson for `pam_access`; serves as baseline policy template.
- **Risks**: Rule ordering errors can over-allow/deny; commented examples may be copied without understanding precedence.
- **Study notes**: Contains practical examples for tty, host/IP, CIDR-like and netgroup matching; useful for test case design.

## FILE: `sources/base-system/linux-pam/modules/pam_access/access.conf.5.xml`
- **Purpose**: Formal manpage for access table syntax and semantics.
- **Important symbols/config**: Defines accepted tuple types (user/group vs host/netmask/tty/display/service), token semantics (`ALL`, `LOCAL`, `EXCEPT`), bracketed group syntax `(group)` / `(gid)`, separator behavior note.
- **Dependencies**: Linked from `pam_access.8.xml` and included in README via XInclude; rendered by xsltproc in build.
- **Integration role**: Canonical operator-facing specification for `access.conf`.
- **Risks**: Operational confusion if admins mix default separators with `listsep` override; notes explicitly warn about spaces around `:`.
- **Study notes**: Good source for edge-case behavior (loopback treated as network, IPv6 link-local interface requirement, FQHN recommendation).

## FILE: `sources/base-system/linux-pam/modules/pam_access/meson.build`
- **Purpose**: Generic per-module build/install recipe used by all PAM modules, including `pam_access`.
- **Important symbols/config**: `module = fs.name(...)`; builds `shared_module`; applies linker version script (`module.map`); runs XML validation (`xmllint`) and man/doc generation (`xsltproc`).
- **Dependencies**: For `pam_access`, base deps are `libpam_internal_dep` and `libpam_dep`; docs depend on DocBook toolchain.
- **Integration role**: For `pam_access` specifically, adds `access.conf.5` manpage and installs `access.conf` to vendor security config dir.
- **Risks**: Build/doc pipeline depends on external tools and correct XML schema; version script mismatch can break exported PAM ABI symbols.
- **Study notes**: This file explains why `README.xml` exists (converted to installed module text docs) and where default config/manpages are installed.

## FILE: `sources/base-system/linux-pam/modules/pam_access/module.map`
- **Purpose**: Symbol visibility/ABI control for the shared module.
- **Important symbols/config**: Exports PAM service entrypoints only: `pam_sm_authenticate`, `pam_sm_acct_mgmt`, `pam_sm_chauthtok`, `pam_sm_open_session`, `pam_sm_close_session`, `pam_sm_setcred`; `local: *;` hides everything else.
- **Dependencies**: Consumed by linker via Meson `-Wl,--version-script=...`.
- **Integration role**: Ensures module exposes the standard PAM hooks expected by libpam.
- **Risks**: Missing/extra exports can cause load/runtime hook failures.
- **Study notes**: Matches function set implemented in `pam_access.c`.

## FILE: `sources/base-system/linux-pam/modules/pam_access/pam_access.8.xml`
- **Purpose**: Module manpage documenting behavior, options, return values, and file locations.
- **Important symbols/config**: Options `accessfile=`, `debug`, `noaudit`, `nodefgroup`, `nodns`, `quiet_log`, `fieldsep=`, `listsep=`; explains default config fallback and `access.d` merge behavior.
- **Dependencies**: References `access.conf(5)` and PAM core manpages; reused by `README.xml`.
- **Integration role**: Operator contract for configuring module invocation in PAM stacks.
- **Risks**: Misuse of separator options can invalidate parsing expectations; `nodns` changes hostname-token behavior to IP-only matching.
- **Study notes**: Confirms module provides all PAM types, though `setcred` is effectively no-op (`PAM_IGNORE`).

## FILE: `sources/base-system/linux-pam/modules/pam_access/pam_access.c`
- **Purpose**: Core enforcement engine for access control decisions in all PAM hook types.
- **Important symbols/config**:
  - `struct login_info` carries user/origin/options/state.
  - `parse_args()` parses module options (`fieldsep`, `listsep`, `accessfile`, `nodefgroup`, `nodns`, etc.).
  - `login_access()` scans rules linearly, first-match semantics.
  - Matching pipeline: `list_match()` with `EXCEPT`, `user_match()`, `from_match()`, `remote_match()`, `network_netmask_match()`.
  - Optional audit on denials (`HAVE_LIBAUDIT`) unless `noaudit`.
  - Fallback chain: `/etc/security/access.conf` (or vendor fallback) then `access.d/*.conf` with override + lexical ordering logic.
- **Dependencies**: PAM APIs, pam_modutil group/user helpers, libc resolver/network APIs (`getaddrinfo`, `getnameinfo`, `inet_pton`), optional `libaudit`, filesystem/glob/stat.
- **Integration role**: Entrypoints `pam_sm_*` all call `pam_access()` (except `pam_sm_setcred` returns `PAM_IGNORE`), making this module usable in auth/account/password/session stacks.
- **Risks**:
  - Subtle parser behavior when custom separators are used.
  - DNS/hostname resolution can affect access outcomes unless `nodns`.
  - Complex matching (`EXCEPT`, netgroups, mixed IPv4/IPv6, netmask conversions) is error-prone in policy authoring.
  - Denial logging can be suppressed by `quiet_log`, reducing observability.
- **Study notes**: Good targets for focused tests are first-match precedence, `LOCAL` semantics, vendor-vs-etc `access.d` precedence, and CIDR/netmask matching edge cases.

## FILE: `sources/base-system/linux-pam/modules/pam_access/tst-pam_access`
- **Purpose**: Minimal smoke test script.
- **Important symbols/config**: Runs `../../tests/tst-dlopen .libs/pam_access.so`.
- **Dependencies**: Requires built shared object in `.libs` and common `tst-dlopen` helper.
- **Integration role**: Verifies module can be dynamically loaded (basic ABI/build sanity).
- **Risks**: Does not validate policy logic or option semantics; only catches gross load/link issues.
- **Study notes**: Complement with behavioral tests around rule parsing/matching for real coverage.

