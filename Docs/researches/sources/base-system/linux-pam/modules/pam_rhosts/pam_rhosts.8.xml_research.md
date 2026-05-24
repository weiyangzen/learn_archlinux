# Research: sources/base-system/linux-pam/modules/pam_rhosts/pam_rhosts.8.xml

Source group: `group-003744-a42778b412b3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/linux-pam/modules/pam_rhosts/README.xml`

- **Purpose**: DocBook wrapper for module documentation; builds a readable README by reusing sections from the manpage XML (`pam_rhosts.8.xml`) via XInclude/XPointer.
- **Important symbols/config**:
  - `<xi:include ... xpointer(id("...")/*)>` pulls specific manpage sections: name, description, options, examples, author.
- **Dependencies**:
  - Depends on IDs existing in `pam_rhosts.8.xml`.
  - Build tooling later uses `xsltproc`/DocBook pipeline to render HTML/text.
- **Integration role**:
  - Keeps README and manpage content synchronized from one source of truth.
- **Risks**:
  - If referenced XML IDs change/remove, README generation breaks or silently drops sections.
- **Study notes**:
  - Good example of DRY documentation architecture in Linux-PAM modules.

## FILE: `sources/base-system/linux-pam/modules/pam_rhosts/meson.build`

- **Purpose**: Shared per-module Meson recipe used in each PAM module directory; compiles module `.so`, docs, optional helpers/config installs, and tests.
- **Important symbols/config**:
  - `module = fs.name(meson.current_source_dir())` drives all conditionals.
  - For `pam_rhosts`: build is skipped with `subdir_done()` unless both `HAVE_RUSEROK` and `HAVE_RUSEROK_AF` are set.
  - `module.map` is enforced with linker version script (`-Wl,--version-script=...`).
  - Man/README build uses `xmllint --xinclude` + `xsltproc`.
- **Dependencies**:
  - Core deps: `libpam_internal_dep`, `libpam_dep`.
  - Toolchain deps: xmllint/xsltproc + DocBook assets.
  - Many optional deps for other modules are present but not used by `pam_rhosts`.
- **Integration role**:
  - Standardizes module build/install/test behavior across Linux-PAM modules.
  - Installs docs to `docdir/modules` and manpages to sectioned `mandir`.
- **Risks**:
  - `pam_rhosts` hard-gated on both ruser APIs; portability impact on platforms lacking one symbol.
  - Centralized file is high blast-radius; changes can affect many modules at once.
- **Study notes**:
  - Read this as a framework template; only some branches apply per module directory.

## FILE: `sources/base-system/linux-pam/modules/pam_rhosts/module.map`

- **Purpose**: ELF symbol export map for the PAM shared module.
- **Important symbols/config**:
  - Exports only `pam_sm_authenticate` and `pam_sm_setcred`.
  - `local: *;` hides all other symbols.
- **Dependencies**:
  - Consumed by linker through Meson `link_args`.
- **Integration role**:
  - Enforces stable, minimal ABI surface expected by PAM loader.
- **Risks**:
  - Missing required entry points would break runtime loading; extra exports are intentionally prevented.
- **Study notes**:
  - Confirms module type footprint: auth + setcred hooks only.

## FILE: `sources/base-system/linux-pam/modules/pam_rhosts/pam_rhosts.8.xml`

- **Purpose**: Canonical manpage for `pam_rhosts`.
- **Important symbols/config**:
  - Describes options: `debug`, `silent` (and behavior), `superuser=account`.
  - Requires PAM items `PAM_RUSER` and `PAM_RHOST` to be set by caller.
  - Return values documented: `PAM_AUTH_ERR`, `PAM_USER_UNKNOWN`.
  - Declares only `auth` module type.
- **Dependencies**:
  - Semantic dependency on classic host trust files: `/etc/hosts.equiv`, `~/.rhosts`.
  - Ties into PAM stack configuration (`/etc/pam.d/*` example for `rsh`).
- **Integration role**:
  - Operator-facing contract for semantics and deployment.
  - Source for both man output and README fragments.
- **Risks**:
  - Trust model is legacy and host-based; inherently weaker than modern cryptographic auth.
  - Typo/wording issues in docs (minor editorial roughness) can confuse readers but do not change code behavior.
- **Study notes**:
  - Use this with code side-by-side to verify option parsing and logged outcomes.

## FILE: `sources/base-system/linux-pam/modules/pam_rhosts/pam_rhosts.c`

- **Purpose**: Implements `pam_rhosts` authentication using libc `ruserok`/`ruserok_af`.
- **Important symbols/config**:
  - Entry points: `pam_sm_authenticate`, `pam_sm_setcred`.
  - Option parsing:
    - `debug` enables verbose logging.
    - `silent` and alias `suppress` mute informative logs.
    - `superuser=<account>` treats that local account as root-equivalent for trust checks.
  - Fetches PAM context:
    - `PAM_RHOST` via `pam_get_item`.
    - `PAM_RUSER` via `pam_get_item`.
    - local user via `pam_get_user`.
  - Rootness decision:
    - Either matches `superuser=...`, or resolves passwd entry and checks `pw_uid == 0`.
  - Auth check:
    - `ruserok_af(..., PF_UNSPEC)` when available, else `ruserok(...)`.
- **Dependencies**:
  - PAM APIs (`pam_get_item`, `pam_get_user`, `pam_modutil_getpwnam`, `pam_syslog`).
  - libc/net auth APIs (`ruserok`/`ruserok_af`), passwd DB, syslog.
  - Compile-time feature macro `HAVE_RUSEROK_AF`.
- **Integration role**:
  - Called in PAM `auth` phase for remote-login style services that pre-populate remote identity items.
  - `pam_sm_setcred` is no-op success, preserving compatibility with PAM control flow.
- **Risks**:
  - Security model depends on `.rhosts`/`hosts.equiv` trust; vulnerable to hostname/IP trust weaknesses.
  - Requires caller to set `PAM_RHOST`/`PAM_RUSER`; absent values fail auth.
  - Unknown local user returns `PAM_USER_UNKNOWN`; may affect stack behavior depending on control flags.
- **Study notes**:
  - Behavior is intentionally thin wrapper over libc trust decision; PAM module mainly handles context extraction, policy toggles, and logging.

## FILE: `sources/base-system/linux-pam/modules/pam_rhosts/tst-pam_rhosts`

- **Purpose**: Minimal shell test wrapper to ensure module shared object can be dlopened.
- **Important symbols/config**:
  - Executes `../../tests/tst-dlopen .libs/pam_rhosts.so`.
- **Dependencies**:
  - Relies on external `tst-dlopen` helper and `.libs` output layout.
- **Integration role**:
  - Sanity smoke-test for loadability (not functional auth logic).
- **Risks**:
  - Path/layout assumptions (`.libs`) may be build-system-specific.
  - Does not validate option handling or real authentication outcomes.
- **Study notes**:
  - Pair with Meson `test('dlopen ' + module, ...)` for current in-tree test strategy context.

