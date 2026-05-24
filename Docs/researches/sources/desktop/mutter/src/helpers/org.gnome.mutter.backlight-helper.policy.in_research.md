# Research: sources/desktop/mutter/src/helpers/org.gnome.mutter.backlight-helper.policy.in

Source group: `group-011648-1fffc83d3770`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/mutter/src/helpers/meson.build`

**Purpose**
- Builds and installs Mutter’s privileged backlight helper and its PolicyKit action metadata.

**Important symbols/config**
- `helpers_cdata` with `libexecdir` substitution is used by `configure_file(...)`.
- Policy template `org.gnome.mutter.backlight-helper.policy.in` is rendered to `.policy` and installed to `$(datadir)/polkit-1/actions`.
- `executable('mutter-backlight-helper', ...)` builds from `meta-backlight-helper.c`.
- Helper binary is installed to `libexecdir` with `install: true`; `install_rpath: pkglibdir`; includes `top_includepath`.

**Dependencies**
- Meson build system primitives (`configuration_data`, `configure_file`, `executable`).
- Runtime dependency chain implied: Polkit action file + installed helper path must match.

**Integration role**
- Connects build/install artifacts so Polkit can authorize launching `mutter-backlight-helper` at the configured absolute path.

**Risks**
- If `libexecdir` or install paths diverge from runtime expectations, Polkit exec annotation will point to a non-existent helper.
- `install_rpath: pkglibdir` may be unnecessary or fragile if runtime linker paths differ across distros.

**Study notes**
- Validate final installed `.policy` contains the resolved helper path and matches actual binary location.
- Compare packaging overrides for `libexecdir/datadir` in distro builds.

---

## `sources/desktop/mutter/src/helpers/meta-backlight-helper.c`

**Purpose**
- Small root-only Linux helper that writes a requested brightness value to `/sys/class/backlight/<device>/brightness` after validating the requested device path against canonical sysfs entries.

**Important symbols/config**
- Exit codes:
  - `GSD_BACKLIGHT_HELPER_EXIT_CODE_SUCCESS` = `0`
  - `..._FAILED` = `1`
  - `..._ARGUMENTS_INVALID` = `3`
  - `..._INVALID_USER` = `4`
- Hard Linux gate: `#ifndef __linux__ #error ...`.
- CLI contract: `device brightness` (exactly 2 args after program name).
- Security check: requires both `getuid()==0` and `geteuid()==0`.
- Device validation loop:
  - enumerates `/sys/class/backlight`
  - resolves each candidate with `realpath`
  - compares to caller-provided `device`
  - writes brightness only on exact match.

**Dependencies**
- Linux sysfs backlight interface (`/sys/class/backlight`).
- libc/POSIX APIs: `opendir/readdir/realpath/open/write/close`, `strtol`, errno reporting.
- Intended to be invoked through Polkit rule from the companion policy file.

**Integration role**
- Privileged endpoint used by desktop stack (Mutter/related components) to apply brightness changes without giving full root access to callers.

**Risks**
- Input parsing only checks `errno` from `strtol`; it does not reject trailing garbage (`"10abc"` may parse as `10`).
- No range validation against `max_brightness`; invalid values rely on kernel/sysfs write behavior.
- Fixed buffer (`tmp[512]`) plus `strcat` is bounded by prior `snprintf` reserve logic, but still brittle and easy to regress.
- Error strings and macro names still reference `gsd` (historical copy), which can confuse maintenance/observability.
- Requires root real+effective UID; if invocation model changes (setuid/pkexec nuances), this strict check could break valid flows.

**Study notes**
- Verify caller passes canonical absolute device paths matching `realpath` output.
- Check higher-level code for pre-validation of brightness range and argument normalization.
- Review kernel behavior for out-of-range writes to backlight sysfs attributes on target hardware.

---

## `sources/desktop/mutter/src/helpers/org.gnome.mutter.backlight-helper.policy.in`

**Purpose**
- PolicyKit action definition allowing active local users to run the backlight helper without password prompts.

**Important symbols/config**
- Action ID: `org.gnome.mutter.backlight-helper`.
- Defaults:
  - `allow_any=no`
  - `allow_inactive=no`
  - `allow_active=yes`
- Exec binding:
  - `org.freedesktop.policykit.exec.path` = `@libexecdir@/mutter-backlight-helper` (Meson-substituted).

**Dependencies**
- Polkit policy engine and DTD (`policyconfig` format).
- Build-time substitution of `@libexecdir@` from Meson configuration.

**Integration role**
- Authorization layer that maps user session state to permission for privileged brightness writes, tied directly to helper binary path.

**Risks**
- If helper path substitution is wrong, policy action exists but cannot execute intended binary.
- Policy grants active users broad access to brightness modification; acceptable by design, but worth auditing in multi-seat/shared environments.

**Study notes**
- Confirm action ID matches the exact ID used by invoking code.
- Verify installed XML under `polkit-1/actions` is syntactically valid and includes resolved `exec.path`.

