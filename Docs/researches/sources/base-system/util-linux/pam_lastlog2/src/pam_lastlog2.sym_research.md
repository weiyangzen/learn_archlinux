# Research: sources/base-system/util-linux/pam_lastlog2/src/pam_lastlog2.sym

Source group: `group-009286-97e10a954269`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/util-linux/pam_lastlog2/src/Makemodule.am`

**Purpose**
Build recipe for the `pam_lastlog2` PAM module as a shared loadable module in util-linux’s autotools setup.

**Important symbols/configuration**
- `securelib_exec_LTLIBRARIES += pam_lastlog2.la`: installs/builds module target.
- `pam_lastlog2_la_SOURCES`: single implementation file `pam_lastlog2.c`.
- `EXTRA_pam_lastlog2_la_DEPENDENCIES`: ties linker-version-script symbol file into build deps.
- `pam_lastlog2_la_CFLAGS`:
  - base `$(AM_CFLAGS)`, `$(SOLIB_CFLAGS)`
  - include path `-I$(ul_liblastlog2_incdir)` for `lastlog2.h`.
- `pam_lastlog2_la_LIBADD = liblastlog2.la -lpam`: hard dependency on internal lastlog2 library + system PAM.
- `pam_lastlog2_la_LDFLAGS = $(SOLIB_LDFLAGS) -module -avoid-version -shared`: produces plugin-style `.so`.
- `if HAVE_VSCRIPT ... pam_lastlog2.sym`: applies symbol export restriction when supported.
- `EXTRA_DIST`: ensures `pam_lastlog2.sym` is shipped in release tarballs.

**Dependencies**
- Build system macros/vars: `SOLIB_*`, `VSCRIPT_LDFLAGS`, `ul_liblastlog2_incdir`.
- Link-time: `liblastlog2`, `libpam`.

**Integration role**
Connects PAM module source with util-linux shared-library build conventions and optional symbol visibility control.

**Risks**
- If `HAVE_VSCRIPT` is off, symbol exports may be broader than intended.
- Incorrect `ul_liblastlog2_incdir` or `liblastlog2.la` wiring breaks compile/link.

**Study notes**
- Compare with other util-linux PAM module `Makemodule.am` files to confirm consistent hardening/visibility flags.
- Verify install destination for `securelib_exec_LTLIBRARIES` in top-level autotools config.

---

## `sources/base-system/util-linux/pam_lastlog2/src/pam_lastlog2.c`

**Purpose**
Implements PAM session module behavior:
1. optionally display previous login (`Last login: ...`) at session open,
2. write current login event to lastlog2 database.

**Important symbols/configuration**
- Flags:
  - `LASTLOG2_DEBUG` for syslog debug output.
  - `LASTLOG2_QUIET` to suppress user-facing message/log noise.
- Global DB path:
  - `static const char *lastlog2_path = LL2_DEFAULT_DATABASE;`
  - overridable via module arg `database=...`.
- Argument parser `_pam_parse_args(...)` supports:
  - `debug`, `silent`, `database=...`, `silent_if=svc1,svc2`.
  - `silent_if` uses `PAM_SERVICE` and `check_in_list`.
- Core flow in `pam_sm_open_session(...)`:
  - parse args → fetch/validate `PAM_USER` → `pam_modutil_getpwnam` existence check
  - `show_lastlogin(...)`
  - `write_login_data(...)`
- Data write path (`write_login_data`):
  - gathers `PAM_TTY`, strips `/dev/`
  - fallback to `XDG_VTNR` for console tty derivation
  - host source preference: `PAM_RHOST`, then `PAM_XDISPLAY`
  - writes via `ll2_write_entry(...)`.
- Data read path (`show_lastlogin`):
  - `ll2_read_entry(...)`, handles `ENOENT` DB-missing as non-fatal
  - formats timestamp with `localtime_r` + `strftime`
  - emits message with `pam_info`.
- Other PAM entry points:
  - `pam_sm_authenticate`, `pam_sm_setcred`, `pam_sm_acct_mgmt` return `PAM_IGNORE`
  - `pam_sm_close_session` returns `PAM_SUCCESS`.

**Dependencies**
- PAM headers/APIs: `pam_get_item`, `pam_getenv`, `pam_info`, `pam_syslog`, `pam_modutil_getpwnam`.
- util-linux helpers: `lastlog2.h` (`ll2_* context/read/write`), `strutils.h` (`ul_startswith`).
- libc/time/syslog functions.

**Integration role**
Acts as a PAM session plugin (`open_session` hook) that bridges PAM runtime context to util-linux `lastlog2` storage, providing both UX (last login banner) and audit/accounting update.

**Risks**
- `lastlog2_path` is a global mutable pointer set from args; module-level global state could be surprising if reused across contexts.
- `atoi(XDG_VTNR)` is permissive; malformed values collapse to 0 (ignored), but no strict validation/logging.
- Database read/write failures return `PAM_SYSTEM_ERR` (except missing DB on read), which can affect session success depending on PAM stack control flags.
- `show_lastlogin` message content depends on untrusted PAM-provided strings (`rhost`, `tty`); mostly display risk (format is fixed, so no format-string risk).

**Study notes**
- Inspect `lastlog2` library semantics (`ll2_*`) for locking, file format, error ownership, and concurrency guarantees.
- Verify expected PAM stack control usage (`optional` vs `required`) to understand operational impact of `PAM_SYSTEM_ERR`.
- Check how `LL2_DEFAULT_DATABASE` is defined and whether distro patches alter path/permissions.

---

## `sources/base-system/util-linux/pam_lastlog2/src/pam_lastlog2.sym`

**Purpose**
Linker version script controlling exported symbols from module shared object.

**Important symbols/configuration**
- `global`: only PAM module entry points exported:
  - `pam_sm_acct_mgmt`
  - `pam_sm_authenticate`
  - `pam_sm_close_session`
  - `pam_sm_open_session`
  - `pam_sm_setcred`
- `local: *;`: hides all other symbols.

**Dependencies**
- Used when build enables `HAVE_VSCRIPT` and passes file via `VSCRIPT_LDFLAGS`.

**Integration role**
Enforces minimal ABI surface for PAM loader compatibility and reduces accidental symbol leakage/collisions.

**Risks**
- Missing required PAM symbol in this list would make module unusable for that hook.
- If version-script support is unavailable, visibility hardening is not applied.

**Study notes**
- Confirm generated `.so` export table with `nm -D` in environments with and without `HAVE_VSCRIPT`.
- Keep this file in sync with any future added PAM service functions.

