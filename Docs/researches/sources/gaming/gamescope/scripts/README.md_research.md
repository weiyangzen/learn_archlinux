# Research: sources/gaming/gamescope/scripts/README.md

Source group: `group-017863-0d48ab22cb25`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/gamescope/scripts/README.md`

**Purpose**
- Introduces Gamescope’s experimental Lua-based scripting/config system.
- Documents script discovery order, local override workflow, and basic API usage examples (config edits, convars, hooks).

**Important Symbols / Configuration**
- Script file type: `.lua`.
- Load order (recursive, alphabetical): `/usr/share/gamescope` -> `/etc/gamescope` -> `$XDG_CONFIG_DIR/gamescope`.
- Dev toggle: `script_use_local_scripts` (switches to local `../config` instead of system/global script dirs).
- Main API surfaces mentioned:
- `gamescope.config.known_displays` (display definitions/overrides).
- `gamescope.convars.<name>.value` (runtime variables).
- `gamescope.hook("OnPostPaint", fn)` (frame/event hook).
- Example override target: `gamescope.config.known_displays.steamdeck_lcd.colorimetry`.

**Dependencies**
- Lua runtime support inside Gamescope.
- Filesystem layout and permissions:
- User-level overrides in `$HOME/.config/gamescope` (as documented via `$XDG_CONFIG_DIR` path).
- System-wide overrides in `/etc/gamescope` require root privileges.
- Terminal access for error visibility (no GUI error indicator yet).

**Integration Role**
- Serves as user/developer entry documentation for extending/tuning Gamescope behavior without patching core code.
- Describes how user scripts layer on top of built-in defaults via deterministic directory + filename ordering.

**Risks / Caveats**
- Explicitly marked experimental; compatibility across revisions is not guaranteed.
- Runtime errors are terminal-only, increasing silent-misconfig risk in non-terminal launch paths.
- Misconfiguration can degrade output behavior (examples: invalid refresh/color settings).
- Ordering-sensitive overrides can cause subtle conflicts between multiple scripts.

**Study Notes**
- Practical pattern: create a dedicated user `.lua` file for narrowly scoped overrides to minimize breakage.
- Verify actual env var naming in code/docs (`$XDG_CONFIG_DIR` is documented here; many ecosystems use `$XDG_CONFIG_HOME`).
- To understand real behavior, next step is reading script loader implementation and hook/convar definitions in source.

