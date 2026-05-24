# Research: sources/graphics/xserver/hw/xquartz/man/Xquartz.man

Source group: `group-022485-0975dd053f4f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/xserver/hw/xquartz/man/Xquartz.man`

### Purpose
Man page for the `Xquartz(1)` server on macOS, documenting runtime behavior, user customization via `defaults(1)`, CLI switches, and logging/diagnostics. It is operational documentation, not executable source.

### Important symbols / configuration
- Template tokens indicate build-time substitution:
  - `@vendorversion@`, `@bundle_id_prefix@`, `@miscmansuffix@`.
- Core macOS preference domain:
  - `defaults write @bundle_id_prefix@.X11 ...`
- Key preferences documented:
  - Input emulation: `enable_fake_buttons`, `fake_button2`, `fake_button3`
  - Display/mode: `depth`, fullscreen options
  - Security/network: `no_auth`, `nolisten_tcp`
  - Keyboard behavior: `sync_keymap`, `option_sends_alt`, `enable_key_equivalents`
  - Clipboard bridging: `sync_pasteboard*`, `sync_primary_on_select`
  - Extensions/testing: `enable_test_extensions`
  - Scrolling semantics: `scroll_in_device_direction`
- CLI options mapped to prefs:
  - `-fakebuttons`, `-nofakebuttons`, `-fakemouse2`, `-fakemouse3`, `-depth`

### Dependencies and external interfaces
- References X server docs: `Xserver(1)`, `Xsecurity`, `X`, `xdm`, `xinit`.
- Uses macOS logging stack:
  - file log: `~/Library/Logs/X11.@bundle_id_prefix@.log`
  - syslog/asl integration via `syslogd(8)`, `asl(3)`, `syslog(1)` commands.
- Relies on macOS systems/features:
  - Aqua/rootless desktop model
  - NSPasteboard
  - macOS modifier keys and hotkey/menu handling.

### Integration role
- Acts as the contract between XQuartz behavior and operators/users.
- Bridges X11 conventions with macOS-native UX/logging/security controls.
- Documents how XQuartz-launched process stdout/stderr are routed into syslog facility.

### Risks / operational caveats
- Explicit security warning:
  - Enabling TCP listen (`nolisten_tcp=false`) without auth hardening is risky.
  - Disabling auth (`no_auth=true`) weakens client access control.
- Clipboard sync side effects:
  - `sync_clipboard_to_pasteboard=true` effectively acts as clipboard manager and conflicts with tools like `xclipboard`/`klipper`.
- `sync_primary_on_select` marked expert-only; may behave inconsistently due to X11 selection notification limitations.
- Some defaults are subtle/inverted (`fullscreen_*`, `enable_*` booleans), easy to misconfigure.

### Study notes
- Treat this file as authoritative UX/ops guidance for XQuartz runtime flags and preference keys.
- For code tracing, follow preference keys into XQuartz startup/config parsing and input/clipboard modules.
- Verify generated man page output in build artifacts to ensure template substitutions (`@bundle_id_prefix@`, etc.) are correct.

