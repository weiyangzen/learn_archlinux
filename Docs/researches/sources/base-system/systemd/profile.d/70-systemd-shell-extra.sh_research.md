# Research: sources/base-system/systemd/profile.d/70-systemd-shell-extra.sh

Source group: `group-008570-0df21b7b5ccb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/systemd/profile.d/70-systemd-shell-extra.sh`

**Purpose**
- Applies systemd-provided shell UX metadata at login: prompt prefix/suffix and welcome text.
- Consumes env vars (`SHELL_PROMPT_PREFIX`, `SHELL_PROMPT_SUFFIX`, `SHELL_WELCOME`) expected from `pam_systemd(8)` credential propagation.

**Important symbols/config**
- `SHELL_PROMPT_PREFIX`: prepended to `PS1`.
- `SHELL_PROMPT_SUFFIX`: appended to `PS1`.
- `SHELL_WELCOME`: printed with `printf '%b\n'` (interprets backslash escapes).
- Bash-specific default prompt migration: if Bash and `PS1` is the stock `\s-\v\$ `, it rewrites to `[\u@\h \W]\$ ` before adding prefix/suffix.

**Dependencies**
- POSIX shell execution (`shellcheck shell=sh`), optional Bash detection via `BASH_VERSION`.
- Runtime environment variables from PAM/session setup.

**Integration role**
- Profile drop-in intended for shell startup (`profile.d`), giving systemd credential-based per-session prompt/welcome customization without editing user dotfiles.

**Risks**
- `SHELL_WELCOME` escape processing may render control sequences if untrusted input is injected into credentials.
- Prompt manipulation assumes `PS1` semantics; nonstandard shells may ignore/handle differently.

**Study notes**
- The script is intentionally minimal and idempotent per shell startup.
- Prefix/suffix logic duplicates the same Bash-default normalization in both blocks to handle either variable independently.

---

### `sources/base-system/systemd/profile.d/80-systemd-osc-context.sh`

**Purpose**
- Implements UAPI OSC 3008 hierarchical context signaling in Bash prompts/command lifecycle.
- Emits terminal OSC sequences to mark shell session and per-command start/end metadata.

**Important symbols/config**
- Early exits:
  - non-Bash (`BASH_VERSION` absent),
  - `TERM=dumb` (or unset),
  - `promptvars` shell option disabled.
- Functions:
  - `__systemd_osc_context_escape`: escapes `\`, `;`, and control chars (via `sed`) for OSC payload safety.
  - `__systemd_osc_context_common`: emits `machineid`, `user`, `hostname`, `bootid`, `pid`.
  - `__systemd_osc_context_precmdline`: closes prior command with exit/signal status, ensures shell UUID, emits shell context, prepares next command UUID.
  - `__systemd_osc_context_ps0`: emits command-start context before execution.
- Hooks:
  - `PROMPT_COMMAND+=(__systemd_osc_context_precmdline)`
  - `PS0='$(__systemd_osc_context_ps0)'"${PS0:-}"`

**Dependencies**
- Bash features: arrays in `PROMPT_COMMAND`, `PS0`, `shopt`.
- System files: `/etc/machine-id`, `/proc/sys/kernel/random/boot_id`, `/proc/sys/kernel/random/uuid`.
- External command: `sed`.
- Terminal support for OSC sequences (`ESC ] 3008 ... ESC \`).

**Integration role**
- Profile drop-in that piggybacks on prompt rendering/execution boundaries to publish structured runtime context for capable terminal/tooling consumers.

**Risks**
- Performance overhead from frequent UUID reads and `sed` invocation on prompt/command boundaries.
- Potential hook conflicts with user/framework prompt customizations (though array append and PS0-prefixing reduce clobbering).
- OSC data includes host/user/machine identifiers; privacy considerations in shared/logged terminal environments.
- Terminal incompatibility may show raw escape sequences if OSC handling is broken.

**Study notes**
- Exit-status handling distinguishes signal exits (`>128` + `kill -l` lookup) from regular nonzero exits.
- Uses truncation in `printf` formatters (`%.36s`, `%.255s`, etc.) to bound field sizes.

---

### `sources/base-system/systemd/profile.d/meson.build`

**Purpose**
- Installs the two profile scripts and optionally links them into the effective shell profile directory depending on build/install configuration.

**Important symbols/config**
- `install_data(...)` for:
  - `70-systemd-shell-extra.sh`
  - `80-systemd-osc-context.sh`
- Install destination logic:
  - if `shellprofiledir` starts with `/usr/`, install directly there;
  - otherwise install under `libexecdir/profile.d`.
- Conditional symlink creation controlled by:
  - `conf.get('LINK_SHELL_EXTRA_DROPIN') == 1`
  - `conf.get('LINK_OSC_CONTEXT_DROPIN') == 1`
  - plus `(not shellprofiledir.startswith(sysconfdir) or install_sysconfdir)`.
- Meson version branch:
  - `>=1.3.0`: `install_symlink(...)` with `fs.relative_to(...)`.
  - older Meson: `install_emptydir(...)` + `meson.add_install_script(...)` using `ln -s` wrapper (`ln_s.format(...)`).

**Dependencies**
- Meson build features (`install_data`, `install_symlink`, `meson.add_install_script`, `fs.relative_to`).
- Project-provided variables/options: `shellprofiledir`, `libexecdir`, `sysconfdir`, `install_sysconfdir`, `conf`, `sh`, `ln_s`.

**Integration role**
- Build-system glue ensuring runtime profile scripts are placed where login shells will source them, with compatibility paths for distro layout and older Meson.

**Risks**
- Divergent behavior across Meson versions (native symlink API vs install script fallback).
- Misconfigured `shellprofiledir`/link flags can lead to scripts installed but not sourced.
- Symlink target correctness depends on path variables and relative-path computation.

**Study notes**
- The file encodes portability policy: prefer direct install in `/usr/...` profile locations, otherwise stage in `libexec` and expose via symlink.

