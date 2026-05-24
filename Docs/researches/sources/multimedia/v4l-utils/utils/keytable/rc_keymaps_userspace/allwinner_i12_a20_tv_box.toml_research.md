# Research: sources/multimedia/v4l-utils/utils/keytable/rc_keymaps_userspace/allwinner_i12_a20_tv_box.toml

Source group: `group-026317-93fa5971bd01`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/v4l-utils/utils/keytable/rc_keymaps_userspace/allwinner_ba10_tv_box.toml`
- Purpose: Userspace keymap for an Allwinner BA10 TV box IR remote.
- Important symbols/configuration: One `[[protocols]]` block named `allwinner_ba10_tv_box`, protocol `nec`, with scancodes mapped to navigation/media/system keys (`KEY_UP`, `KEY_OK`, `KEY_HOME`, `KEY_MENU`, volume, prev/next/playpause, `KEY_POWER`).
- Dependencies: Linux IR/keytable stack recognizing `nec` frames and these Linux input keycodes.
- Integration role: Loaded by `ir-keytable`/v4l-utils to translate raw IR scancodes into kernel input events.
- Risks: If receiver protocol/encoding differs from NEC or device uses different scancode set, keys will misfire or be unmapped.
- Study notes: Small map focused on D-pad + media control; no numeric keypad entries.

### `sources/multimedia/v4l-utils/utils/keytable/rc_keymaps_userspace/allwinner_i12_a20_tv_box.toml`
- Purpose: Userspace keymap for Allwinner i12/A20 TV box remote.
- Important symbols/configuration: Single `nec` protocol map with mixed numeric (`0-9`), navigation (`UP/DOWN/LEFT/RIGHT/OK`), launcher/system (`HOMEPAGE`, `POWER`, `MENU`, `CONTEXT_MENU`), browser (`KEY_WWW`), and media/volume keys.
- Dependencies: NEC decoding plus Linux keycode namespace.
- Integration role: Provides full remote usability (digits + navigation + media) when attached IR receiver is configured to this map.
- Risks: Dense low-byte scancode set (`0x00..0x4b`) can conflict with wrong protocol selection; `KEY_BACKSPACE`/`KEY_BACK` semantic differences may affect apps.
- Study notes: More complete than many TV-box maps; includes both `KEY_MENU` and `KEY_CONTEXT_MENU`.

### `sources/multimedia/v4l-utils/utils/keytable/rc_keymaps_userspace/dish_network.toml`
- Purpose: Custom timing-based keymap for Dish Network remote(s).
- Important symbols/configuration: `pulse_distance` protocol with explicit signal timing (`header_pulse/space`, `bit_pulse`, `bit_0_space`, `bit_1_space`, `bits=16`, `trailer_pulse`, `header_optional`). Large scancode map includes source-selection, transport, color keys, numeric keypad, and provider-specific functions (`KEY_MEDIA`, `KEY_PVR`, `KEY_SCREEN`).
- Dependencies: Receiver/decoder path must support raw pulse-distance decoding with these timings; Linux keycodes used for mapping.
- Integration role: Encodes both protocol definition and key mapping, enabling nonstandard IR remotes without relying on built-in protocol presets.
- Risks: Timing tolerances are hardware/environment sensitive; slight mismatch can cause dropped or wrong decodes. Some keys are mapped to approximate Linux equivalents (semantic drift possible).
- Study notes: Comments reference MythTV configuration lineage; includes duplicate conceptual functions (`KEY_TV` used in multiple contexts).

### `sources/multimedia/v4l-utils/utils/keytable/rc_keymaps_userspace/empty.toml`
- Purpose: Explicit “no protocol” keytable.
- Important symbols/configuration: One protocol entry with `protocol = "none"`.
- Dependencies: Keytable loader support for `none`.
- Integration role: Useful as a null/disable map to prevent IR decoding/mapping.
- Risks: If applied unintentionally, all remote input appears nonfunctional.
- Study notes: Minimal sentinel config; no scancode table.

### `sources/multimedia/v4l-utils/utils/keytable/rc_keymaps_userspace/imon_rsc.toml`
- Purpose: Keymap for iMON RSC devices with both NECX-style IR codes and `imon_rsc` protocol support.
- Important symbols/configuration: First block uses `protocol="nec"` with `variant="necx"` and many 24-bit-like scancodes (`0x8010xx`) mapped to keyboard/mouse/media keys, including `BTN_LEFT/RIGHT/MIDDLE`. Second block declares `protocol="imon_rsc"` (no explicit scancode table in that block).
- Dependencies: Support for NECX decoding, iMON-specific protocol handling, and input subsystem acceptance of both `KEY_*` and `BTN_*`.
- Integration role: Hybrid mapping for remotes that emulate keyboard/mouse-like controls plus media keys.
- Risks: Mixed button/key domains can produce unexpected behavior in apps; duplicate mappings (`KEY_STOP` appears on multiple scancodes) may complicate troubleshooting.
- Study notes: Presence of both protocol blocks suggests compatibility layering: explicit NECX map plus protocol declaration for native iMON handling.

### `sources/multimedia/v4l-utils/utils/keytable/rc_keymaps_userspace/mce_keyboard.toml`
- Purpose: Microsoft Media Center remote keyboard mapping combining RC6 MCE and dedicated `mce_kbd`.
- Important symbols/configuration: First block named `rc6_mce` with `protocol="rc6"` and `variant="rc6_mce"`; extensive scancode table for media, navigation, color, TV/radio, power, brightness, messenger, etc. Second block declares `protocol="mce_kbd"` for standard keyboard key path.
- Dependencies: Receiver/driver must decode both RC6 MCE and MCE keyboard protocol streams.
- Integration role: Dual-protocol setup allows one physical device to emit both remote-control commands and keyboard-like input.
- Risks: Missing either protocol in runtime config causes partial functionality; overlapping semantic keys (`KEY_PLAYPAUSE` on multiple codes) may vary across applications.
- Study notes: File comments clearly document split-protocol behavior; this is a reference example of multi-protocol remote definitions.

### `sources/multimedia/v4l-utils/utils/keytable/rc_keymaps_userspace/samsung_ak59_00125a.toml`
- Purpose: Samsung AK59-00125A remote mapping with two protocol families.
- Important symbols/configuration: First block uses raw `pulse_distance` timings for core TV controls (power/input/volume/channel/mute). Second block uses `samsung36` with broad Blu-ray/Smart Hub command set (numeric keys, transport, menus, arrows, color keys, search, repeat).
- Dependencies: Decoder support for both explicit pulse-distance timing and `samsung36`; Linux keycode compatibility.
- Integration role: Consolidates multi-mode remote behavior where different button groups may emit different protocol encodings.
- Risks: Dual-protocol setups can fail partially if only one decoder is active; duplicate logical concepts (`KEY_VENDOR` used for different labeled buttons) may reduce app-level specificity.
- Study notes: Good example of a single handset needing multiple protocol entries; comments preserve original button-label intent.

### `sources/multimedia/v4l-utils/utils/keytable/rc_keymaps_userspace/wobo_i5.toml`
- Purpose: Compact NEC keymap for WOBO i5 remote.
- Important symbols/configuration: One `nec` protocol with 8 scancode mappings: power, D-pad, play/pause, menu, back.
- Dependencies: NEC decode path and standard keycode mapping.
- Integration role: Minimal operational map for basic navigation/media control.
- Risks: Very limited key coverage; unmapped buttons (if present on hardware) will not generate expected actions.
- Study notes: Lean baseline map; useful for constrained remotes or starter configs.

