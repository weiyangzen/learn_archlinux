# Research: sources/input/libxkbcommon/test/data/compat/merge_modes_defaults

Source group: `group-022755-bf10fb141621`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: [sources/input/libxkbcommon/test/data/compat/accessx](/home/sansha/Github/learn_archlinux/sources/input/libxkbcommon/test/data/compat/accessx)
- Purpose: Defines AccessX compatibility snippets; `basic` only enables `AccessXKeys`, while `full` maps many `*_Enable` keysyms to control toggles.
- Important symbols/config: `interpret AccessX_Enable`, `AccessX_Feedback_Enable`, `RepeatKeys_Enable`, `SlowKeys_Enable`, `BounceKeys_Enable`, `StickyKeys_Enable`, `MouseKeys_Enable`, etc., all using `LockControls(...)`.
- Dependencies: Relies on XKB control names (`AccessXKeys`, `MouseKeysAccel`, `Overlay1`, `AudibleBell`) and keysym interpretations resolved by compat loading.
- Integration role: Used as a composable partial, notably via `accessx(full)` in higher-level compat bundles.
- Risks/study notes: Good for testing control-lock action parsing breadth; regression risk is incorrect control bit mapping or missing keysym-to-interpret resolution.

### FILE: [sources/input/libxkbcommon/test/data/compat/basic](/home/sansha/Github/learn_archlinux/sources/input/libxkbcommon/test/data/compat/basic)
- Purpose: Baseline compat behavior for lock/mod/group handling plus LED defaults; also includes virtual-modifier-focused test variants.
- Important symbols/config: `virtual_modifiers NumLock,AltGr`; defaults like `interpret.repeat=False`, `setMods.clearLocks=True`; key interprets for `Shift_Lock`, `Num_Lock`, `Mode_switch`, catch-all `Any+Any`.
- Dependencies: Includes `ledcaps` and `lednum`; depends on real modifiers (`Shift`, `Lock`) and virtual modifier/group machinery.
- Integration role: Core compatibility foundation likely included by broader definitions (`complete`); also provides positive/negative cases for virtual modifier rules.
- Risks/study notes: `Any+Any` can be broad and order-sensitive; `invalid-pure-virtual-modifiers` is explicitly a parser/validator edge-case fixture.

### FILE: [sources/input/libxkbcommon/test/data/compat/caps](/home/sansha/Github/learn_archlinux/sources/input/libxkbcommon/test/data/compat/caps)
- Purpose: Special handling for `Caps_Lock`, including explicit unlock timing semantics.
- Important symbols/config: `caps_lock` maps `Caps_Lock -> LockMods(Lock)`; `unlock-on-release` uses `unlockOnPress=false`; `unlock-on-press` uses `unlockOnPress`.
- Dependencies: Relies on `LockMods` action semantics and `interpret.repeat=False` behavior in lock/unlock cases.
- Integration role: Provides selectable caps behavior variants and is referenced by aggregate compat (`caps(caps_lock)`).
- Risks/study notes: Press-vs-release semantics are subtle and prone to behavioral regression if default action flags change.

### FILE: [sources/input/libxkbcommon/test/data/compat/complete](/home/sansha/Github/learn_archlinux/sources/input/libxkbcommon/test/data/compat/complete)
- Purpose: Full composed compatibility profile.
- Important symbols/config: `include "basic"` then `augment` chain: `iso9995`, `mousekeys`, `accessx(full)`, `misc`, `xfree86`, `level5`, `caps(caps_lock)`.
- Dependencies: Strongly depends on all referenced compat fragments and merge semantics (`include` vs `augment`).
- Integration role: Top-level integration test target for combined behavior.
- Risks/study notes: Ordering/merge conflicts are key; this file is ideal for end-to-end compat composition testing.

