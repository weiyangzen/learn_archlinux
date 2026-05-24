# Research: sources/desktop/qtbase/src/xml/compat/removed_api.cpp

Source group: `group-014870-29f5a284959d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/src/xml/compat/removed_api.cpp`

### Purpose
Provides compatibility implementations for XML APIs removed since Qt 6.9, gated behind removal/version macros so old behavior can still be built when compatibility is enabled.

### Important symbols / configuration
- `#define QT_XML_BUILD_REMOVED_API`: marks this TU as building removed XML API shims.
- `#if QT_XML_REMOVED_SINCE(6, 9)`: compiles this file only when APIs removed in/after 6.9 should be provided.
- `#if QT_CONFIG(dom)`: DOM-specific compatibility code is only built if DOM support is enabled.
- Implemented methods:
  - `bool QDomNodeList::operator==(const QDomNodeList &other) const`
  - `bool QDomNodeList::operator!=(const QDomNodeList &other) const`
- Both delegate to `comparesEqual(*this, other)` (or negation), indicating canonical equality logic lives elsewhere.

### Dependencies
- `qtxmlglobal.h` for Qt XML feature/version macros.
- `qdom.h` for `QDomNodeList` declarations (under `QT_CONFIG(dom)`).
- `QT_USE_NAMESPACE` for namespace handling.

### Integration role
Acts as a compat bridge layer inside Qt XML: it restores removed operators for `QDomNodeList` without reintroducing logic duplication, relying on existing equality helper(s). It helps source/binary transition for code still using pre-removal operators.

### Risks
- Macro gating mistakes could silently drop needed compatibility symbols in some build configs.
- Behavior depends on `comparesEqual`; any semantic change there affects legacy operator behavior.
- If DOM is disabled, these operators are absent by design; downstream code may fail if it assumes unconditional availability.

### Study notes
- This file is intentionally minimal and pattern-oriented (comment hints future removed APIs should be added here, alphabetically).
- To understand exact equality semantics, inspect definition of `comparesEqual` and current `QDomNodeList` internals in DOM sources/headers.

