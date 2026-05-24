# Research: sources/desktop/plasma-desktop/applets/kimpanel/backend/ibus/ibus15/xkblayoutmanager.cpp

Source group: `group-011750-9714161768a4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-desktop/applets/kimpanel/backend/ibus/ibus15/xkblayoutmanager.cpp`

**Purpose**
- Implements `XkbLayoutManager` runtime behavior for switching XKB keyboard layout based on IBus engine metadata.
- Bridges IBus engine layout fields to external X11 tools: `setxkbmap` and optionally `xmodmap`.

**Important symbols / configuration**
- Command constants:
  - `XKB_COMMAND = "setxkbmap"`, `XKB_QUERY_ARG = "-query"`, `XKB_LAYOUT_ARG = "-layout"`.
  - `XMODMAP_COMMAND = "xmodmap"` and `XMODMAP_KNOWN_FILES` (`.xmodmap`, `.xmodmaprc`, `.Xmodmap`, `.Xmodmaprc`).
- State:
  - `m_latinLayouts`: set of layout/variant IDs considered “Latin-capable” for fallback logic.
  - `m_defaultLayout`, `m_defaultVariant`, `m_defaultOption`: captured from `setxkbmap -query`.
  - `m_useXkbModmap`: gate for running `xmodmap`.
- Key methods:
  - `setLatinLayouts(...)`: loads known Latin layouts from IBUS-provided list.
  - `getLayout()`: parses `setxkbmap -query` output lines for `layout:`, `variant:`, `options:`.
  - `setLayout(IBusEngineDesc *desc)`: computes effective layout/variant/options and executes `setxkbmap`.
  - `runXmodmap()`: applies first existing modmap file from `$HOME` if enabled.

**Dependencies**
- Qt Core: `QProcess`, `QDir`, `QString`, `QStringList`, `QSet`.
- IBus C API: `IBusEngineDesc`, `ibus_engine_desc_get_layout*`.
- GLib types/logging: `gchar`, `gsize`, `g_warning`.
- External runtime tools expected on PATH: `setxkbmap`, `xmodmap`.

**Integration role**
- Sits in kimpanel’s IBus backend and applies keyboard layout policy when IM engine changes.
- Preserves default system XKB settings as baseline, then merges engine-specific layout/variant/options.
- Adds `,us` fallback in some Latin-layout cases to keep an accessible US layout.

**Risks / edge cases**
- Likely logic bug in early return condition:
  - `(option.isEmpty() && option == "default")` can never be true simultaneously; probably intended `||`.
- `getLayout()` and `setLayout()` use blocking process calls (`waitForFinished`, `QProcess::execute`), which may stall caller thread.
- Parsing assumes exact `setxkbmap -query` output prefixes; locale/format differences could break defaults detection.
- No explicit handling when `setxkbmap` command is missing; only exit-status warning after execute.
- Option merge behavior may duplicate/over-append if defaults formatting differs.
- `runXmodmap()` silently applies user dotfiles, which can override intended layout mappings.

**Study notes**
- Verify call sites and thread context for `setLayout()` to assess UI-blocking impact.
- Check whether the option-condition bug is known/fixed in adjacent versions.
- Confirm expected format of `m_latinLayouts` entries (`layout` vs `layout(variant)`).
- Review whether Wayland sessions bypass or ignore this X11-focused logic.

---

### FILE: `sources/desktop/plasma-desktop/applets/kimpanel/backend/ibus/ibus15/xkblayoutmanager.h`

**Purpose**
- Declares `XkbLayoutManager` API and internal state for XKB layout management tied to IBus engines.

**Important symbols / configuration**
- Public API:
  - `setUseXkbModmap(bool)`: toggles post-layout `xmodmap` execution.
  - `setLayout(IBusEngineDesc *)`: main layout-application entrypoint.
  - `setLatinLayouts(const gchar **, gsize)`: configures Latin-layout set.
  - `getLayout()`: refreshes default XKB layout/variant/options.
  - `defaultLayout()`, `defaultVariant()`: expose cached defaults.
- Private members:
  - `QSet<QString> m_latinLayouts`
  - `QString m_defaultLayout`, `m_defaultVariant`, `m_defaultOption`
  - `bool m_useXkbModmap`
  - `runXmodmap()` helper

**Dependencies**
- Qt headers: `QSet`, `QString`.
- IBus header: `ibus.h` (for `IBusEngineDesc`, `gchar`, `gsize`).

**Integration role**
- Lightweight utility class consumed by the IBus backend to centralize layout switching mechanics and default-state caching.

**Risks / design notes**
- Interface exposes mutable behavior but no explicit error-reporting API (only logging in implementation).
- Cached defaults can become stale if external tools or user changes layout outside this manager.

**Study notes**
- Map where `setLatinLayouts()` input originates to validate expected variant naming.
- Check lifecycle expectations: whether `getLayout()` should be called proactively vs lazy-on-first-use.

