# Research: sources/desktop/plasma-desktop/kcms/keys/schemes/unix3.kksrc

Source group: `group-011883-14e2af3820b4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-desktop/kcms/keys/schemes/kde3.kksrc`
- **Purpose**: Preset global shortcut scheme for KDE environments using **3 modifier keys** (no Win/Meta dependence).
- **Important symbols/config**:
  - `[Settings]` with localized `Name[*]` and `Uses Win Modifier=false`.
  - Shortcut tables for `klipper`, `krunner`, `kwin`, `kxkb`.
  - Heavy use of `none` to explicitly unbind actions.
- **Dependencies**: Parsed by Plasma keyboard shortcut KCM; applied to actions exported by Klipper, KRunner, KWin, and keyboard layout switcher.
- **Integration role**: Baseline “classic KDE” profile (Alt/Ctrl-centric), including `Alt+Tab`, `Alt+F4`, desktop switching on `Ctrl+Fn`.
- **Risks**:
  - Missing actions if target components rename action IDs.
  - `Ctrl+Alt+Del`, `Ctrl+Esc`, `Alt+F2` may conflict with distro/system handlers.
  - Hardware without full `F1..F12` reduces desktop-switch utility.
- **Study notes**: Good control file for comparing non-Meta defaults against 4-modifier profiles.

### `sources/desktop/plasma-desktop/kcms/keys/schemes/kde4.kksrc`
- **Purpose**: KDE default shortcut scheme designed for **4 modifiers**, explicitly using Win/Meta.
- **Important symbols/config**:
  - `Uses Win Modifier=true`.
  - Many bindings moved to `Meta+...` (screenshots, desktops, KRunner fallback includes `Meta+Return; Alt+F2`).
  - Multiple alternate shortcuts via `;` separator.
- **Dependencies**: Same module dependency set (`klipper`, `krunner`, `kwin`, `kxkb`) plus hardware/WM support for Meta key capture.
- **Integration role**: Modern KDE-style mapping centered on Meta for workspace/window management.
- **Risks**:
  - Meta key may be intercepted by compositor/firmware/session policy.
  - Legacy apps may still expect Alt-based WM operations.
  - Some bindings use uncommon keys (`ScrollLock`, `Pause`, `Menu`) with poor laptop coverage.
- **Study notes**: Canonical reference for Meta-first behavior and dual-binding syntax.

### `sources/desktop/plasma-desktop/kcms/keys/schemes/mac4.kksrc`
- **Purpose**: Mac-like shortcut profile while still in KDE global shortcut schema format.
- **Important symbols/config**:
  - `Uses Win Modifier=true`.
  - Mac-style screenshot bindings (`Ctrl+Shift+3/4`).
  - Window/desktop traversal swaps typical KDE expectations (`Ctrl+Tab` for window walk; `Alt+Tab` for desktop walk).
- **Dependencies**: Requires same action providers; ergonomic value depends on keyboard layout matching expected modifier placement.
- **Integration role**: Compatibility profile for users migrating from macOS habits.
- **Risks**:
  - Semantic inversion of Tab-based navigation can confuse mixed-environment users.
  - Conflicts likely with app-level `Ctrl+Tab` tab switching.
  - Name implies Mac behavior, but several core bindings remain KDE-like (`Alt+F4`, `Alt+F3`).
- **Study notes**: Hybrid profile, not strict macOS parity; useful for migration compromise.

### `sources/desktop/plasma-desktop/kcms/keys/schemes/unix3.kksrc`
- **Purpose**: UNIX-style scheme with conservative/default-disabled clipboard/screenshot bindings.
- **Important symbols/config**:
  - `Uses Win Modifier=false`.
  - Klipper popup/action disabled (`none`), screenshot shortcuts disabled.
  - Window management uses classic function-key style (`Alt+F5/F6`, `Alt+Shift+F3`, `Alt+F11`).
