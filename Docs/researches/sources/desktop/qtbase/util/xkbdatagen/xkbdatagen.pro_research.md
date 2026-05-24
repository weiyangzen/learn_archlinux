# Research: sources/desktop/qtbase/util/xkbdatagen/xkbdatagen.pro

Source group: `group-017508-06aab2fdd760`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/util/xkbdatagen/README`
- **Purpose:** Declares this utility’s sole role: generate `qkeymapper_x11_p.cpp`.
- **Important symbols/config:** None beyond the stated output target.
- **Dependencies:** Implicitly tied to the generator source (`main.cpp`) and whatever XKB XML input it consumes.
- **Integration role:** Acts as minimal maintainer hint for Qt internal codegen flow.
- **Risks:** No usage details, input schema, or regeneration procedure documented, so reproducibility depends on reading code/history.
- **Study notes:** Treat as intent marker, not operational documentation.

## FILE: `sources/desktop/qtbase/util/xkbdatagen/main.cpp`
- **Purpose:** Parses an XKB registry XML file and emits C++ table data (`xkbLayoutData[]`) for keyboard layout/variant to Qt locale/direction mapping.
- **Important symbols/configuration:**
  - `XKBLayout { name, description, variants }`: in-memory model per layout.
  - XML helpers: `find`, `parseVariant`, `findVariants`, `parseLayout`, `findLayouts`.
  - Mapping functions:
    - `mapCountry(description) -> QLocale::Territory token string`
    - `mapLanguage(layout[:variant]) -> QLocale::Language token string`
    - `mapDirection(language) -> Qt::LayoutDirection token string`
  - Output schema fields: `layout`, `variant`, `direction`, `language`, `territory`, plus sentinel terminator row.
- **Dependencies:**
  - Qt modules: `QtCore`, `QtXml` (`QCoreApplication`, `QFile`, `QDomDocument`, `QMap`, `QString`).
  - Runtime input: XML with root `xkbConfigRegistry` and `layoutList`.
  - Build-time consumer: generated code intended for `qkeymapper_x11_p.cpp`.
- **Integration role:** Codegen bridge from XKB metadata to Qt-internal static lookup table used by X11 key mapping logic.
- **Risks:**
  - `dom.setContent(&file)` return value is not checked; malformed XML may fail silently before later tag checks.
  - Heavy hardcoded maps can drift from upstream XKB naming changes; unknown keys fall back to raw strings, which may not match valid `QLocale::*` enum tokens in generated code.
  - Direction map is minimal (Arabic/Persian/Urdu only); RTL coverage depends on language map quality.
  - Uses `toLatin1()` for emitted comments/fields; non-Latin descriptions may degrade in generated comments.
- **Study notes:**
  - Generator emits C++ tokens as strings (e.g., `QLocale::English`), so mapping correctness is compile-critical.
  - Variant language resolution is `layout + ":" + variant`; base layout and variant can map to different languages.
  - Static initialization pattern (`initialized` guard) avoids repeated map fill but keeps large literal tables in source.

## FILE: `sources/desktop/qtbase/util/xkbdatagen/xkbdatagen.pro`
- **Purpose:** qmake project file for building the generator tool.
- **Important symbols/configuration:**
  - `SOURCES = main.cpp`
  - `QT = core xml`
- **Dependencies:** Requires Qt Core and Qt XML modules; no extra libs or headers listed.
- **Integration role:** Build definition enabling compilation of `xkbdatagen` utility in Qt’s `util` tree.
- **Risks:** Minimal config means behavior is entirely in `main.cpp`; portability/build flags are inherited externally.
- **Study notes:** Confirms this is a standalone utility target, not a linked library component.