### FILE: [sources/input/libxkbcommon/test/data/compat/iso9995](/home/sansha/Github/learn_archlinux/sources/input/libxkbcommon/test/data/compat/iso9995)
- Purpose: ISO9995-style level/group switching behavior.
- Important symbols/config: `virtual_modifiers LevelThree,AltGr`; interprets for `ISO_Level3_*` shift/latch/lock and `ISO_*_Group` latch/next/prev/first/last; indicator `"Group 2"`.
- Dependencies: Depends on virtual modifier mapping and `LockGroup`/`LatchGroup` action semantics.
- Integration role: Provides standardized multi-level/multi-group behavior for broader compat profiles.
- Risks/study notes: Group indexing and lock/latch distinctions are easy failure points; verify indicator group masks (`All-Group1`) carefully.

### FILE: [sources/input/libxkbcommon/test/data/compat/iso9995-v2](/home/sansha/Github/learn_archlinux/sources/input/libxkbcommon/test/data/compat/iso9995-v2)
- Purpose: Variant tests for group lock timing and symbolic group bounds.
- Important symbols/config: `lockOnPress` vs `lockOnRelease` via `LockGroup(..., lockOnRelease[=false])`; `group_bounds` uses `group=first|last`.
- Dependencies: Depends on parser support for boolean action args and symbolic group keywords.
- Integration role: Focused regression tests for newer/alternate `LockGroup` argument semantics.
- Risks/study notes: High value for catching default-boolean interpretation bugs and bounds handling regressions.

### FILE: [sources/input/libxkbcommon/test/data/compat/ledcaps](/home/sansha/Github/learn_archlinux/sources/input/libxkbcommon/test/data/compat/ledcaps)
- Purpose: Maps `"Caps Lock"` indicator to different state sources.
- Important symbols/config: Variants `caps_lock`, `group_lock`, `shift_lock`; uses `whichModState=Locked`, `groups=All-group1`, and `!allowExplicit`.
- Dependencies: Depends on indicator evaluation for modifier-state vs group-state paths.
- Integration role: Reusable LED fragment included by other compat files.
- Risks/study notes: Case/style around group tokens (`group1` vs `Group1`) can expose parser normalization issues.

### FILE: [sources/input/libxkbcommon/test/data/compat/lednum](/home/sansha/Github/learn_archlinux/sources/input/libxkbcommon/test/data/compat/lednum)
- Purpose: Same pattern as `ledcaps`, but for `"Num Lock"` LED.
- Important symbols/config: Default ties to `NumLock` locked mod state; alternates for group lock and shift lock.
- Dependencies: Requires `NumLock` virtual/real modifier alignment and indicator resolution logic.
- Integration role: Included from baseline compat to provide default Num Lock LED semantics.
- Risks/study notes: Useful for checking that indicator binding follows current effective modifier mapping, not stale declarations.

### FILE: [sources/input/libxkbcommon/test/data/compat/leds](/home/sansha/Github/learn_archlinux/sources/input/libxkbcommon/test/data/compat/leds)
- Purpose: Exhaustive indicator-group-state matrix test.
- Important symbols/config: Multiple indicators using `whichGroupState` values (`Base`, `Latched`, `Locked`, `Effective`, combinations) and group selectors (`0`, `All`, `All-Group1`, `Group2`, `Group3`).
- Dependencies: Depends on group-state mask parser and indicator matching logic.
- Integration role: Specialized fixture for verifying LED computation across group state dimensions.
- Risks/study notes: Rich combination coverage; prime candidate for regressions in bitmask combination handling.

### FILE: [sources/input/libxkbcommon/test/data/compat/ledscroll](/home/sansha/Github/learn_archlinux/sources/input/libxkbcommon/test/data/compat/ledscroll)
- Purpose: Configures `"Scroll Lock"` indicator mappings.
- Important symbols/config: Default uses `allowExplicit` + locked `ScrollLock`; variants for `group1_lock`, `group_lock`, and `shift_lock`.
- Dependencies: Depends on explicit indicator allowance behavior and group/mod-state indicator routing.
- Integration role: Included by `misc` to tie Scroll Lock behavior to broader compat setup.
- Risks/study notes: `allowExplicit` vs `!allowExplicit` differences are behaviorally significant and easy to miss.

