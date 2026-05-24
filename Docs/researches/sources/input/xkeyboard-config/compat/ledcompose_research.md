# Research: sources/input/xkeyboard-config/compat/ledcompose

Source group: `group-022804-c7023310008e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/input/xkeyboard-config/compat/README`
- **Purpose:** Explains XKB compatibility state handling for XKB-unaware clients when keyboard group info cannot be represented directly in core protocol modifier semantics.
- **Important symbols/config:** Defines three compatibility state views: compatibility state, compatibility lookup state, compatibility grab state; group compatibility map remaps group to core modifier bits.
- **Dependencies:** Conceptual dependency on X core protocol event `state` field and XKB extension behavior in Xlib/toolkits.
- **Integration role:** Serves as architectural rationale for `compat/*` maps that emulate group behavior through modifiers and LEDs/actions.
- **Risks:** Clients parsing raw core `state`/keymap directly may mis-handle events; remapping is “similar effects when possible,” not exact equivalence.
- **Study notes:** Track differences between effective/group/lookup/grab states; this is key to understanding why many compat files lock/latch modifiers and map groups to `Mod5`.

## `sources/input/xkeyboard-config/compat/accessx`
- **Purpose:** Binds AccessX-related keysyms to toggling keyboard accessibility controls.
- **Important symbols/config:** `interpret AccessX_*` -> `LockControls(...)`; `basic` only enables `AccessXKeys`, `full` adds feedback, repeat, slow/bounce/sticky keys, mouse keys, overlays, audible bell.
- **Dependencies:** Uses XKB controls (`AccessXKeys`, `MouseKeysAccel`, etc.).
- **Integration role:** Optional accessibility augmentation, typically layered by higher-level compat maps.
- **Risks:** Control toggles are powerful; accidental activation can alter typing/pointer behavior.
- **Study notes:** Compare `basic` vs `full` to see minimal vs complete accessibility surfaces.

## `sources/input/xkeyboard-config/compat/basic`
- **Purpose:** Minimal default compatibility behavior (locks, mode switch, common LEDs).
- **Important symbols/config:** Declares `virtual_modifiers NumLock`; core interprets for `Shift_Lock`, `Lock`, `Num_Lock`, `Mode_switch`, fallback `Any+Any`; maps groups 2–4 to `Mod5`; includes `ledcaps`, `lednum`; defines `"Shift Lock"` indicator.
- **Dependencies:** Includes `ledcaps` and `lednum`.
- **Integration role:** Foundational baseline used by complete profiles.
- **Risks:** Group-to-`Mod5` mapping is coarse; can surprise software expecting strict group semantics.
- **Study notes:** The `Any+Any -> SetMods(modMapMods)` fallback is central to generic modifier propagation.

## `sources/input/xkeyboard-config/compat/caps`
- **Purpose:** Specialized Caps behavior variants.
- **Important symbols/config:** `caps_lock` explicitly interprets `Caps_Lock` as `LockMods(Lock)` independent of key’s base-level binding; `shiftlock` includes `ledcaps(shift_lock)`.
- **Dependencies:** `shiftlock` depends on `ledcaps`.
- **Integration role:** Optional override used to decouple Caps action from symbol-level mapping.
- **Risks:** Mixing with exotic symbol layouts can produce non-obvious lock semantics.
- **Study notes:** Useful when `Caps_Lock` keysym is not on level1 but lock behavior is still desired.

## `sources/input/xkeyboard-config/compat/complete`
- **Purpose:** Assembles a broad “full-featured” compatibility profile.
- **Important symbols/config:** Includes `basic`; augments `iso9995`, `mousekeys`, `accessx(full)`, `misc`, `xfree86`, `level5`, `caps(caps_lock)`.
- **Dependencies:** High fan-in across many compat modules.
- **Integration role:** Primary composition entrypoint for comprehensive desktop behavior.
- **Risks:** Large combined surface increases interaction risk (e.g., key interpretations overlap/override).
- **Study notes:** Read this first to understand default stack order and feature layering.

## `sources/input/xkeyboard-config/compat/grab`
- **Purpose:** Small profile for grab-break key actions.
- **Important symbols/config:** `break_actions` includes `xfree86(grab_break)`.
- **Dependencies:** Depends entirely on `xfree86` partial section.
- **Integration role:** Reusable include for ungrab/clear-grab shortcuts.
- **Risks:** Grab-breaking actions can disrupt apps relying on pointer/keyboard grabs.
- **Study notes:** Thin alias module; behavior lives in `xfree86`.

## `sources/input/xkeyboard-config/compat/grp_led`
- **Purpose:** Group-lock visualization presets using standard LEDs.
- **Important symbols/config:** `num` -> `lednum(group_lock)`, `caps` -> `ledcaps(group_lock)`, `scroll` -> `ledscroll(group_lock)`.
- **Dependencies:** `lednum`, `ledcaps`, `ledscroll`.
- **Integration role:** Lets deployments choose which physical LED indicates non-default group.
- **Risks:** Repurposing common LEDs may confuse users expecting Num/Caps/Scroll meaning.
- **Study notes:** This is indicator policy only; group switching logic is elsewhere.

