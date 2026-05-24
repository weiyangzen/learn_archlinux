# Research: sources/desktop/sddm/data/scripts/wayland-session

Source group: `group-017520-0f6ff3d60b2c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/sddm/data/scripts/Xsession`

**Purpose**
- User-side X11 session bootstrap for SDDM.
- Imports shell/login environment, system/user X init hooks, X resources, optional user session scripts, then launches the selected desktop session command.

**Important symbols / configuration**
- `SDDM_XSESSION_PROFILE_READ`: recursion guard to avoid infinite relaunch while re-entering as login shell.
- `SHELL`: dispatches behavior for `bash/zsh`, `csh/tcsh`, `fish`, fallback POSIX shell.
- X profile hooks: `/etc/xprofile`, `/usr/local/etc/xprofile`, `~/.xprofile`.
- X init hooks: `/etc/X11/xinit/xinitrc.d/*` (sourced if executable).
- Xsession hook vars expected by `/etc/X11/Xsession.d/*` scripts:
  - `OPTIONFILE=/etc/X11/Xsession.options`
  - `USERXSESSION=~/.xsession`
  - `USERXSESSIONRC=~/.xsessionrc`
  - `ALTUSERXSESSION=~/.Xsession`
- X resources merge targets: `/etc/X11/Xresources/*` or `/etc/X11/Xresources`, plus `~/.Xresources`.

**Dependencies**
- Shells (`sh`, `bash`, `zsh`, `csh/tcsh`, `fish`), `expr`, `ls`, `xrdb`, `xmessage`.
- Filesystem conventions under `/etc/X11`, user home dotfiles.

**Integration role**
- Core handoff point from SDDM into X11 desktop startup.
- Bridges distro/system policy hooks and per-user customization before executing the session command (`exec $@`).

**Risks / gotchas**
- Uses unquoted expansions in several places (`$HOME`, `$@`, backtick `ls` loop), relying on strict filename patterns and expected calling contract.
- `Xsession.d` loader filters filenames by regex, reducing but not eliminating script-sourcing risk.
- Assumes `$@` is a valid command string from SDDM; invalid input triggers `xmessage` fallback only when empty.
- Environment side effects depend on sourced scripts order and content.

**Study notes**
- Key behavior is “login-shell env import + layered hook sourcing + final exec”.
- Compare with distro-specific Xsession implementations for ordering/quoting differences.
- Recursion guard pattern is critical to understand shell re-entry flow.

---

### `sources/desktop/sddm/data/scripts/Xsetup`

**Purpose**
- Root-side pre-login X hook placeholder (“before the login dialog appears”).

**Important symbols / configuration**
- No runtime logic; only shebang/comment.

**Dependencies**
- None currently beyond `/bin/sh`.

**Integration role**
- Optional extension point for administrators/distributions to customize display setup before greeter starts.

**Risks / gotchas**
- As a root hook, future additions here have high privilege impact.
- Empty default means no setup side effects.

**Study notes**
- Track whether packaging populates this file downstream; upstream template is intentionally minimal.

---

### `sources/desktop/sddm/data/scripts/Xstop`

**Purpose**
- Root-side post-X shutdown hook placeholder (“after stopping X”).

**Important symbols / configuration**
- No runtime logic; only shebang/comment.

**Dependencies**
- None currently beyond `/bin/sh`.

**Integration role**
- Optional cleanup/teardown hook after X server/session stop.

**Risks / gotchas**
- Any future logic runs as root and can affect shutdown reliability.
- Empty default avoids unintended cleanup actions.

**Study notes**
- Useful anchor for distro/local operational cleanup, but intentionally inert in source tree.

---

### `sources/desktop/sddm/data/scripts/wayland-session`

**Purpose**
- User-side Wayland session launcher for SDDM.
- Loads login environment according to user shell, then executes provided session command.

**Important symbols / configuration**
- `SHELL`-based case logic mirrors `Xsession` login-shell handling.
- For `fish`/fallback path: sources `/etc/profile` and `~/.profile`.
- Final `exec` always uses unquoted `$@` intentionally for word splitting (per script comment).

**Dependencies**
- Shell variants as above; profile files in system/user locations.

**Integration role**
- Wayland counterpart to `Xsession`, but slimmer: no X11 resource loading, no `Xsession.d` hook chain, no logout script sourcing.

**Risks / gotchas**
- Same command-splitting assumptions around `$@`; malformed session command can break launch.
- Behavior differs from X11 path (fewer hooks), so environment parity issues can occur between X and Wayland sessions.

**Study notes**
- Primary distinction vs `Xsession`: environment import only, then direct exec.
- Important for debugging “works on X11 but not Wayland” startup differences due to missing hook layers.

