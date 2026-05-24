# Research: sources/base-system/openssh-portable/contrib/gnome-ssh-askpass2.c

Source group: `group-004276-1c751d71ea21`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/openssh-portable/contrib/Makefile`
- **Purpose:** Builds optional `gnome-ssh-askpass` helper variants for different GNOME/GTK generations.
- **Important symbols/config:** `PKG_CONFIG`, targets `gnome-ssh-askpass1..4`, `clean`.
- **Dependencies:**  
  - v1: `gnome-config`, `gnome`, `gnomeui`  
  - v2: `pkg-config gtk+-2.0 x11`  
  - v3: `pkg-config gtk+-3.0 x11`  
  - v4: `pkg-config gcr-4 gio-2.0`
- **Integration role:** Local contrib build entrypoint; not core daemon/client build logic.
- **Risks:** `all` help text has typo (`gnome-ssk-askpass3`); `clean` omits `gnome-ssh-askpass4`, so stale binary can remain.
- **Study notes:** Shows migration path from old GNOME APIs to GTK2/GTK3 and then GCR-based prompting.

### `sources/base-system/openssh-portable/contrib/README`
- **Purpose:** Index of contrib tools/patches and external add-ons.
- **Important symbols/config:** Lists `ssh-copy-id`, `gnome-ssh-askpass[1234]`, PAM examples, `findssl.sh`, and packaging subdirs.
- **Dependencies:** Documentation-level references to external projects (`connect.c`, x11-ssh-askpass).
- **Integration role:** Orientation doc for non-core utilities distributed with OpenSSH source.
- **Risks:** Contains historical links and references that may be stale; not authoritative for current support guarantees.
- **Study notes:** Useful map for prioritizing which contrib artifacts are maintained in-tree vs externally.

### `sources/base-system/openssh-portable/contrib/findssl.sh`
- **Purpose:** Diagnose OpenSSL header/library mismatch by enumerating candidate headers/libs and printing version IDs.
- **Important symbols/config:** `CC=gcc`, `STATIC=-static`, `DEFAULT_LIBPATH`, `LIBPATH/LD_LIBRARY_PATH/LIBRARY_PATH`, temp `conftest.c`, fallback `which()` impl, logs to `findssl.log`.
- **Dependencies:** `sh`, `awk`, `find`/`locate`, compiler toolchain, linkable `libcrypto`, runtime symbol `SSLeay()`.
- **Integration role:** Troubleshooting helper run manually after `configure` mismatch errors.
- **Risks:** Full-filesystem `find /` can be expensive; behavior depends on `locate` database freshness; static linking may fail on modern systems; symbol/API assumptions are legacy-sensitive.
- **Study notes:** Good example of portable shell diagnostics with dynamic environment path manipulation and compile/run probing.

### `sources/base-system/openssh-portable/contrib/gnome-ssh-askpass1.c`
- **Purpose:** GNOME 1-era GUI askpass program for passphrase entry.
- **Important symbols/config:** `passphrase_dialog()`, `report_failed_grab()`, env flags `GNOME_SSH_ASKPASS_GRAB_SERVER`, `GNOME_SSH_ASKPASS_GRAB_POINTER`; prints passphrase to stdout on OK.
- **Dependencies:** `gnome.h`, GTK/GDK legacy APIs, X11 grabs (`XGrabServer`, `gdk_keyboard_grab`, optional pointer grab).
- **Integration role:** Invoked via `SSH_ASKPASS` by tools like `ssh-add < /dev/null`.
- **Risks:** Legacy/deprecated toolkit APIs; aggressive grab behavior can fail and blocks UX; passphrase zeroing relies on widget-managed memory and may not fully guarantee secret erasure.
- **Study notes:** Baseline implementation that later variants modernize while keeping the same CLI/STDOUT contract.

### `sources/base-system/openssh-portable/contrib/gnome-ssh-askpass2.c`
- **Purpose:** GTK2-based askpass with improved prompt modes and configurable colors.
- **Important symbols/config:** `PROMPT_ENTRY/CONFIRM/NONE`; `SSH_ASKPASS_PROMPT`; `GNOME_SSH_ASKPASS_FG_COLOR` and `...BG_COLOR`; grab retry policy `GRAB_TRIES`/`GRAB_WAIT`.
- **Dependencies:** GTK2, GDK/X11, locale conversion (`g_locale_from_utf8`), Unix `usleep`.
- **Integration role:** Drop-in askpass replacement supporting entry, confirmation, and “none” UI semantics.
- **Risks:** Uses deprecated GTK2 APIs; relies on X11 grab semantics; color parsing rejects invalid env values to stderr only (non-fatal), which may surprise automation.
- **Study notes:** Adds stronger memory handling (`g_strdup` + explicit wipe) and better behavior for non-entry prompt workflows.

### `sources/base-system/openssh-portable/contrib/gnome-ssh-askpass3.c`
- **Purpose:** GTK3-oriented evolution of askpass2 with seat-based input grabbing.
- **Important symbols/config:** Same prompt/color env behavior as v2; grab via `gdk_seat_grab()` with capabilities (`KEYBOARD`, `ALL_POINTING`, `ALL`).
- **Dependencies:** GTK3/GDK3, X11 headers still included, seat/capability APIs.
- **Integration role:** Preferred GTK3-era contrib askpass backend.
- **Risks:** Source still uses old styling functions (`gtk_widget_modify_fg/bg`) and contains stale compile comment referencing GTK2/file2; grab failure path is coarse (“Could not grab input”).
- **Study notes:** Main architectural shift is from separate pointer/keyboard grabs to seat-level grabs, reducing X11-specific branching.

### `sources/base-system/openssh-portable/contrib/gnome-ssh-askpass4.c`
- **Purpose:** Modern GNOME askpass using GCR system prompt service and async GApplication flow.
- **Important symbols/config:** `PromptType`, `PromptState`, async callbacks `prompt_password_done`/`prompt_confirm_done`, `command_line`; env `SSH_ASKPASS_PROMPT`.
- **Dependencies:** `gio-2.0`, `gcr-4`, unstable GCR API (`#define GCR_API_SUBJECT_TO_CHANGE 1`), GLib autoptr cleanup macros.
- **Integration role:** Current contrib path for GNOME environments where shell/system prompter integration is desired.
- **Risks:** Explicitly depends on unstable libgcr features; known fingerprint truncation issue noted in comments; exit-status behavior is subtle due async `g_application_hold/release`.
- **Study notes:** Stronger separation of UI backend from direct GTK dialog code; uses system prompter instead of local window management.

