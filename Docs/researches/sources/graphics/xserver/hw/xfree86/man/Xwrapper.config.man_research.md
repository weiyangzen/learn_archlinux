# Research: sources/graphics/xserver/hw/xfree86/man/Xwrapper.config.man

Source group: `group-022392-5f29bc732c8b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/xserver/hw/xfree86/man/Xorg.man`

- **Purpose**
  - Primary user man page for the `Xorg` server binary: runtime behavior, platform/network model, startup/config precedence, keybindings, and CLI switches.

- **Important symbols/configuration**
  - Build-time placeholders: `@appmansuffix@`, `@filemansuffix@`, `@logdir@`, `@xconfigdir@`, `@projectroot@`, `@datadir@`, `@mandir@`.
  - Precedence model explicitly documented: command line > env vars > `xorg.conf` / `xorg.conf.d` > auto-detect > fallback defaults.
  - High-impact options: `-config`, `-configdir`, `-modulepath`, `-logfile`, `-ignoreABI`, `-isolateDevice`, `-keeptty`, `-noautoBindGPU`, gamma/depth/fbbpp controls, verbosity controls.
  - Security-relevant behavior: TCP listening (`-listen`), non-local VidMode (`-allowNonLocalXvidtune`), keyboard “zap” behavior tied to XKB action.

- **Dependencies**
  - Cross-references to `Xserver(1)`, `xorg.conf(5)`, extension/tool pages (`xvidtune`, `xkeyboard-config`), many driver manpages.
  - Depends on platform VT/logind semantics and module ABI compatibility.

- **Integration role**
  - Front-door operational contract for admins and scripts invoking `Xorg`.
  - Connects command-line behavior to config-file options and runtime keybinding semantics.

- **Risks**
  - Some options are legacy/compat (`-bpp`, `-showconfig`) and may mislead.
  - `-ignoreABI` and non-local controls can degrade stability/security.
  - Mixed historical platform statements may not reflect modern defaults everywhere.

- **Study notes**
  - Track option pairs mirrored in config (`AllowNonLocalXvidtune`, `DisableVidModeExtension`, `AutoBindGPU`, etc.).
  - Note root-vs-non-root behavior differences for config/log/module path options.

---

## FILE: `sources/graphics/xserver/hw/xfree86/man/Xorg.wrap.man`

- **Purpose**
  - Documents `Xorg.wrap`, the setuid-root launcher used to start real `Xorg` with privilege dropping policy.

- **Important symbols/configuration**
  - Paths: wrapper and real server in `@suid_wrapper_dir@`; config at `@sysconfdir@/X11/Xwrapper.config`.
  - Config keys:
    - `allowed_users = rootonly|console|anybody`
    - `needs_root_rights = yes|no|auto`
  - Default policy: console-only users, auto privilege decision.

- **Dependencies**
  - Relies on login session/physical console detection and KMS detection logic.
  - Tied to system packaging/installation paths via placeholders.

- **Integration role**
  - Security boundary between unprivileged user invocation and privileged server startup.
  - Defines distro/admin hardening knobs without editing server code.

- **Risks**
  - `anybody` or forced `yes` can broaden attack surface.
  - Auto mode can fail on mixed-GPU systems (documented), requiring explicit override.

- **Study notes**
  - Compare actual wrapper implementation with this policy doc for drift.
  - Validate how console-session checks are implemented on target init/session stack.

---

## FILE: `sources/graphics/xserver/hw/xfree86/man/Xwrapper.config.man`

- **Purpose**
  - Alias/stub manpage that includes `Xorg.wrap` man content via roff `.so`.

- **Important symbols/configuration**
  - Single directive: `.so man@appmansuffix@/Xorg.wrap.@appmansuffix@`.

- **Dependencies**
  - Depends entirely on `Xorg.wrap` manpage path resolution and suffix substitution.

- **Integration role**
  - Provides discoverability for `Xwrapper.config` topic without duplicated text.

- **Risks**
  - Broken install paths/suffix substitution would orphan this alias page.

- **Study notes**
  - Treat as documentation indirection only; no independent semantics.

---

## FILE: `sources/graphics/xserver/hw/xfree86/man/xorg.conf.d.man`

- **Purpose**
  - Alias/stub manpage that redirects to `xorg.conf` manpage.

- **Important symbols/configuration**
  - Single directive: `.so man@filemansuffix@/xorg.conf.@filemansuffix@`.

- **Dependencies**
  - Depends on `xorg.conf` manpage installation and `@filemansuffix@` substitution.

- **Integration role**
  - Ensures users querying `xorg.conf.d` get canonical config documentation.

- **Risks**
  - Packaging/manpath mismatch could make `xorg.conf.d` help unavailable.

- **Study notes**
  - No standalone config rules here; all behavior is in `xorg.conf.man`.

---

## FILE: `sources/graphics/xserver/hw/xfree86/man/xorg.conf.man`

- **Purpose**
  - Canonical reference for Xorg static/config-directory configuration syntax, search paths, section semantics, and option behavior.

- **Important symbols/configuration**
  - Placeholder-heavy install/runtime paths: `@xconfigdir@`, `@projectroot@`, `@sysconfdir@`, `@datadir@`, `@modulepath@`, `@xkbdir@`.
  - Defines search order split by privilege context (normal user vs root) for `-config` and `-configdir`.
  - Core section taxonomy: `Files`, `ServerFlags`, `Module`, `Extensions`, `InputDevice`, `InputClass`, `OutputClass`, `Device`, `Monitor`, `Modes`, `Screen`, `ServerLayout`, `DRI`, `Vendor`.
  - Key modern controls:
    - Auto device/GPU handling (`AutoAddDevices`, `AutoAddGPU`, `AutoBindGPU`)
    - ABI bypass (`IgnoreABI`)
    - Input matching DSL (`Match*`/`NoMatch*`)
    - OutputClass policies (`PrimaryGPU`, `HotplugDriver`, `ModulePath`)
    - RandR-centric monitor placement/options.
  - Grammar rules: case-insensitive keywords, quoted `Option` values, boolean normalization, frequency units.

- **Dependencies**
  - Tight coupling to runtime subsystems: udev/HAL hotplug, RandR 1.2+, DRI/GLX/glamor, driver modules, XKB paths.
  - References numerous driver/module manpages for device-specific options.

- **Integration role**
  - Authoritative contract between admin-authored config fragments and server/module initialization pipeline.
  - Bridges static config and hotplug-based policy layering (`InputClass`/`OutputClass` overrides).

- **Risks**
  - Contains legacy/obsolete constructs (`InputDevice` core selection, old drivers, sparse “VideoAdaptor” note) that can confuse modern setups.
  - Misconfiguration risk is high in `BusID`, modelines, `ModulePath`, and disable/security toggles.
  - Root/non-root path semantics and precedence are subtle; easy source of “config not applied” failures.

- **Study notes**
  - Focus first on precedence + active-section selection (`ServerLayout`/`Screen`/`Display`) for debugging.
  - For modern Linux, prioritize `InputClass`/`OutputClass` + RandR options over legacy static `InputDevice`.
  - Map each documented option to actual parser/consumer code paths to identify dead docs vs live behavior.

