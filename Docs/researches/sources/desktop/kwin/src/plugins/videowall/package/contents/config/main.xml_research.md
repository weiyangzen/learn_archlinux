# Research: sources/desktop/kwin/src/plugins/videowall/package/contents/config/main.xml

Source group: `group-011422-13dadca1c26b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/kwin/src/plugins/videowall/package/contents/config/main.xml`

### Purpose
KConfigXT schema (`kcfg`) for the KWin `videowall` plugin’s user/configurable settings. It defines default behavior for how the plugin decides which windows/apps the effect applies to.

### Important Symbols / Configuration
- `entry name="ApplyTo" type="bool"`  
  - Default: `true`  
  - Likely global enable/targeting toggle for applying the videowall behavior.
- `entry name="Whitelist" type="string"`  
  - Default: `vlc, xv, vdpau, smplayer, dragon, xine, ffplay, mplayer`  
  - Comma-separated app/backend identifiers likely treated as “allowed targets.”
- `entry name="Ignore" type="bool"`  
  - Default: `false`  
  - Suggests an inversion/ignore mode switch (exact semantics depend on consuming code).
- `entry name="Blacklist" type="string"`  
  - Default: empty  
  - Comma-separated exclusion list counterpart to whitelist.
- Structural notes:
  - `<kcfgfile name=""/>` and `<group name="">` are empty, implying defaults/implicit config target and root group usage.

### Dependencies
- KDE KConfigXT format and tooling (`http://www.kde.org/standards/kcfg/1.0` schema).
- Downstream generated settings class/code that reads these entries in the plugin runtime/UI.

### Integration Role
Acts as the canonical config contract between:
1. Config UI (if any) writing values.
2. Generated settings accessors.
3. Plugin logic deciding whether specific clients/windows are affected based on whitelist/blacklist and boolean flags.

### Risks / Edge Cases
- `Whitelist`/`Blacklist` are plain strings, so parsing/normalization is fragile:
  - spacing, casing, duplicates, token matching strategy.
- Potential ambiguity between `ApplyTo`, `Ignore`, whitelist, and blacklist precedence without explicit policy.
- Empty `<kcfgfile name="">` and group name may rely on implicit conventions; changes elsewhere could break config lookup if assumptions differ.
- Defaults are media-player-centric and may become stale/incomplete over time.

### Study Notes
- Verify consuming C++/QML code for exact precedence logic:
  - Does `Ignore=true` mean “ignore whitelist” or “ignore matched apps”?
  - Which list wins on conflicts?
- Check whether matching is by window class, process name, or backend keyword.
- Confirm where config is persisted when `kcfgfile` is unnamed (plugin package metadata or hardcoded defaults).

