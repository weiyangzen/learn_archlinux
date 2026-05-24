# Research: sources/input/libxkbcommon/test/data/extensions/with-rules/p1/rules/evdev.post

Source group: `group-022760-46df2e79ac10`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/input/libxkbcommon/test/data/extensions/with-rules/p1/rules/evdev.post`

**Purpose**
- Test rules fragment mapping an XKB option to symbols additions in the `with-rules` extension test data.

**Important symbols / configuration**
- Header: `! option = symbols` defines a rules table from option names to symbols components.
- Entry: `opt:1 = +1`
  - `opt:1` is the option key.
  - `+1` indicates appending symbol component `1` (test fixture naming, not explained further in this file).

**Dependencies**
- Depends on libxkbcommon rules parser semantics for `.post` files and `option -> symbols` mappings.
- Coupled to matching option names declared in XML metadata (`opt:1` in `evdev.xml`).

**Integration role**
- Acts as the executable mapping side of the test fixture: XML declares available options; this file defines what selecting `opt:1` does in rules resolution.

**Risks / edge cases**
- Very minimal fixture: relies on external context for meaning of symbol `1`.
- If option naming diverges from XML (`opt:1`), tests may fail in ways that look like parser issues but are data mismatch.

**Study notes**
- In xkeyboard-config style rules, `.post` files can layer option mappings after base rules; this fixture appears designed to validate extension/override behavior, not real keyboard content.

---

### FILE: `sources/input/libxkbcommon/test/data/extensions/with-rules/p1/rules/evdev.xml`

**Purpose**
- Test registry metadata for XKB options, defining option group `opt` and option `opt:1` for the same fixture set.

**Important symbols / configuration**
- Root: `<xkbConfigRegistry version="1.1">`.
- One `<group allowMultipleSelection="true">` under `<optionList>`.
- Group config item:
  - `<name>opt</name>`
  - `<description>???</description>` (placeholder text).
- Option config item:
  - `<name>opt:1</name>`
  - `<description>🦆🦆🦆</description>` with comment: `not used, since versioned file has priority`.

**Dependencies**
- Requires XKB registry DTD declaration: `<!DOCTYPE xkbConfigRegistry SYSTEM "xkb.dtd">`.
- Depends on libxkbcommon XML registry loading and version-priority logic (comment explicitly references versioned-file precedence).

**Integration role**
- Provides discoverability/metadata layer for options that rules files apply functionally.
- Specifically appears to test precedence behavior: inline option description should be ignored when a versioned source is preferred.

**Risks / edge cases**
- Placeholder/emoji descriptions are intentionally non-production and may stress encoding/UTF-8 handling.
- If precedence handling regresses, tests could incorrectly consume this description instead of versioned metadata.

**Study notes**
- This file is likely a negative/precedence fixture: keep focus on loader behavior (which metadata wins), not semantic meaning of descriptions.

