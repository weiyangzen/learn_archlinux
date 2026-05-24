# Research: sources/desktop/kwin/src/qml/onscreennotification/plasma/dummydata/osd.qml

Source group: `group-011437-f0282dd4c8eb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/kwin/src/qml/onscreennotification/plasma/dummydata/osd.qml`

**Purpose**
- Provides dummy/mock data for an on-screen-display (OSD) QML view in KWin/Plasma.
- Likely used during UI development, previewing, or testing bindings without live backend signals.

**Important symbols / configuration**
- `QtObject`: lightweight non-visual container for properties.
- `property bool visible: true`: default state indicating the OSD should be shown.
- `property string message`: sample multiline notification text (`\n` line break) to validate text wrapping/layout.
- `property string iconName: "kwin"`: sample icon identifier for icon binding in the OSD UI.

**Dependencies**
- `import QtQuick`: required for `QtObject` and QML property system.
- No explicit custom modules or runtime services referenced in this file.

**Integration role**
- Serves as a data contract stub for an OSD component expecting at least:
  - visibility boolean,
  - message string,
  - icon name string.
- Helps ensure the visual layer can render expected states before wiring real notification data.

**Risks / limitations**
- Static hardcoded values can mask runtime edge cases (empty message, long text, missing icon, `visible=false` transitions).
- If production OSD schema evolves, dummy data can drift and stop matching real bindings.
- `iconName: "kwin"` assumes icon availability in current theme.

**Study notes**
- Compare this dummy property set against the real OSD data provider to detect schema mismatches.
- Check where this dummydata file is loaded (preview tooling/tests) and whether additional states should be represented (error, no icon, very long localized strings).