## `sources/input/xkeyboard-config/compat/iso9995`
- **Purpose:** Implements ISO level/group latch/lock semantics (notably Level3 and group switching).
- **Important symbols/config:** `virtual_modifiers LevelThree`; interprets `ISO_Level3_Shift/Latch/Lock` and group keys (`ISO_Next_Group`, etc.); indicator `"Group 2"` for `All-Group1`.
- **Dependencies:** Uses generic lock/latch/group XKB actions.
- **Integration role:** Adds widely used AltGr-like and multi-group behaviors on top of `basic`.
- **Risks:** Group locks/latches can interact unexpectedly with app shortcuts/modifier expectations.
- **Study notes:** Distinguish `+Any` forms (modmap-sensitive) from bare forms (direct action).

## `sources/input/xkeyboard-config/compat/japan`
- **Purpose:** Japanese keyboard-specific compatibility fixes and Kana lock support.
- **Important symbols/config:** `japan` disables default Lock-based interpretation for `Eisu_*`/`Kana_*` via `NoAction`; `kana_lock` defines `virtual_modifiers Kana_Lock`, interprets `Kana_Lock` as `LockGroup(+1)`, adds `"Kana"` indicator.
- **Dependencies:** Uses generic group/indicator machinery.
- **Integration role:** Prevents wrong inherited behavior from second-level symbols and supports dedicated Kana lock hardware.
- **Risks:** Group-based Kana handling assumes specific layout/group design.
- **Study notes:** This file is mostly about *disabling* accidental inherited semantics.

## `sources/input/xkeyboard-config/compat/ledcaps`
- **Purpose:** Defines how Caps Lock LED can represent different states.
- **Important symbols/config:** `caps_lock` ties LED to locked `Lock`; `group_lock` ties LED to non-group1; `shift_lock` ties LED to locked `Shift`.
- **Dependencies:** None internal; consumed by other compat profiles.
- **Integration role:** Reusable indicator behavior module.
- **Risks:** Alternate LED meanings may conflict with user expectations and UI indicators.
- **Study notes:** Same pattern appears in `lednum`/`ledscroll`.

## `sources/input/xkeyboard-config/compat/ledcompose`
- **Purpose:** Compose key latching and indicator support.
- **Important symbols/config:** `virtual_modifiers Compose`; `Multi_key+Any` -> `LatchMods(modMapMods)` with latch-lock rules; `"Compose"` indicator tracks latched `Compose`.
- **Dependencies:** None explicit.
- **Integration role:** Adds visual/state support for compose-sequence workflows.
- **Risks:** Latch behavior can be surprising if users expect one-shot compose semantics only.
- **Study notes:** `allowExplicit` on indicator differs from many lock indicators.

## `sources/input/xkeyboard-config/compat/lednum`
- **Purpose:** Num Lock LED behavior variants.
- **Important symbols/config:** `num_lock` defines `virtual_modifiers NumLock` and locked NumLock LED; `group_lock` and `shift_lock` repurpose LED.
- **Dependencies:** None internal.
- **Integration role:** Shared indicator module referenced by baseline/group policies.
- **Risks:** Repurposing Num LED obscures numeric keypad state.
- **Study notes:** Mirrors `ledcaps` structure closely.

## `sources/input/xkeyboard-config/compat/ledscroll`
- **Purpose:** Scroll Lock LED behavior variants.
- **Important symbols/config:** `scroll_lock` defines `virtual_modifiers ScrollLock`, indicator allows explicit control and tracks locked `ScrollLock`; also group/shift variants.
- **Dependencies:** None internal.
- **Integration role:** Reusable LED policy for Scroll Lock-capable keyboards.
- **Risks:** Explicitly driven indicator may diverge from intuitive lock meaning in some stacks.
- **Study notes:** Scroll indicator differs by allowing explicit control in default variant.

## `sources/input/xkeyboard-config/compat/level5`
- **Purpose:** Adds Level5 shift/latch/lock behavior (higher-level symbol access).
- **Important symbols/config:** `virtual_modifiers LevelFive`; interprets `ISO_Level5_*`; `level5_lock` variant maps `ISO_Level5_Lock` to `NumLock` virtual modifier.
- **Dependencies:** Works with matching types/symbols conventions (comment references `types/level5`, `symbols/level5(lock)`).
- **Integration role:** Extends multi-level keyboard functionality beyond Level3.
- **Risks:** Reusing `NumLock` for Level5 lock can conflict with numeric keypad expectations.
- **Study notes:** Keep default LevelFive path and NumLock-based lock variant conceptually separate.

## `sources/input/xkeyboard-config/compat/misc`
- **Purpose:** Miscellaneous key interpretations for system control and common virtual modifiers.
- **Important symbols/config:** Declares `Alt/Meta/Super/Hyper/ScrollLock`; `Terminate_Server` -> `Terminate`; sets per-keysym `SetMods`; `Scroll_Lock` locks modmap mods; includes `ledscroll` and shift-fix partials.
- **Dependencies:** Includes `ledscroll`, `misc(assign_shift_left_action)`, `misc(assign_shift_right_action)`.
- **Integration role:** Broad compatibility glue for non-alphanumeric behavior and modifier normalization.
- **Risks:** `Terminate_Server` and lock behaviors can be disruptive; override logic may mask custom mappings.
- **Study notes:** Shift fix partials are defensive patches against Caps/Lock option interactions from symbol maps.

