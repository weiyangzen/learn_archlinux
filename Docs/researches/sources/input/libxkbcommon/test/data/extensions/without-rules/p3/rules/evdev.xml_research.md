# Research: sources/input/libxkbcommon/test/data/extensions/without-rules/p3/rules/evdev.xml

Source group: `group-022770-9851b73ad1ae`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `evdev.xml` (`sources/input/libxkbcommon/test/data/extensions/without-rules/p3/rules/evdev.xml`)

**Purpose**
- Minimal XKB rules registry fixture for tests in the `without-rules` extension scenario.
- Provides a deliberately tiny `layoutList` so tests can validate parser/merge behavior with sparse rules data.

**Important Symbols / Configuration**
- Root: `<xkbConfigRegistry version="1.1">`
- DOCTYPE: `xkbConfigRegistry SYSTEM "xkb.dtd"` (declares expected schema/DTD contract).
- Layout payload:
  - `<layout><configItem><name>c</name><description>C</description></configItem></layout>`
- No models, variants, or options are defined; only a single layout entry exists.

**Dependencies**
- XML consumer in libxkbcommon test/runtime path that reads `evdev.xml`.
- `xkb.dtd` declaration compatibility (even if DTD fetching/validation may be parser-dependent in tests).

**Integration Role**
- Acts as a controlled input fixture under `test/data/extensions/without-rules/.../rules/`.
- Likely paired with other staged fixtures (`p3`) to verify behavior when “rules” content is minimal or partially absent.

**Risks / Edge Cases**
- Extremely narrow coverage: only one layout entry, no variants/options, so it cannot expose broader registry handling bugs.
- If parser behavior depends on missing sections, this fixture may pass while real-world richer files fail.
- DTD reference handling differences across XML parsers could affect portability if validation is enforced.

**Study Notes**
- Compare with sibling fixtures in nearby `p*` directories to understand what this stage (`p3`) is intended to isolate.
- Trace which tests load this exact file to confirm expected assertions (e.g., accepted minimal layout set, fallback behavior).