### FILE: [sources/input/libxkbcommon/test/data/compat/level3-v2](/home/sansha/Github/learn_archlinux/sources/input/libxkbcommon/test/data/compat/level3-v2)
- Purpose: Tests `LatchMods` timing for LevelThree latch behavior.
- Important symbols/config: `latchOnPress` and `latchOnRelease` partials; `ISO_Level3_Latch` actions with explicit `latchOnPress` true/false.
- Dependencies: Depends on `virtual_modifiers LevelThree` and latch action argument parsing.
- Integration role: Narrow regression fixture for level-3 latch timing semantics.
- Risks/study notes: Confirms boolean default inversion logic; good for parsing and behavioral parity checks.

### FILE: [sources/input/libxkbcommon/test/data/compat/level5](/home/sansha/Github/learn_archlinux/sources/input/libxkbcommon/test/data/compat/level5)
- Purpose: Implements Level5 shift/latch/lock behaviors and a lock variant using real `NumLock`.
- Important symbols/config: Default `virtual_modifiers LevelFive` with `ISO_Level5_*`; `level5_lock` maps `ISO_Level5_Lock` to `LockMods(NumLock)`.
- Dependencies: Interacts with types/symbols conventions noted in comments (`types/level5`, `symbols/level5(lock)`).
- Integration role: Added in `complete` profile to support higher-level key levels.
- Risks/study notes: Real-modifier lock workaround is intentional; can conflict with standard NumLock expectations if composed poorly.

### FILE: [sources/input/libxkbcommon/test/data/compat/merge_modes](/home/sansha/Github/learn_archlinux/sources/input/libxkbcommon/test/data/compat/merge_modes)
- Purpose: Auto-generated fixture validating merge-mode behavior (`default`, `augment`, `override`, `replace`) for compat entries.
- Important symbols/config: Parallel `base-*` and `update-*` blocks; explicit changed/unchanged/new annotations for interprets and indicators.
- Dependencies: Depends on merge engine semantics across scalar fields, interpret entries, and indicator entries.
- Integration role: Canonical parser/merging regression dataset (script-generated for consistency).
- Risks/study notes: High-value for catching merge precedence bugs; do not hand-edit unless regeneration workflow is updated.

### FILE: [sources/input/libxkbcommon/test/data/compat/merge_modes_defaults](/home/sansha/Github/learn_archlinux/sources/input/libxkbcommon/test/data/compat/merge_modes_defaults)
- Purpose: Tests default-field behavior plus `augment`/override interactions at attribute and object levels.
- Important symbols/config: Repeated assignments to `interpret.repeat`, `interpret.virtualmod`, `SetGroup.group`; `interpret` and `indicator` blocks showing effective/ineffective augment cases.
- Dependencies: Requires nuanced handling of implicit vs explicit prior values.
- Integration role: Fine-grained semantic fixture for field-level merge defaults.
- Risks/study notes: Distinguishing “implicit already set” from “unset” is key; this file stresses that distinction directly.

### FILE: [sources/input/libxkbcommon/test/data/compat/merge_modes_vmods](/home/sansha/Github/learn_archlinux/sources/input/libxkbcommon/test/data/compat/merge_modes_vmods)
- Purpose: Focused test for virtual-modifier declaration merge semantics.
- Important symbols/config: Base `virtual_modifiers` plus `augment`/`override` entries with undefined (`U*`), zero/none (`Z*`), and explicit masks (`M*`).
- Dependencies: Depends on vmod name allocation and explicit value assignment logic.
- Integration role: Isolates vmod-specific merge behavior from broader compat complexity.
- Risks/study notes: Useful for detecting collisions, reassignment errors, and treatment differences between `none`, `0`, and explicit masks.

