# Research: sources/graphics/xserver/hw/xwin/man/XWinrc.man

Source group: `group-022500-7a3cbc8e3f11`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/xserver/hw/xwin/man/XWin.man`

**Purpose**
- Man page for `XWin` (Cygwin/X server on Windows): defines runtime modes, CLI options, defaults, and operator-facing behavior.

**Important symbols/configuration**
- Mode switches are mutually exclusive: default windowed/rooted, `-multiwindow`, `-rootless`.
- Screen topology controls: `-[no]multimonitors`, `-screen ...[@M]` with contiguous screen numbering from `0`.
- Resize policy is central and mode-sensitive: `-resize=none|scrollbars|randr` (`-resize` implies `randr`).
- Multiwindow integration toggles: `-[no]hostintitle`, `-[no]compositewm`, `-[no]compositealpha`.
- Windows/X integration toggles: `-[no]clipboard`, `-[no]primary`, `-[no]keyhook`, `-[no]wgl`, `-[no]winkill`, `-[no]unixkill`, `-swcursor`, tray icon behavior.
- Config paths/macros: log path `@logdir@/XWin.n.log`, prefs in `$HOME/.XWinrc` then `@sysconfdir@/X11/system.XWinrc`, keyboard data under `@datadir@/X11/xkb/`.

**Dependencies**
- Cross-references to `Xserver(1)`, `XWinrc(5)`, `setxkbmap(1)`, `xkeyboard-config`, `xdm`, `xinit`.
- Runtime coupling to Windows subsystems (window manager behavior, clipboard, keyboard hooks, WGL/OpenGL, monitor/display change notifications).
- Optional reliance on RANDR and Composite semantics in described behavior.

**Integration role**
- Primary contract between users/admin scripts and XWin runtime.
- Bridges static config (`.XWinrc`) with dynamic CLI startup semantics.
- Documents fallback/default precedence needed for packaging and support.

**Risks**
- Documentation drift is explicitly acknowledged (“may not be up to date”); `XWin -help` is authoritative for operative options.
- Numerous conditional/ignored options can cause misconfiguration (e.g., `-swcursor` ignored with `-compositewm`, some options ineffective by mode or Windows version).
- Includes “undocumented options” section (`-emulatepseudo`) marked “Do not use,” signaling unstable/compatibility-only behavior.

**Study notes**
- Build a matrix by mode (`windowed`, `multiwindow`, `rootless`) vs option effect to avoid invalid assumptions.
- Track defaults carefully: some are context-derived (`-resize` default depends on `-fullscreen`; multimonitors default differs in `-multiwindow`).
- Placeholder tokens (`@vendorversion@`, `@logdir@`, etc.) indicate generated/manpage-substituted content at build/install time.

---

## FILE: `sources/graphics/xserver/hw/xwin/man/XWinrc.man`

**Purpose**
- Man page/spec for `XWinrc` configuration grammar controlling tray menu items, per-window system menu additions, icon mapping, and style mapping in XWin (especially `-multiwindow` mode).

**Important symbols/configuration**
- File precedence: per-user `$HOME/.XWinrc`; system fallback `@sysconfdir@/X11/system.XWinrc` only when user file is absent.
- Grammar traits: keywords case-insensitive; comments via `#` or `//`; optional quotes unless needed for spaces/ambiguity.
- Instruction groups:
  - Misc: `DEBUG`, `TRAYICON`, `SILENTEXIT`, `FORCEEXIT`.
  - Menu: `MENU {...}`, `ROOTMENU`, `DEFAULTSYSMENU ... ATSTART|ATEND`, `SYSMENU {...}`.
  - Icons: `ICONDIRECTORY`, `DEFAULTICON`, `ICONS {...}` with icon-specifier forms (`.ico`, `dll,index`, `,index`).
  - Styles: `STYLES {...}` with z-order/state (`TOPMOST`, `MAXIMIZE`, etc.) and frame/title controls (`NOTITLE`, `OUTLINE`, `NOFRAME`).
- `%display%` token substitution in `EXEC` commands.

**Dependencies**
- Consumed by XWin at startup/reload; tightly coupled to `-multiwindow` behavior for per-window menus/icons/styles.
- `EXEC` actions run through `/bin/sh` and expect Cygwin-style command paths.
- Depends on Windows icon resources/formats and Windows-style paths for `ICONDIRECTORY`.

**Integration role**
- Declarative extension point for customizing user interaction and window presentation without recompiling XWin.
- Connects X11 window class/name matching to native Windows menu/icon/style behavior.
- Supports live iteration via `RELOAD` menu item semantics.

**Risks**
- `FORCEEXIT`/`SILENTEXIT` can suppress safety dialogs and risk client data loss.
- `EXEC` introduces command execution surface; malformed or unsafe commands in config are operationally risky.
- First-match semantics for `ICONS`/`STYLES` may create subtle precedence bugs if rule order is not curated.
- Mixed path conventions (Cygwin vs Windows) are easy to misapply.

**Study notes**
- Treat this as a mini-DSL; parser behavior (case-insensitive keywords, comments, quoting) is key for reliable config generation.
- Validate rule ordering in `ICONS`/`STYLES` during troubleshooting because only first match applies.
- Cross-read with `XWin.man` for startup discovery/loading path and mode constraints.

