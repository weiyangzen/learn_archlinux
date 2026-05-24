# Research: sources/base-system/systemd/src/vconsole/vconsole-setup.c

Source group: `group-008888-4700f4b94fac`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/systemd/src/vconsole/meson.build`

**Purpose**
- Registers the `systemd-vconsole-setup` executable in the build graph.

**Important Symbols / Configuration**
- `executables += [ ... ]`: appends a libexec-target definition.
- `'name': 'systemd-vconsole-setup'`: final binary name.
- `'conditions': ['ENABLE_VCONSOLE']`: build is conditional; feature can be disabled at configure time.
- `'sources': files('vconsole-setup.c')`: single translation unit for this tool.

**Dependencies**
- Relies on Meson-side `libexec_template` and the `ENABLE_VCONSOLE` option being defined elsewhere in systemd’s build system.

**Integration Role**
- Connects the vconsole runtime logic (`vconsole-setup.c`) to systemd’s compiled utilities set, gated by feature flag.

**Risks**
- If `ENABLE_VCONSOLE` is off, no binary is produced, so downstream units/scripts must tolerate absence.
- Misconfigured `libexec_template` would affect install path/attributes for this helper.

**Study Notes**
- Trace where `ENABLE_VCONSOLE` is set in higher-level `meson_options.txt` / top-level Meson files.
- Check service/unit files that invoke `systemd-vconsole-setup` to verify behavior when feature is disabled.

---

## `sources/base-system/systemd/src/vconsole/vconsole-setup.c`

**Purpose**
- Implements virtual-console initialization: UTF-8 mode, keymap loading, font/unimap loading, and propagation to other allocated VTs.

**Important Symbols / Configuration**
- `Context` struct: `keymap`, `keymap_toggle`, `font`, `font_map`, `font_unimap`.
- Config merge path:
  - `context_read_efi()` (lowest priority firmware hint),
  - `context_read_creds()` (credentials),
  - `context_read_env()` (`/etc/vconsole.conf`),
  - `context_read_proc_cmdline()` (highest priority; includes obsolete key compatibility forms).
- UTF-8 toggles:
  - `toggle_utf8_sysfs()` writes `/sys/module/vt/parameters/default_utf8`.
  - `toggle_utf8_vc()` sets keyboard mode (`KDSKBMODE`), terminal escape state, and `IUTF8` termios flag.
- External tool invocations:
  - `keyboard_load_and_wait()` executes `KBD_LOADKEYS`.
  - `font_load_and_wait()` executes `KBD_SETFONT` and treats `EX_OSERR` as non-fatal skip.
- VC validation helpers:
  - `verify_vc_device`, `verify_vc_allocation`, `verify_vc_kbmode`, `verify_vc_display_mode`, `verify_vc_support_font`.
- Source VC selection:
  - `find_source_vc()` auto-picks first usable `/dev/tty1..63`.
  - `verify_source_vc()` validates explicit CLI-provided VC.
- Main flow:
  - `run()` sets umask, picks VC, computes locale UTF-8 (`is_locale_utf8()`), loads config, locks `/dev/console`, applies settings, optionally copies font/unimap to other VTs.
- Compile-time invariant:
  - `assert_cc(STRLEN(SYSTEMD_DEFAULT_KEYMAP) > 0)` ensures fallback keymap is non-empty.

**Dependencies**
- Linux VT/KD ioctls and headers: `linux/kd.h`, `linux/tiocl.h`, `linux/vt.h`, `termios`, etc.
- systemd internal utility layers: logging, env parsing, credentials, cmdline parsing, pid/fork helpers, terminal/device locking.
- Runtime binaries/constants: `KBD_LOADKEYS`, `KBD_SETFONT`.
- Runtime files/devices: `/etc/vconsole.conf`, `/proc/cmdline`, `/dev/tty*`, `/dev/vcs*`, `/sys/module/vt/...`.

**Integration Role**
- Acts as the runtime engine behind `systemd-vconsole-setup` service behavior during boot/restart.
- Coordinates config precedence across firmware, credentials, static config, and kernel cmdline.
- Avoids clobbering active graphical/input stacks by skipping busy/non-text/non-compatible consoles.

**Risks**
- Heavy dependence on kernel VT semantics and ioctls; behavior varies with console state (e.g., splash/graphics mode).
- Partial-success model (many warnings + continue) can mask configuration drift unless logs are monitored.
- External command availability (`loadkeys`, `setfont`) determines whether configuration is actually applied.
- Copying font/unimap across VTs assumes stable kernel limits and allocated tty set; failures degrade consistency across consoles.
- Busy-console path returns success while skipping setup, which is intentional but operationally easy to misinterpret.

**Study Notes**
- Verify precedence and exact override semantics against `man vconsole.conf` / unit docs.
- Inspect where `KBD_LOADKEYS`, `KBD_SETFONT`, and `SYSTEMD_DEFAULT_KEYMAP` are defined (`vconsole-util.h` and related build config).
- Cross-check service ordering and retries to understand how skipped-busy boot cases eventually converge.