### `sources/base-system/openssh-portable/contrib/ssh-copy-id`
- **Purpose:** Installs local public key(s) to remote `authorized_keys`, with filtering to avoid duplicates.
- **Important symbols/config:**  
  - Key source: `ssh-add -L` preferred, fallback latest `~/.ssh/id*.pub` (excluding cert pub).  
  - Options: `-i -f -n -s -t -F -o -p -x`.  
  - Core funcs: `use_id_file`, `filter_ids`, `populate_new_ids`, `installkeys_sh`, `installkeys_via_sftp`.  
  - Temp/safety: per-run `mktemp` scratch dir under `~/.ssh`, restrictive `umask 0177`.
- **Dependencies:** POSIX shell, `ssh`, optionally `sftp`, `ssh-add`, common utils (`grep/sed/tail/cut/wc/mktemp`).
- **Integration role:** Operational utility for bootstrapping pubkey auth; commonly paired with `sshd` and agent workflows.
- **Risks:** Heavy use of `eval` and remote shell command construction increases quoting complexity; behavior varies by remote shell/platform (special handling for NetScreen, OpenWrt, Haiku); concurrent/control-socket cleanup logic is delicate.
- **Study notes:** Mature script with many portability guardrails; key deduplication is done by active auth attempts rather than pure text compare.

### `sources/base-system/openssh-portable/contrib/ssh-copy-id.1`
- **Purpose:** Manual page documenting `ssh-copy-id` behavior, options, and usage patterns.
- **Important symbols/config:** Matches script flags (`-i/-f/-n/-s/-t/-F/-o/-p/-x`), explains default key selection and agent interaction.
- **Dependencies:** `mdoc` man macros; references `ssh(1)`, `ssh-add(1)`, `ssh-agent(1)`, `ssh_config(5)`, `sshd(8)`.
- **Integration role:** User-facing contract/spec for the script.
- **Risks:** Header date (`June 17 2010`) is old relative to script evolution; documentation drift is possible.
- **Study notes:** Valuable for intended semantics, especially option edge behavior and rationale for default key selection.

### `sources/base-system/openssh-portable/contrib/sshd.pam.freebsd`
- **Purpose:** Example PAM service stack for `sshd` on FreeBSD PAM port.
- **Important symbols/config:** `auth/account` via `pam_unix.so`; `password/session` via `pam_permit.so`.
- **Dependencies:** FreeBSD PAM module paths/names.
- **Integration role:** Template config, not necessarily production-hardening baseline.
- **Risks:** `pam_permit.so` for password/session is permissive; may be too open for stricter deployments.
- **Study notes:** Minimal compatibility-oriented sample rather than policy-rich security profile.

### `sources/base-system/openssh-portable/contrib/sshd.pam.generic`
- **Purpose:** Generic Linux-style PAM example for `sshd`.
- **Important symbols/config:** Uses `/lib/security/pam_unix.so`, `pam_nologin.so`, `pam_cracklib.so`, `pam_limits.so`; includes `shadow`, `nodelay`, `nullok`, `use_authtok`.
- **Dependencies:** Classic PAM module layout and options.
- **Integration role:** Starting template for systems needing manual PAM stack setup.
- **Risks:** Hardcoded legacy module paths/options may not match modern distro layouts or preferred modules (e.g., cracklib replacements); insecure if copied blindly.
- **Study notes:** Treat as historical reference; adapt to distro-specific PAM conventions before use.