- **Dependencies**: Same consumers; especially KWin action IDs for legacy-style operations.
- **Integration role**: Emulates traditional UNIX WM habits over KDE infrastructure.
- **Risks**:
  - Some choices are counterintuitive in KDE context (`Window Minimize=Alt+F4`, `Window Close=none`).
  - High collision potential with terminal/editor Alt+Fn bindings.
  - Reduced discoverability due to many disabled modern conveniences.
- **Study notes**: Good case for tracing historical shortcut migration and backwards-compat behavior.

### `sources/desktop/plasma-desktop/kcms/keys/schemes/win3.kksrc`
- **Purpose**: Windows-like profile for systems **without Win key usage**.
- **Important symbols/config**:
  - `Uses Win Modifier=false`.
  - Keeps core Windows-like interactions (`Alt+Tab`, `Alt+F4`, `Alt+Space`).
  - Most KDE-specific actions are disabled (`none`), minimizing non-Windows behaviors.
- **Dependencies**: Same KGlobalAccel ecosystem; relies less on Meta-capable keyboards.
- **Integration role**: Compatibility preset for older keyboards or users avoiding Win/Meta shortcuts.
- **Risks**:
  - Sparse bindings can make KDE features feel “missing.”
  - `Ctrl+Alt+Del` mapped to “Show System Activity” may differ from user expectation.
  - Desktop switching mapped to `Alt+Shift+Tab` can conflict conceptually with reverse window cycling.
- **Study notes**: Intentionally minimal; useful as a low-conflict baseline.

### `sources/desktop/plasma-desktop/kcms/keys/schemes/win4.kksrc`
- **Purpose**: Windows-like profile that actively uses Win/Meta key.
- **Important symbols/config**:
  - `Uses Win Modifier=true`.
  - KRunner on `Meta+R`; desktop switching on `Meta+F1..F10`; desktop walk on `Meta+Tab`.
  - Keeps Windows-familiar `Alt+Tab`, `Alt+F4`, `Alt+Space`.
- **Dependencies**: Same action providers plus Meta capture reliability.
- **Integration role**: Bridge between Windows muscle memory and KDE Meta-driven workspace controls.
- **Risks**:
  - Potential conflict with desktop shell global Win-key behavior.
  - Inconsistent Windows parity (`Meta+R` vs common Windows `Win+R` run dialog semantics may still differ in result UX).
  - Many unbound actions limit advanced window-management discoverability.
- **Study notes**: Cleaner than `win3` for Meta-capable setups; likely default migration target for modern keyboards.

### `sources/desktop/plasma-desktop/kcms/keys/schemes/wm3.kksrc`
- **Purpose**: WindowMaker-inspired shortcut preset with numeric desktop targeting.
- **Important symbols/config**:
  - No explicit `Uses Win Modifier` line in shown content.
  - Desktop switching uses `Alt+1..9` and `Alt+Shift+1..7` for 10–16.
  - Window-to-desktop move bindings on `Ctrl+Alt+<n>` and `Ctrl+Alt+Shift+<n>`.
- **Dependencies**: Strong dependence on KWin virtual desktop action IDs (1–16) and stable numbering semantics.
- **Integration role**: Power-user profile optimized for direct desktop addressing and quick window moves.
- **Risks**:
  - `Alt+number` frequently conflicts with app menus/input methods.
  - Missing explicit Win-modifier flag may cause ambiguity in profile-selection UI/logic if default behavior changes.
  - High shortcut density increases accidental activation risk.
- **Study notes**: Best profile for studying numeric desktop command patterns and large virtual-desktop workflows.

### Cross-file observations
- **Common structure**: `[Settings]`, translated `Name[*]`, then per-component `[...][Global Shortcuts]` blocks with `action=value`.
- **Core semantics**:
  - `none` = explicit unbind.
  - `;` = alternate bindings for one action.
- **Primary integration boundary**: These are data-only preset manifests; correctness depends on external action names remaining stable across Plasma components.
- **Research follow-up**: Verify loader/parsing logic in KCM keys module to confirm behavior when `Uses Win Modifier` is absent (as in `wm3`).

