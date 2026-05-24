# Research: sources/desktop/kwin/src/plugins/scale/package/contents/config/main.xml

Source group: `group-011375-26fef1be5e3c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/kwin/src/plugins/scale/package/contents/config/main.xml`

### Purpose
Defines KWin Scale plugin runtime configuration schema using KDE `kcfg` (KConfigXT). It declares tunable parameters for animation timing and scale factors.

### Important Symbols / Configuration
- `kcfg` root with KDE KConfigXT schema namespace and `kcfg.xsd` validation.
- `<kcfgfile name=""/>`
  - Empty name suggests config file target is resolved elsewhere by framework/plugin metadata.
- `<group name="">`
  - Empty group implies top-level/default grouping behavior.
- Entries:
  - `Duration` (`UInt`, default `0`)
  - `InScale` (`Double`, default `0.8`)
  - `OutScale` (`Double`, default `0.8`)

### Dependencies
- KDE Frameworks KConfigXT (`kcfg` schema, codegen/loading conventions).
- KWin scale effect/plugin code that reads these keys (not shown here).

### Integration Role
This file is the authoritative schema/default source for scale effect settings, likely consumed by generated settings accessors and/or KCM UI bindings in the plugin package.

### Risks / Edge Cases
- `Duration=0` may mean “disabled/custom/instant/default-from-global” depending on consumer logic; semantics must be confirmed in effect code.
- No explicit min/max constraints for `InScale`/`OutScale`; invalid or extreme values might be accepted unless validated elsewhere.
- Empty `kcfgfile` and group names increase reliance on implicit framework conventions, which can be fragile across refactors.

### Study Notes
- Next verification target: locate where `Duration`, `InScale`, and `OutScale` are read/applied in scale effect code to confirm units, clamping, and fallback behavior.
- Check related UI config files (`.ui`, `kcm` code, metadata) for user-facing labels and constraints absent from this schema.