## `sources/input/xkeyboard-config/compat/mod_led`
- **Purpose:** Simple indirection module for Compose LED behavior.
- **Important symbols/config:** `compose` includes `ledcompose(compose)`.
- **Dependencies:** `ledcompose`.
- **Integration role:** Compatibility alias/helper for modular include graphs.
- **Risks:** Minimal; only as accurate as underlying `ledcompose` definition.
- **Study notes:** Another thin wrapper file, similar pattern to `grab`.

## `sources/input/xkeyboard-config/compat/mousekeys`
- **Purpose:** Full MouseKeys keyboard-to-pointer action mapping.
- **Important symbols/config:** Keypad and alternative keysyms mapped to `MovePtr`, `PointerButton`, `SetPtrDflt`, `LockPointerButton`; supports Solaris F25/F26/etc aliases; toggles `MouseKeys`/`MouseKeysAccel`; indicator `"Mouse Keys"` driven by keyboard controls.
- **Dependencies:** Uses XKB pointer and control actions heavily.
- **Integration role:** Enables keyboard-only pointer control and button emulation.
- **Risks:** If accidentally enabled, can repurpose keypad unexpectedly; repeat-mode toggles influence pointer speed/behavior.
- **Study notes:** File intentionally flips `interpret.repeat` true for motion section, then false for control keysyms.

## `sources/input/xkeyboard-config/compat/olpc`
- **Purpose:** OLPC-specific mapping of game keys to virtual modifiers.
- **Important symbols/config:** Includes `complete`; defines `Square/Cross/Triangle/Circle`; maps keypad directional symbols to these modifiers via `SetMods`.
- **Dependencies:** Strong dependency on `complete` base.
- **Integration role:** Hardware-profile specialization layered atop full compat stack.
- **Risks:** Reusing keypad symbols for game modifiers may conflict with normal keypad semantics.
- **Study notes:** Good example of extending full profile with platform-specific virtual modifiers.

## `sources/input/xkeyboard-config/compat/pc`
- **Purpose:** Minimal PC-oriented Alt virtual modifier interpretation.
- **Important symbols/config:** `virtual_modifiers Alt`; interprets `Alt_L+Any` and `Alt_R+Any` with `SetMods(modMapMods)`.
- **Dependencies:** None explicit.
- **Integration role:** Lightweight compatibility snippet for Alt handling.
- **Risks:** Minimal but narrow; does not include richer behaviors from `misc`.
- **Study notes:** Useful contrast with `misc` (which defines Alt plus Meta/Super/Hyper/etc).

## `sources/input/xkeyboard-config/compat/pc98`
- **Purpose:** PC-98-flavored minimal compatibility baseline.
- **Important symbols/config:** Similar to `basic` with `NumLock`, `Shift_Lock`, `Mode_switch` (group 2 with `clearLocks`), generic `Any+Any`, group2-4=`Mod5`; explicit indicator blocks for Caps/Num/Shift lock.
- **Dependencies:** Self-contained (no include statements).
- **Integration role:** Alternate baseline tuned for PC-98 behavior.
- **Risks:** Group forcing and clear-lock semantics may differ from mainstream PC expectations.
- **Study notes:** Compare against `compat/basic` to understand platform-specific deltas.

## `sources/input/xkeyboard-config/compat/xfree86`
- **Purpose:** Handles XFree86/Xorg special keysyms (VT switching, private control actions).
- **Important symbols/config:** `XF86_Switch_VT_1..12` -> `SwitchScreen`; logging keys -> `Private(type=0x86, data=...)`; video mode keys -> private `+VMode/-VMode`; `grab_break` partial adds `XF86_Ungrab`/`XF86_ClearGrab`.
- **Dependencies:** Relies on server-side handling of `Private(type=0x86, ...)`.
- **Integration role:** Bridges multimedia/system function keysyms to server operations.
- **Risks:** Private actions are implementation-dependent; VT/grab commands are high-impact.
- **Study notes:** Split between `basic` and `grab_break` enables selective inclusion.

## `sources/input/xkeyboard-config/compat/xtest`
- **Purpose:** Test-oriented compatibility profile to make modifier behavior predictable for synthetic key events.
- **Important symbols/config:** Disables latch-to-lock (`latchMods.latchToLock=False`); uses `SetMods` (not locking actions) for `Shift_Lock`, `Num_Lock`, and generic modifiers; keeps group mapping to `Mod5`; simplified indicators.
- **Dependencies:** None explicit.
- **Integration role:** Supports X Test Suite assumptions (press sets, release clears).
- **Risks:** Not suitable as normal desktop behavior; intentionally diverges from real locking semantics.
- **Study notes:** This file documents a clear test-vs-production tradeoff and why lock/latch features are suppressed.