### FILE: [sources/input/libxkbcommon/test/data/compat/misc](/home/sansha/Github/learn_archlinux/sources/input/libxkbcommon/test/data/compat/misc)
- Purpose: Miscellaneous useful key interpretations plus ScrollLock and shift-left quirk handling.
- Important symbols/config: Declares virtual modifiers `Alt,Meta,Super,Hyper,ScrollLock`; interprets left/right variants with `SetMods`; `Terminate_Server`; includes `ledscroll` and `misc(assign_shift_left_action)`.
- Dependencies: Depends on mod-map behavior (`modMapMods`) and include composition.
- Integration role: Broad utility layer in `complete` profile, covering common non-core keysyms.
- Risks/study notes: Contains a deliberate workaround (`assign_shift_left_action`) for symbol mapping quirks; fragile if underlying symbols behavior changes.

### FILE: [sources/input/libxkbcommon/test/data/compat/mousekeys](/home/sansha/Github/learn_archlinux/sources/input/libxkbcommon/test/data/compat/mousekeys)
- Purpose: Keyboard-driven pointer control mappings (move, click, drag, default button, acceleration toggle).
- Important symbols/config: Keypad/F-key interprets to `MovePtr`, `PointerButton`, `LockPointerButton`, `SetPtrDflt`; `Pointer_*` keysyms; toggles `MouseKeys` and `MouseKeysAccel`; indicator `"Mouse Keys"` with `indicatorDrivesKeyboard`.
- Dependencies: Depends on pointer-action support and control-lock semantics.
- Integration role: Adds accessibility/keyboard mouse capabilities in aggregate compat profiles.
- Risks/study notes: Very broad mapping surface; regression risk includes wrong button defaults, repeat behavior transitions, and legacy keypad alias handling.

### FILE: [sources/input/libxkbcommon/test/data/compat/pc](/home/sansha/Github/learn_archlinux/sources/input/libxkbcommon/test/data/compat/pc)
- Purpose: Minimal PC-centric compat snippet for Alt virtual modifier setup.
- Important symbols/config: `virtual_modifiers Alt`; `interpret Alt_L+Any` and `Alt_R+Any` map via `modMapMods`; `setMods.clearLocks=True`.
- Dependencies: Relies on real Alt mapping in symbol/modmap layers.
- Integration role: Lightweight fallback or focused test fixture for Alt handling.
- Risks/study notes: Minimal by design; behavior depends heavily on external modmap assignments.

### FILE: [sources/input/libxkbcommon/test/data/compat/recursive](/home/sansha/Github/learn_archlinux/sources/input/libxkbcommon/test/data/compat/recursive)
- Purpose: Recursion/cycle fixture for include resolution.
- Important symbols/config: `foo` includes `recursive`; `bar` includes `recursive(baz)`; `baz` includes `recursive(bar)`.
- Dependencies: Exercises include loader cycle detection and section targeting.
- Integration role: Negative/robustness test for recursive include handling.
- Risks/study notes: Must fail safely; important for preventing infinite recursion or stack growth.

### FILE: [sources/input/libxkbcommon/test/data/compat/xfree86](/home/sansha/Github/learn_archlinux/sources/input/libxkbcommon/test/data/compat/xfree86)
- Purpose: Special keysyms for VT switching and XFree86 private actions.
- Important symbols/config: `XF86_Switch_VT_1..12 -> SwitchScreen`; logging/window-tree and video-mode keysyms use `Private(type=0x86, data=...)`; `grab_break` partial adds ungrab/cleargrab actions.
- Dependencies: Depends on action handlers for `SwitchScreen` and `Private` payload interpretation.
- Integration role: Legacy/system-control key integration in broader compat sets.
- Risks/study notes: Private action payload strings are opaque contracts; parser may accept them while runtime support varies by environment.

