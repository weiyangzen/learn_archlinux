# Research: sources/multimedia/v4l-utils/utils/keytable/rc_keymaps/allwinner_i12_a20_tv_box.toml

Source group: `group-026316-ea5722c85c6d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/v4l-utils/utils/keytable/rc_keymaps/adstech_dvb_t_pci.toml`
- Purpose/Config/Deps/Role: ADS Tech DVB-T PCI remote map (`name=adstech_dvb_t_pci`, `protocol=unknown`); maps numeric, transport, color, tuner/media keys; consumed by `ir-keytable` + Linux RC keycode stack to translate raw scancodes.
- Risks/Study: `unknown` protocol relies on driver decode path correctness; review overlapping media keys (`PLAYPAUSE`/`PLAY`) and uncommon keys (`KEY_A`, `KEY_B`, `KEY_DVD`, `KEY_AUX`).

### `sources/multimedia/v4l-utils/utils/keytable/rc_keymaps/af9005.toml`
- Purpose/Config/Deps/Role: AF9005 remote table (`protocol=unknown`) with two scancode sets (0x01xx and 0x00xx) mapping same logical keys; enables compatibility with multiple handset revisions.
- Risks/Study: Duplicate logical mappings can mask wrong handset variant detection; verify both sets are expected for target hardware.

### `sources/multimedia/v4l-utils/utils/keytable/rc_keymaps/alink_dtu_m.toml`
- Purpose/Config/Deps/Role: Alink DTU-M NEC map (`protocol=nec`, `variant=nec`) with compact numeric/channel/volume/power layout; integrates with NEC decoder path.
- Risks/Study: Sparse map (few navigation/media keys); confirm app UX does not depend on missing functions.

### `sources/multimedia/v4l-utils/utils/keytable/rc_keymaps/allwinner_ba10_tv_box.toml`
- Purpose/Config/Deps/Role: Allwinner BA10 TV box NEC keymap; Android-style nav + media + home/menu keys.
- Risks/Study: No numeric keys; intended for launcher/media control only.

### `sources/multimedia/v4l-utils/utils/keytable/rc_keymaps/allwinner_i12_a20_tv_box.toml`
- Purpose/Config/Deps/Role: Allwinner i12 A20 NEC map with numeric keypad, nav cluster, media shortcuts, browser/home keys.
- Risks/Study: Mixed desktop-like keys (`KEY_WWW`, `KEY_BACKSPACE`, `KEY_CONTEXT_MENU`) can behave differently across apps.

### `sources/multimedia/v4l-utils/utils/keytable/rc_keymaps/anysee.toml`
- Purpose/Config/Deps/Role: Anysee NEC map (`variant=nec`) with rich DVB feature keys (EPG, subtitle, language, text, record, colors).
- Risks/Study: Duplicate `KEY_FN` entries and broad function set may create ambiguous app bindings.

### `sources/multimedia/v4l-utils/utils/keytable/rc_keymaps/apac_viewcomp.toml`
- Purpose/Config/Deps/Role: APAC ViewComp table (`protocol=unknown`) for TV workflow: numeric, channel/volume, transport, tuner/search/text.
- Risks/Study: Uses keypad-like keys (`KEY_KPPLUS`, `KEY_KPMINUS`) that some UIs ignore.

### `sources/multimedia/v4l-utils/utils/keytable/rc_keymaps/astrometa_t2hybrid.toml`
- Purpose/Config/Deps/Role: Astrometa T2 Hybrid NEC map; numeric + channel/volume + basic recording/zoom/time.
- Risks/Study: Contains `KEY_AGAIN` and `KEY_TIME` semantics that may be app-specific.

### `sources/multimedia/v4l-utils/utils/keytable/rc_keymaps/asus_pc39.toml`
- Purpose/Config/Deps/Role: ASUS PC39 RC5 map (`variant=rc5`) with full keypad/nav/media/color keys for TV/PVR usage.
- Risks/Study: Includes vendor-ish actions (`KEY_MACRO`, `KEY_PVR`) needing app-side mapping.

### `sources/multimedia/v4l-utils/utils/keytable/rc_keymaps/asus_ps3_100.toml`
- Purpose/Config/Deps/Role: ASUS PS3-100 RC5 map; similar to PC39 but with text/color/home/tv controls tuned to media center flow.
- Risks/Study: Transport keys split across `PLAY`, `PAUSE`, `PLAYPAUSE`; verify expected toggling behavior.

### `sources/multimedia/v4l-utils/utils/keytable/rc_keymaps/ati_tv_wonder_hd_600.toml`
- Purpose/Config/Deps/Role: ATI TV Wonder HD 600 map (`protocol=unknown`), compact and clean TV/PVR navigation layout.
- Risks/Study: Lacks explicit numeric keys; likely intended for UI-driven channel browsing.

### `sources/multimedia/v4l-utils/utils/keytable/rc_keymaps/ati_x10.toml`
- Purpose/Config/Deps/Role: ATI X10 (`protocol=other`) map with many custom alphanumeric function keys (`KEY_A`..`KEY_F`) plus media/TV controls.
- Risks/Study: `protocol=other` and nonstandard keys raise portability risk across input stacks.

### `sources/multimedia/v4l-utils/utils/keytable/rc_keymaps/avermedia.toml`
- Purpose/Config/Deps/Role: Generic AverMedia unknown-protocol map with full numeric/media/color/control set.
- Risks/Study: Includes legacy keys (`KEY_PRINT`, `KEY_CAMERA`, `KEY_SLEEP`) that may need explicit bindings.

### `sources/multimedia/v4l-utils/utils/keytable/rc_keymaps/avermedia_a16d.toml`
- Purpose/Config/Deps/Role: AverMedia A16D map, similar family to `avermedia.toml` with shuffle/list/menu differences.
- Risks/Study: Duplicate-like transport semantics (`KEY_REWIND` appears on multiple scancodes) can confuse stateful players.

### `sources/multimedia/v4l-utils/utils/keytable/rc_keymaps/avermedia_cardbus.toml`
- Purpose/Config/Deps/Role: AverMedia CardBus map with large key surface including edit/save/screen/angle and directional controls.
- Risks/Study: Many non-TV keys increase chance of unmapped actions in modern UIs.

### `sources/multimedia/v4l-utils/utils/keytable/rc_keymaps/avermedia_dvbt.toml`
- Purpose/Config/Deps/Role: AverMedia DVB-T map (`protocol=unknown`) with numeric/media/color keys and switch-video/search controls.
- Risks/Study: `KEY_RECORD` appears on two scancodes; check whether both are intentional alias buttons.

### `sources/multimedia/v4l-utils/utils/keytable/rc_keymaps/avermedia_m135a.toml`
- Purpose/Config/Deps/Role: NEC map with two full scancode banks (`0x02xx/0x03xx` and `0x04xx`) for M135A variants/remotes.
- Risks/Study: Multi-bank layout is powerful but maintenance-heavy; verify both banks are still required by active drivers.

### `sources/multimedia/v4l-utils/utils/keytable/rc_keymaps/avermedia_m733a_rm_k6.toml`
- Purpose/Config/Deps/Role: NEC map matching the `0x04xx` bank seen in `avermedia_m135a`, for RM-K6 handset.
- Risks/Study: High duplication across files suggests potential consolidation but keep separate for stable device matching.

### `sources/multimedia/v4l-utils/utils/keytable/rc_keymaps/avermedia_rm_ks.toml`
- Purpose/Config/Deps/Role: NEC RM-KS map with concise channel/volume/numeric/media/zoom/info set.
- Risks/Study: Fewer navigation keys; ensure workflows do not depend on absent directional pad.

### `sources/multimedia/v4l-utils/utils/keytable/rc_keymaps/avertv_303.toml`
- Purpose/Config/Deps/Role: AVerTV 303 unknown-protocol map; classic TV handset coverage with color keys and transport.
- Risks/Study: Includes `KEY_SHUFFLE` in place of more common media labels; verify intended function.

### `sources/multimedia/v4l-utils/utils/keytable/rc_keymaps/az6027.toml`
- Purpose/Config/Deps/Role: Minimal AZ6027 map containing only `KEY_1`/`KEY_2`, likely placeholder for limited firmware decoding.
- Risks/Study: Extremely incomplete; likely insufficient as standalone keymap.

### `sources/multimedia/v4l-utils/utils/keytable/rc_keymaps/azurewave_ad_tu700.toml`
- Purpose/Config/Deps/Role: Rich NEC map for Azurewave AD-TU700 with full TV/media/navigation/color and extended function keys.
- Risks/Study: Large map with mixed semantics (`KEY_CANCEL`, `KEY_NEW`, keypad plus/minus) increases UI compatibility testing needs.

### `sources/multimedia/v4l-utils/utils/keytable/rc_keymaps/beelink_gs1.toml`
- Purpose/Config/Deps/Role: Beelink GS1 NEC map for Android TV boxes; power/home/back/menu/nav + digits + subtitle/epg.
- Risks/Study: Uses `KEY_CONFIG`/`KEY_MEDIA` which may route differently by compositor.

### `sources/multimedia/v4l-utils/utils/keytable/rc_keymaps/beelink_mxiii.toml`
- Purpose/Config/Deps/Role: Beelink MXIII NEC map; compact nav/home/volume/mute subset.
- Risks/Study: No numeric keys; intended for UI navigation only.

### `sources/multimedia/v4l-utils/utils/keytable/rc_keymaps/behold.toml`
- Purpose/Config/Deps/Role: Behold NECX map with extended 24-bit scancodes and broad TV/PVR control coverage.
- Risks/Study: Contains uncommon keys (`KEY_SLOW`, `KEY_CAMERA`) and protocol variant dependence (`necx`) to validate.

### `sources/multimedia/v4l-utils/utils/keytable/rc_keymaps/behold_columbus.toml`
- Purpose/Config/Deps/Role: Behold Columbus unknown-protocol map; numeric + channel/volume + basic transport.
- Risks/Study: Uses uppercase hex digits inconsistently; parser handles it, but style inconsistency can hinder diff review.

### `sources/multimedia/v4l-utils/utils/keytable/rc_keymaps/budget_ci_old.toml`
- Purpose/Config/Deps/Role: Legacy budget CI map with many legacy/desktop-like keys (`CYCLEWINDOWS`, `RESTART`, `BREAK`).
- Risks/Study: Old semantic choices may not match modern media-center expectations.

### `sources/multimedia/v4l-utils/utils/keytable/rc_keymaps/cec.toml`
- Purpose/Config/Deps/Role: CEC protocol keymap (`protocol=cec`) translating HDMI-CEC UI commands and playback opcodes into Linux keys.
- Risks/Study: Includes overloaded/extended codes (`0x6005...`, duplicated playback keys); verify decoder handling for composite opcodes.

### `sources/multimedia/v4l-utils/utils/keytable/rc_keymaps/cinergy.toml`
- Purpose/Config/Deps/Role: Cinergy unknown-protocol map with numeric/nav/media plus mouse buttons (`BTN_LEFT/BTN_RIGHT`).
- Risks/Study: Mixed keyboard/mouse event model can affect input focus and permission behavior.

### `sources/multimedia/v4l-utils/utils/keytable/rc_keymaps/cinergy_1400.toml`
- Purpose/Config/Deps/Role: Cinergy 1400 map, full numeric/nav/color and transport keys.
- Risks/Study: Slight key-label differences vs `cinergyt2`; compare if cross-device behavior mismatches.

### `sources/multimedia/v4l-utils/utils/keytable/rc_keymaps/cinergyt2.toml`
- Purpose/Config/Deps/Role: Cinergy T2 map (unknown protocol) mirroring 1400 layout using 0x04xx scancodes.
- Risks/Study: Same logical profile with different code space; ensure correct table auto-selection.

### `sources/multimedia/v4l-utils/utils/keytable/rc_keymaps/ct_90405.toml`
- Purpose/Config/Deps/Role: NEC map for CT-90405 TV remote with TV broadcast-style keys (list/program/page, color, media, vendor/player).
- Risks/Study: Includes long scancode `0x40be43` and vendor-specific keys; verify parser and app mappings.

### `sources/multimedia/v4l-utils/utils/keytable/rc_keymaps/d680_dmb.toml`
- Purpose/Config/Deps/Role: D680 DMB unknown-protocol map with numeric/nav/media plus several unknown placeholder keys.
- Risks/Study: Multiple `KEY_UNKNOWN` entries indicate incomplete reverse mapping; candidates for future decoding work.

### `sources/multimedia/v4l-utils/utils/keytable/rc_keymaps/delock_61959.toml`
- Purpose/Config/Deps/Role: DeLock 61959 NECX map with full numeric/nav/channel/volume and media transport.
- Risks/Study: Dual power keys (`KEY_POWER2`, `KEY_POWER`) may need app-level distinction.

### `sources/multimedia/v4l-utils/utils/keytable/rc_keymaps/dib0700_nec.toml`
- Purpose/Config/Deps/Role: Large NEC map for DiB0700 ecosystem, containing multiple bundled remote profiles (`866b`, `7a`, `45xx` blocks).
- Risks/Study: Multi-profile file is high complexity; regression risk when editing shared logical keys across blocks.

### `sources/multimedia/v4l-utils/utils/keytable/rc_keymaps/dib0700_rc5.toml`
- Purpose/Config/Deps/Role: Very large RC5 map for DiB0700 family with many vendor subprofiles (`07xx`, `ebxx`, `1exx`, `1dxx`, etc.).
- Risks/Study: Highest maintenance risk in set due to breadth, duplicate semantics, and mixed key conventions (`KEY_RESERVED`, legacy F-keys).

### `sources/multimedia/v4l-utils/utils/keytable/rc_keymaps/dibusb.toml`
- Purpose/Config/Deps/Role: DiBUSB unknown-protocol map bundling several remote profiles (`00xx`, `86xx`, `80xx` families) in one file.
- Risks/Study: Contains `KEY_UNKNOWN` placeholders and mixed interaction models; profile separation may aid clarity.

### `sources/multimedia/v4l-utils/utils/keytable/rc_keymaps/digitalnow_tinytwin.toml`
- Purpose/Config/Deps/Role: NEC TinyTwin map with numeric/star/pound, full nav, colors, media, and TV/radio/DVD modes.
- Risks/Study: Wide key surface; check consistency of dual power keys and mode switches.

### `sources/multimedia/v4l-utils/utils/keytable/rc_keymaps/digittrade.toml`
- Purpose/Config/Deps/Role: NEC Digittrade map with DVB-centric keys (EPG, subtitle, text, channel/volume, record/play/stop).
- Risks/Study: Sparse numeric coverage in lower codes; ensure no missing keys from original handset.

### `sources/multimedia/v4l-utils/utils/keytable/rc_keymaps/digitv.toml`
- Purpose/Config/Deps/Role: DigiTV unknown-protocol map with many extended F-keys and appliance mode keys (`TV/AUX/DVD/PC/EMAIL/PHONE`).
- Risks/Study: Non-media keys may be ignored by modern media apps; verify desired passthrough to desktop.

### `sources/multimedia/v4l-utils/utils/keytable/rc_keymaps/dish_network.toml`
- Purpose/Config/Deps/Role: Custom pulse-distance protocol definition (timing fields + 16-bit frame) for Dish Network remote.
- Risks/Study: Timing parameters are integration-critical; decoder tolerance/margin can cause flaky recognition under noisy IR.

### `sources/multimedia/v4l-utils/utils/keytable/rc_keymaps/dm1105_nec.toml`
- Purpose/Config/Deps/Role: DM1105 map (`protocol=unknown` despite name) with numeric/channel/volume/nav and record controls.
- Risks/Study: Duplicate `KEY_RECORD` entries and mixed keyboard controls (`TAB`, `ESC`) suggest legacy app expectations.

### `sources/multimedia/v4l-utils/utils/keytable/rc_keymaps/dntv_live_dvb_t.toml`
- Purpose/Config/Deps/Role: DNTV Live DVB-T unknown map: numeric + tuner/search + transport + channel/volume and info.
- Risks/Study: Uses `KEY_ESC` as top-level key; app behavior may differ from `BACK/EXIT`.

### `sources/multimedia/v4l-utils/utils/keytable/rc_keymaps/dntv_live_dvbt_pro.toml`
- Purpose/Config/Deps/Role: Pro variant with large key surface (mode keys, nav, subtitle/language, colors, multimedia).
- Risks/Study: Many dual-purpose controls (`TV2`, `SCREEN`, `ANGLE`) need explicit UX mapping validation.

### `sources/multimedia/v4l-utils/utils/keytable/rc_keymaps/dreambox.toml`
- Purpose/Config/Deps/Role: Dreambox NEC map with two scancode families (`0x32xx` and `0x34xx`) for different Dreambox remotes.
- Risks/Study: Dual-bank coexistence is useful but easy to desync; compare parity of logical actions across banks.

### `sources/multimedia/v4l-utils/utils/keytable/rc_keymaps/dtt200u.toml`
- Purpose/Config/Deps/Role: NEC DTT200U minimal map with numeric/channel/volume/mute/select/power.
- Risks/Study: Limited media/navigation controls; suitable mainly for channel entry + basic control.

### `sources/multimedia/v4l-utils/utils/keytable/rc_keymaps/dvbsky.toml`
- Purpose/Config/Deps/Role: DVB-Sky RC5 map with numeric/nav/media/favorites/list/EPG.
- Risks/Study: `KEY_POWER2` used instead of `KEY_POWER`; confirm expected system behavior.

### `sources/multimedia/v4l-utils/utils/keytable/rc_keymaps/dvico_mce.toml`
- Purpose/Config/Deps/Role: DViCO MCE NEC map, full media-center keyset including mode/source buttons and transport.
- Risks/Study: Has both `KEY_POWER` and `KEY_POWER2`; check wake/shutdown semantics.

### `sources/multimedia/v4l-utils/utils/keytable/rc_keymaps/dvico_portable.toml`
- Purpose/Config/Deps/Role: DViCO Portable NEC map with similar function set to MCE variant plus unknown placeholders.
- Risks/Study: Contains `KEY_UNKNOWN` entries, indicating incomplete reverse-engineering.

### `sources/multimedia/v4l-utils/utils/keytable/rc_keymaps/em_terratec.toml`
- Purpose/Config/Deps/Role: EM Terratec unknown-protocol map with numeric, channel/volume, and basic transport.
- Risks/Study: Sparse nav keys; mainly tuned for linear TV use.

### `sources/multimedia/v4l-utils/utils/keytable/rc_keymaps/empty.toml`
- Purpose/Config/Deps/Role: Sentinel keymap with `protocol="none"`; disables mapping.
- Risks/Study: Useful for testing/disable cases; accidental selection yields no functional IR keys.

### `sources/multimedia/v4l-utils/utils/keytable/rc_keymaps/encore_enltv.toml`
- Purpose/Config/Deps/Role: Encore ENLTV unknown map with broad TV/media/mode/color coverage and many secondary keys.
- Risks/Study: Duplicated semantics (`KEY_MODE`, `KEY_TEXT`, `KEY_CAMERA`) across different scancodes may be intentional aliases.

### `sources/multimedia/v4l-utils/utils/keytable/rc_keymaps/encore_enltv2.toml`
- Purpose/Config/Deps/Role: ENLTV2 unknown map with numeric/nav/channel/volume and transport, plus setup/screen/mode.
- Risks/Study: Mixed ordering and sparse comments; compare with hardware manual for ambiguous keys (`KEY_TIME`, `KEY_TV2`).

### `sources/multimedia/v4l-utils/utils/keytable/rc_keymaps/encore_enltv_fm53.toml`
- Purpose/Config/Deps/Role: ENLTV FM53 map, compact unknown-protocol profile focusing on numeric/channel/volume and record/play/menu.
- Risks/Study: Limited directional/navigation set; verify all required UI paths are reachable.

### `sources/multimedia/v4l-utils/utils/keytable/rc_keymaps/evga_indtube.toml`
- Purpose/Config/Deps/Role: EVGA IndTube unknown map with minimal nav/media/channel/volume set.
- Risks/Study: Small map and no digits; primarily set-top navigation remote.

### `sources/multimedia/v4l-utils/utils/keytable/rc_keymaps/eztv.toml`
- Purpose/Config/Deps/Role: EZTV unknown map with rich multimedia/numeric/nav suite and many mode keys.
- Risks/Study: Has both `KEY_PLAY` and `KEY_PLAYPAUSE`; app must prioritize correctly.

### `sources/multimedia/v4l-utils/utils/keytable/rc_keymaps/flydvb.toml`
- Purpose/Config/Deps/Role: FlyDVB unknown map for TV/radio apps with numeric/channel/volume/media keys.
- Risks/Study: Includes both `KEY_BACK` and transport controls; behavior can vary per frontend.

### `sources/multimedia/v4l-utils/utils/keytable/rc_keymaps/flyvideo.toml`
- Purpose/Config/Deps/Role: FlyVideo unknown map, lighter than FlyDVB, centered on numeric/channel/volume/source toggles.
- Risks/Study: No explicit record/stop/play cluster beyond mode/angle/back/forward.

### `sources/multimedia/v4l-utils/utils/keytable/rc_keymaps/fusionhdtv_mce.toml`
- Purpose/Config/Deps/Role: FusionHDTV MCE unknown map with full MCE-like set (TV/DVD/MP3/setup/favorites/nav/transport/colors).
- Risks/Study: Dense layout and legacy key labels; validate with modern keybinding defaults.

### `sources/multimedia/v4l-utils/utils/keytable/rc_keymaps/gadmei_rm008z.toml`
- Purpose/Config/Deps/Role: Gadmei RM008Z unknown map with numeric/source/media controls and limited nav.
- Risks/Study: `KEY_TAB` mapped as directional-like function may surprise apps.

### `sources/multimedia/v4l-utils/utils/keytable/rc_keymaps/geekbox.toml`
- Purpose/Config/Deps/Role: Geekbox NEC map with minimal Android box controls (power/home/menu/back/nav/volume/screen).
- Risks/Study: No digits/media transport beyond UI controls.

### `sources/multimedia/v4l-utils/utils/keytable/rc_keymaps/genius_tvgo_a11mce.toml`
- Purpose/Config/Deps/Role: Genius TVGo A11MCE unknown map with numeric/channel/volume/nav/color and playback shortcuts.
- Risks/Study: Blends TV and multimedia keys; verify key meaning consistency (`KEY_MODE`, `KEY_LIST`, `KEY_CAMERA`).

### `sources/multimedia/v4l-utils/utils/keytable/rc_keymaps/gotview7135.toml`
- Purpose/Config/Deps/Role: GotView 7135 unknown map with full TV/media controls and several function keys (`F21/F22/F24`).
- Risks/Study: Special F-keys likely app-specific macros; low portability.

### `sources/multimedia/v4l-utils/utils/keytable/rc_keymaps/haupp.toml`
- Purpose/Config/Deps/Role: Haupp unknown map (legacy) with comprehensive numeric/nav/media/color set.
- Risks/Study: Closely related to RC5 Hauppauge maps; confirm driver chooses correct protocol/table pairing.

### `sources/multimedia/v4l-utils/utils/keytable/rc_keymaps/hauppauge.toml`
- Purpose/Config/Deps/Role: Massive Hauppauge RC5 map combining many handset generations (`1e`, `1f`, `1d`, `1c`, plus short codes).
- Risks/Study: Very high complexity/duplication; strong candidate for targeted regression tests when touching.

### `sources/multimedia/v4l-utils/utils/keytable/rc_keymaps/hisi_poplar.toml`
- Purpose/Config/Deps/Role: HiSilicon Poplar NEC map for STB/TV boxes with numeric/nav/volume/channel/menu/home.
- Risks/Study: Includes star/pound and delete; verify text-entry behavior in different UIs.

### `sources/multimedia/v4l-utils/utils/keytable/rc_keymaps/hisi_tv_demo.toml`
- Purpose/Config/Deps/Role: HiSilicon TV demo NEC map with extensive TV controls, colors, paging, media, and custom buttons (`BTN_1/BTN_2`).
- Risks/Study: Mixed KEY/BTN events may need input-layer policy review.

### `sources/multimedia/v4l-utils/utils/keytable/rc_keymaps/imon_mce.toml`
- Purpose/Config/Deps/Role: iMON MCE RC6 map (`variant=rc6_mce`) merging standard MCE codes with HID-like `0x02xxxx` arrows/digits.
- Risks/Study: Multiple code sources map to same actions; de-dup behavior and repeat handling are key study areas.

### `sources/multimedia/v4l-utils/utils/keytable/rc_keymaps/imon_pad.toml`
- Purpose/Config/Deps/Role: iMON PAD proprietary protocol map (`protocol=imon`) including keyboard-like, mouse buttons, media, and app-launch keys.
- Risks/Study: Very heterogeneous event types (keys + buttons + pseudo-HID) can create focus and security edge cases.

### `sources/multimedia/v4l-utils/utils/keytable/rc_keymaps/imon_rsc.toml`
- Purpose/Config/Deps/Role: iMON RSC with NECX scancode map plus secondary `protocol="imon_rsc"` block; bridges media and pointer-style control.
- Risks/Study: Multi-protocol block in one file is unusual; ensure loader applies both correctly.

### `sources/multimedia/v4l-utils/utils/keytable/rc_keymaps/iodata_bctv7e.toml`
- Purpose/Config/Deps/Role: I-O Data BCTV7E unknown map with numeric/source/nav/volume/channel/transport and color-ish controls.
- Risks/Study: Nonstandard key labels (`KEY_L`, `KEY_M`, `KEY_VCR`) require app mapping checks.

### `sources/multimedia/v4l-utils/utils/keytable/rc_keymaps/it913x_v1.toml`
- Purpose/Config/Deps/Role: IT913x v1 NECX map containing two remote families (`61d6xx` and `807fxx`) with numeric/channel/volume/media controls.
- Risks/Study: Multi-family block can mask wrong remote detection if scancode domains overlap.

### `sources/multimedia/v4l-utils/utils/keytable/rc_keymaps/it913x_v2.toml`
- Purpose/Config/Deps/Role: IT913x v2 NECX map with `807fxx` plus `866bxx` family keys.
- Risks/Study: Similar dual-family complexity as v1; compare for drift and unintended inconsistencies.

### `sources/multimedia/v4l-utils/utils/keytable/rc_keymaps/kaiomy.toml`
- Purpose/Config/Deps/Role: Kaiomy unknown map with full numeric/channel/volume/nav/color and basic transport.
- Risks/Study: Contains both `KEY_POWER` and `KEY_POWER2`; decide semantic split.

### `sources/multimedia/v4l-utils/utils/keytable/rc_keymaps/khadas.toml`
- Purpose/Config/Deps/Role: Khadas NEC map, minimal Android box controls (power/nav/home/menu/back/volume/mute).
- Risks/Study: No media transport or numeric keys.

### `sources/multimedia/v4l-utils/utils/keytable/rc_keymaps/khamsin.toml`
- Purpose/Config/Deps/Role: Khamsin NECX map with classic DVB keyset (color/menu/epg/nav/numeric/channel/volume).
- Risks/Study: `KEY_ESC` used for back/exit semantics; verify frontend behavior.

### `sources/multimedia/v4l-utils/utils/keytable/rc_keymaps/kii_pro.toml`
- Purpose/Config/Deps/Role: KII Pro NEC map with full Android+DVB controls, colors, transport, appselect/vendor keys.
- Risks/Study: Includes device/vendor-specific actions (`KEY_VENDOR`, `KEY_APPSELECT`) that may be unmapped.

### `sources/multimedia/v4l-utils/utils/keytable/rc_keymaps/kworld_315u.toml`
- Purpose/Config/Deps/Role: KWorld 315U NEC map with full numeric/nav/channel/volume/colors/transport.
- Risks/Study: Dual power keys and `KEY_LAST` semantics may differ by app.

### `sources/multimedia/v4l-utils/utils/keytable/rc_keymaps/kworld_pc150u.toml`
- Purpose/Config/Deps/Role: KWorld PC150U unknown map with media-centric functions, email/sleep/sysrq extras.
- Risks/Study: Several desktop-oriented keys (`SYSRQ`, `EMAIL`) may be ignored in TV frontends.

### `sources/multimedia/v4l-utils/utils/keytable/rc_keymaps/kworld_plus_tv_analog.toml`
- Purpose/Config/Deps/Role: KWorld Plus TV Analog unknown map, simplified sibling of PC150U.
- Risks/Study: Fewer navigation/extended keys; check parity with hardware silkscreen labels.

### `sources/multimedia/v4l-utils/utils/keytable/rc_keymaps/leadtek_y04g0051.toml`
- Purpose/Config/Deps/Role: Leadtek Y04G0051 NEC map with broad TV/media/navigation, duplicate OK/STOP assignments.
- Risks/Study: Duplicate logical mapping (`KEY_OK`, `KEY_STOP`, `KEY_VIDEO`) warrants verification against physical buttons.

### `sources/multimedia/v4l-utils/utils/keytable/rc_keymaps/lme2510.toml`
- Purpose/Config/Deps/Role: LME2510 NEC map containing multiple vendor code namespaces (`ef12`, `ff40`, `ff00`) in one file.
- Risks/Study: Multi-namespace design is brittle; strong need for targeted hardware regression when editing.

### `sources/multimedia/v4l-utils/utils/keytable/rc_keymaps/manli.toml`
- Purpose/Config/Deps/Role: Manli unknown map with numeric/nav/channel/volume and mode/info/camera keys.
- Risks/Study: Uses `KEY_DIGITS` and `KEY_AGAIN`; frontend support may vary.

### `sources/multimedia/v4l-utils/utils/keytable/rc_keymaps/mce_keyboard.toml`
- Purpose/Config/Deps/Role: Microsoft MCE keyboard hybrid map: RC6 MCE scancodes plus a second `mce_kbd` protocol block for keyboard keys.
- Risks/Study: Multi-protocol behavior is intentional; verify rc6-only consumers don’t miss `mce_kbd` path.

### `sources/multimedia/v4l-utils/utils/keytable/rc_keymaps/mecool_kii_pro.toml`
- Purpose/Config/Deps/Role: Mecool KII Pro NEC map, close to `kii_pro` with small label differences (`LANGUAGE`, `CONTEXT_MENU`, etc.).
- Risks/Study: Near-duplicate with subtle keyname deltas can cause user-visible behavior changes.

### `sources/multimedia/v4l-utils/utils/keytable/rc_keymaps/mecool_kiii_pro.toml`
- Purpose/Config/Deps/Role: Mecool KIII Pro NEC map similar family with record key and numeric-first arrangement.
- Risks/Study: Compare with KII Pro for consistent navigation/media semantics.

### `sources/multimedia/v4l-utils/utils/keytable/rc_keymaps/medion_x10.toml`
- Purpose/Config/Deps/Role: Medion X10 `protocol=other` map with very broad media-center and desktop action coverage.
- Risks/Study: Nonstandard protocol and many app/system keys increase interoperability risk.

### `sources/multimedia/v4l-utils/utils/keytable/rc_keymaps/medion_x10_digitainer.toml`
- Purpose/Config/Deps/Role: Medion X10 Digitainer variant (`other`) tuned for TV/media workflows and numeric controls.
- Risks/Study: Contains both alternate and standard directional codes; verify dedup/priority.

### `sources/multimedia/v4l-utils/utils/keytable/rc_keymaps/medion_x10_or2x.toml`
- Purpose/Config/Deps/Role: Medion X10 OR2X variant with numeric star/pound and strong media transport set.
- Risks/Study: Cross-variant consistency with other Medion X10 maps should be audited.

### `sources/multimedia/v4l-utils/utils/keytable/rc_keymaps/megasky.toml`
- Purpose/Config/Deps/Role: Megasky unknown map with compact channel/volume/nav/media set and a few odd keys (`COFFEE`).
- Risks/Study: Minimal and quirky mapping indicates niche legacy remote behavior.

### `sources/multimedia/v4l-utils/utils/keytable/rc_keymaps/meson.build`
- Purpose/Config/Deps/Role: Build manifest listing all keymap TOML files as `ir_keytable_rc_keymaps` Meson file set; drives install/packaging visibility.
- Risks/Study: Missing or misordered entries can silently exclude keymaps from build artifacts; keep synchronized with directory contents.

### `sources/multimedia/v4l-utils/utils/keytable/rc_keymaps/minix_neo.toml`
- Purpose/Config/Deps/Role: Minix Neo NEC map, small Android-box control surface (power/nav/home/menu/config/volume/back).
- Risks/Study: No numeric/media keys; intended for GUI navigation.

### `sources/multimedia/v4l-utils/utils/keytable/rc_keymaps/msi_digivox_ii.toml`
- Purpose/Config/Deps/Role: MSI Digivox II NEC map with compact numeric + nav/channel/volume set.
- Risks/Study: Very small map; verify no missing transport keys for user expectations.

### `sources/multimedia/v4l-utils/utils/keytable/rc_keymaps/msi_digivox_iii.toml`
- Purpose/Config/Deps/Role: MSI Digivox III NECX map matching IT913x-style `61d6xx` family.
- Risks/Study: Shared scancode family across products means changes may have broad impact.

### `sources/multimedia/v4l-utils/utils/keytable/rc_keymaps/msi_tvanywhere.toml`
- Purpose/Config/Deps/Role: MSI TV@nywhere unknown map with numeric/channel/volume and limited media controls.
- Risks/Study: `KEY_FN`/`KEY_MEDIA`/`KEY_SLOW` semantics may be frontend-specific.

### `sources/multimedia/v4l-utils/utils/keytable/rc_keymaps/msi_tvanywhere_plus.toml`
- Purpose/Config/Deps/Role: TV@nywhere Plus unknown map, richer than base with nav, playback, colors, zoom, restart.
- Risks/Study: Has both `KEY_RIGHT/LEFT/UP/DOWN` and many mode keys; verify consistency.

### `sources/multimedia/v4l-utils/utils/keytable/rc_keymaps/mygica_utv3.toml`
- Purpose/Config/Deps/Role: MyGica UTV3 RC5 map with TV/radio/video source keys and standard numeric/media controls.
- Risks/Study: Uses `KEY_DIGITS` and `KEY_LAST`; confirm desired mapping in target app.

### `sources/multimedia/v4l-utils/utils/keytable/rc_keymaps/nebula.toml`
- Purpose/Config/Deps/Role: Nebula RC5 map with broad media appliance keyset including F13-F19 and comm keys.
- Risks/Study: Nonstandard F-keys likely map to vendor-specific app actions.

### `sources/multimedia/v4l-utils/utils/keytable/rc_keymaps/nec_terratec_cinergy_xs.toml`
- Purpose/Config/Deps/Role: NEC Terratec Cinergy XS map with two scancode families (`14xx` and `04ebxx`) for variant remotes.
- Risks/Study: Dual-family maintenance burden; ensure both families remain behaviorally aligned.

### `sources/multimedia/v4l-utils/utils/keytable/rc_keymaps/norwood.toml`
- Purpose/Config/Deps/Role: Norwood unknown map with numeric/media/channel/volume and brightness/audio controls.
- Risks/Study: Includes keypad plus/minus and brightness keys; may target bundled app shortcuts.

### `sources/multimedia/v4l-utils/utils/keytable/rc_keymaps/npgtech.toml`
- Purpose/Config/Deps/Role: NPGTech unknown map featuring many desktop-like actions (brightness, keyboard, macro, goto).
- Risks/Study: High dependence on legacy application keybindings.

### `sources/multimedia/v4l-utils/utils/keytable/rc_keymaps/odroid.toml`
- Purpose/Config/Deps/Role: Odroid NEC map; minimal Android TV remote layout nearly identical to Beelink MXIII.
- Risks/Study: Duplicate profile across products is fine but easy to diverge accidentally.

### `sources/multimedia/v4l-utils/utils/keytable/rc_keymaps/opera1.toml`
- Purpose/Config/Deps/Role: Opera1 unknown map with unusual 16-bit scancode patterns and basic TV/media controls.
- Risks/Study: Non-obvious scancode patterns suggest custom protocol packing; decoder coupling risk.

### `sources/multimedia/v4l-utils/utils/keytable/rc_keymaps/pctv_sedna.toml`
- Purpose/Config/Deps/Role: PCTV Sedna unknown map, numeric + channel/volume + media + mode/time/camera.
- Risks/Study: Uses `KEY_DIGITS` and song-next/previous keys for TV contexts.

### `sources/multimedia/v4l-utils/utils/keytable/rc_keymaps/pine64.toml`
- Purpose/Config/Deps/Role: Pine64 NECX map for SBC TV box use, combining nav/home/back/menu and numeric keypad.
- Risks/Study: Includes `KEY_WWW`; check whether launcher handles it predictably.

### `sources/multimedia/v4l-utils/utils/keytable/rc_keymaps/pinnacle310e.toml`
- Purpose/Config/Deps/Role: Pinnacle 310e unknown map with comprehensive DVB controls and color keys.
- Risks/Study: Includes zoom-in/out split (`KEY_ZOOMIN`, `KEY_ZOOMOUT`), less common in other tables.

### `sources/multimedia/v4l-utils/utils/keytable/rc_keymaps/pinnacle_color.toml`
- Purpose/Config/Deps/Role: Pinnacle Color unknown map with rich transport/nav/numeric and color controls.
- Risks/Study: Key `KEY_SELECT` used instead of `KEY_OK`; confirm app mappings.

### `sources/multimedia/v4l-utils/utils/keytable/rc_keymaps/pinnacle_grey.toml`
- Purpose/Config/Deps/Role: Pinnacle Grey unknown map featuring letter keys (`KEY_P/L/I`) and media controls.
- Risks/Study: Letter-coded actions are legacy; compatibility may vary.

### `sources/multimedia/v4l-utils/utils/keytable/rc_keymaps/pinnacle_pctv_hd.toml`
- Purpose/Config/Deps/Role: Pinnacle PCTV HD RC5 map with numeric/nav/channel/volume plus subtitle/help/transport.
- Risks/Study: `KEY_HELP` on transport cluster may require custom binding.

### `sources/multimedia/v4l-utils/utils/keytable/rc_keymaps/pixelview.toml`
- Purpose/Config/Deps/Role: PixelView unknown map with numeric/source/media and channel/volume controls.
- Risks/Study: Uses keypad plus/minus and setup/goto; app support not universal.

### `sources/multimedia/v4l-utils/utils/keytable/rc_keymaps/pixelview_002t.toml`
- Purpose/Config/Deps/Role: PixelView 002T NECX map, compact numeric/nav/channel/volume + record/stop.
- Risks/Study: No color/media-source keys; limited UI shortcut coverage.

### `sources/multimedia/v4l-utils/utils/keytable/rc_keymaps/pixelview_mk12.toml`
- Purpose/Config/Deps/Role: PixelView MK12 NECX map with numeric/source/channel/volume and full transport.
- Risks/Study: Contains many mode/source keys; verify remote label-to-action correspondence.

### `sources/multimedia/v4l-utils/utils/keytable/rc_keymaps/pixelview_new.toml`
- Purpose/Config/Deps/Role: PixelView New unknown map, similar function set to MK12 but different scancode space.
- Risks/Study: Closely related tables should be cross-checked for drift.

### `sources/multimedia/v4l-utils/utils/keytable/rc_keymaps/powercolor_real_angel.toml`
- Purpose/Config/Deps/Role: PowerColor Real Angel unknown map with numeric/media/channel/volume and brightness controls.
- Risks/Study: Mixes TV and desktop-ish actions (`KEY_SETUP`, `KEY_SCREEN`, brightness) requiring frontend policy.

### `sources/multimedia/v4l-utils/utils/keytable/rc_keymaps/proteus_2309.toml`
- Purpose/Config/Deps/Role: Proteus 2309 unknown map with basic numeric/power/channel/volume/record controls.
- Risks/Study: Includes odd keys (`KEY_S`, `KEY_F1`); likely vendor app shortcuts.

### `sources/multimedia/v4l-utils/utils/keytable/rc_keymaps/purpletv.toml`
- Purpose/Config/Deps/Role: PurpleTV unknown map with numeric, channel/volume, nav-less media transport, and source/language/search.
- Risks/Study: Uses `KEY_KPPLUS/KPMINUS` and `KEY_CHANNEL` as feature keys; mapping may be non-intuitive.

### `sources/multimedia/v4l-utils/utils/keytable/rc_keymaps/pv951.toml`
- Purpose/Config/Deps/Role: PV951 unknown map with numeric/channel/volume and TV/PC mode keys.
- Risks/Study: Duplicate `KEY_TV` on two scancodes may be alias or error.

### `sources/multimedia/v4l-utils/utils/keytable/rc_keymaps/rc6_mce.toml`
- Purpose/Config/Deps/Role: Canonical RC6 MCE map used broadly for Windows MCE-compatible remotes.
- Risks/Study: Mirrors `mce_keyboard` RC6 block; keep synchronized to avoid divergent behavior.

### `sources/multimedia/v4l-utils/utils/keytable/rc_keymaps/real_audio_220_32_keys.toml`
- Purpose/Config/Deps/Role: Real Audio 220 (32-key) unknown map, compact TV control set with numeric/channel/volume/transport.
- Risks/Study: Includes both `KEY_PLAY` and `KEY_PLAYPAUSE`; check preferred app interpretation.

### `sources/multimedia/v4l-utils/utils/keytable/rc_keymaps/reddo.toml`
- Purpose/Config/Deps/Role: Reddo NECX map, compact IT913x-family style with numeric/channel/volume/record/play.
- Risks/Study: Limited function set; confirm if missing color/nav keys are intentional.

### `sources/multimedia/v4l-utils/utils/keytable/rc_keymaps/samsung_ak59_00125a.toml`
- Purpose/Config/Deps/Role: Samsung AK59 map with two protocol blocks: custom `pulse_distance` (32-bit timings) and `samsung36`; includes Blu-ray/TV control keys.
- Risks/Study: Multi-protocol timing-sensitive file; verify decoder selection path and avoid changing pulse params without hardware validation.

### `sources/multimedia/v4l-utils/utils/keytable/rc_keymaps/siemens_gigaset_rc20.toml`
- Purpose/Config/Deps/Role: Siemens Gigaset RC20 RC5 map with standard numeric/nav/color/EPG/channel/volume controls.
- Risks/Study: Straightforward; low risk beyond generic RC5 decode correctness.

### `sources/multimedia/v4l-utils/utils/keytable/rc_keymaps/snapstream_firefly.toml`
- Purpose/Config/Deps/Role: Snapstream Firefly `protocol=other` map with media-center-rich controls including A/B/C/D buttons.
- Risks/Study: Custom protocol + vendor keys (`KEY_VENDOR`, letters) may not be fully supported everywhere.

### `sources/multimedia/v4l-utils/utils/keytable/rc_keymaps/streamzap.toml`
- Purpose/Config/Deps/Role: Streamzap `protocol=rc-5-sz` map with classic MCE-like numeric/nav/media/color set.
- Risks/Study: Nonstandard RC5 variant (`rc-5-sz`) needs proper decoder support.

### `sources/multimedia/v4l-utils/utils/keytable/rc_keymaps/su3000.toml`
- Purpose/Config/Deps/Role: SU3000 RC5 map with numeric/nav/transport/colors and TV/audio keys.
- Risks/Study: Has both `KEY_POWER` and `KEY_ESC`; check back/power handling in frontends.

### `sources/multimedia/v4l-utils/utils/keytable/rc_keymaps/tanix_tx3mini.toml`
- Purpose/Config/Deps/Role: Tanix TX3 Mini NEC map for Android boxes; nav/home/back/menu, digits, volume, colors, subtitle/EPG.
- Risks/Study: `KEY_PREVIOUS/KEY_NEXT` mapped for app switching semantics may vary by platform.

### `sources/multimedia/v4l-utils/utils/keytable/rc_keymaps/tanix_tx5max.toml`
- Purpose/Config/Deps/Role: Tanix TX5 Max NECX map with nav/home/menu/back, digits, volume/mute, subtitle.
- Risks/Study: Small but complete for TV-box UI; verify `KEY_DELETE` behavior in launcher/text fields.

### `sources/multimedia/v4l-utils/utils/keytable/rc_keymaps/tbs_nec.toml`
- Purpose/Config/Deps/Role: TBS NEC-labeled map (`protocol=unknown`) with numeric/channel/volume/nav + many feature keys.
- Risks/Study: Protocol mismatch naming vs config may confuse maintainers; document why decode is `unknown`.

### `sources/multimedia/v4l-utils/utils/keytable/rc_keymaps/technisat_ts35.toml`
- Purpose/Config/Deps/Role: TechniSat TS35 unknown map with numeric/nav/color/menu/EPG and AB/help functions.
- Risks/Study: `KEY_MEDIA` and `KEY_AB` likely app-specific; confirm bindings.

### `sources/multimedia/v4l-utils/utils/keytable/rc_keymaps/technisat_usb2.toml`
- Purpose/Config/Deps/Role: TechniSat USB2 RC5 map with numeric/channel/volume, EPG/info, color keys, help/program.
- Risks/Study: Includes both `KEY_OK` and `KEY_ENTER`; potential duplicate action ambiguity.

### `sources/multimedia/v4l-utils/utils/keytable/rc_keymaps/terratec_cinergy_c_pci.toml`
- Purpose/Config/Deps/Role: Terratec Cinergy C PCI unknown map, full-featured TV/media/nav/color profile.
- Risks/Study: Many mode/source keys; ensure frontend keybinding completeness.

### `sources/multimedia/v4l-utils/utils/keytable/rc_keymaps/terratec_cinergy_s2_hd.toml`
- Purpose/Config/Deps/Role: Terratec Cinergy S2 HD unknown map, similar to C PCI with slight key-label differences.
- Risks/Study: Compare against C PCI for consistency and intentional divergences (`KEY_ESC` vs `KEY_BACK`).

### `sources/multimedia/v4l-utils/utils/keytable/rc_keymaps/terratec_cinergy_xs.toml`
- Purpose/Config/Deps/Role: Terratec Cinergy XS unknown map with numeric/nav/source/media and color keys.
- Risks/Study: Similar functional domain to NEC variant file; device-specific selection must be correct.

### `sources/multimedia/v4l-utils/utils/keytable/rc_keymaps/terratec_slim.toml`
- Purpose/Config/Deps/Role: Terratec Slim NECX map with compact numeric/nav/channel/volume/media set.
- Risks/Study: Sparse function coverage; check that required back/menu actions exist (`KEY_ESC`, `KEY_NEW`).

### `sources/multimedia/v4l-utils/utils/keytable/rc_keymaps/terratec_slim_2.toml`
- Purpose/Config/Deps/Role: Terratec Slim 2 NEC map, minimal numeric/channel/volume + power/mute/again/zoom.
- Risks/Study: Very limited layout, likely for bundled software-specific workflows.

### `sources/multimedia/v4l-utils/utils/keytable/rc_keymaps/tevii_nec.toml`
- Purpose/Config/Deps/Role: TeVii NEC-labeled map (`protocol=unknown`) with extensive DVB feature keys (`F1..F6`, subtitles, list, mode).
- Risks/Study: Large specialized map; protocol label mismatch warrants extra decode-path verification.

### `sources/multimedia/v4l-utils/utils/keytable/rc_keymaps/tivo.toml`
- Purpose/Config/Deps/Role: TiVo NEC32 map with complete TiVo remote semantics including thumbs-like scroll/select/channel and media transport.
- Risks/Study: Mixed code prefixes (`0x3085...` and `0x0085...`) imply variant/wake codes; verify alias handling.

### `sources/multimedia/v4l-utils/utils/keytable/rc_keymaps/total_media_in_hand.toml`
- Purpose/Config/Deps/Role: Total Media In Hand NECX map with numeric/nav/channel/volume and robust transport set.
- Risks/Study: Contains `KEY_CYCLEWINDOWS`/`KEY_SHUFFLE`; ensure intended modern mapping.

### `sources/multimedia/v4l-utils/utils/keytable/rc_keymaps/total_media_in_hand_02.toml`
- Purpose/Config/Deps/Role: RC5 variant of Total Media In Hand with similar control surface.
- Risks/Study: Coexistence of NECX and RC5 variants requires correct hardware association.

### `sources/multimedia/v4l-utils/utils/keytable/rc_keymaps/trekstor.toml`
- Purpose/Config/Deps/Role: Trekstor NEC map with numeric grid, nav, channel/volume, and core media keys.
- Risks/Study: Nonlinear numeric placement and mixed media/navigation may need UI-side tuning.

### `sources/multimedia/v4l-utils/utils/keytable/rc_keymaps/tt_1500.toml`
- Purpose/Config/Deps/Role: TT-1500 RC5 map with full numeric/nav/colors/EPG/transport/setup coverage.
- Risks/Study: Uses `KEY_SHUFFLE` near power region; validate physical legend mapping.

### `sources/multimedia/v4l-utils/utils/keytable/rc_keymaps/tvwalkertwin.toml`
- Purpose/Config/Deps/Role: TVWalkerTwin unknown map with compact media/channel/volume control plus menu/power.
- Risks/Study: Small map; includes `KEY_COFFEE`, likely vendor-special function.

### `sources/multimedia/v4l-utils/utils/keytable/rc_keymaps/twinhan_dtv_cab_ci.toml`
- Purpose/Config/Deps/Role: Twinhan DTV CAB CI unknown map with very broad DVB/media/features and color keys.
- Risks/Study: Includes many legacy/function keys (`F20/F21/F22`, kp plus/minus); high app compatibility variance.

### `sources/multimedia/v4l-utils/utils/keytable/rc_keymaps/twinhan_vp1027_dvbs.toml`
- Purpose/Config/Deps/Role: Twinhan VP1027 DVB-S NEC map with full numeric/nav/transport/subtitle/language/color set.
- Risks/Study: Several nonstandard actions (`KEY_SAVE`, `KEY_EQUAL`, `KEY_MINUS`) may need custom bindings.

### `sources/multimedia/v4l-utils/utils/keytable/rc_keymaps/vega_s9x.toml`
- Purpose/Config/Deps/Role: Vega S9X NEC map, minimal Android/STB control with nav/home/menu/back and volume/media toggle.
- Risks/Study: No numeric entry; relies on on-screen interfaces.

### `sources/multimedia/v4l-utils/utils/keytable/rc_keymaps/videomate_k100.toml`
- Purpose/Config/Deps/Role: Videomate K100 unknown map with broad media-center functionality including colors/numeric/subtitle/search.
- Risks/Study: Mixed symbolic keys (`KEY_NEW`, `KEY_ANGLE`, `KEY_SCREEN`) require frontend mapping review.

### `sources/multimedia/v4l-utils/utils/keytable/rc_keymaps/videomate_s350.toml`
- Purpose/Config/Deps/Role: Videomate S350 unknown map with source switching, numeric, nav, channel/volume, and transport keys.
- Risks/Study: Includes letter keys (`KEY_A`,`KEY_B`) and many mode keys; could be app-specific.

### `sources/multimedia/v4l-utils/utils/keytable/rc_keymaps/videomate_tv_pvr.toml`
- Purpose/Config/Deps/Role: Videomate TV PVR unknown map, similar to S350 but slightly simplified.
- Risks/Study: `KEY_SETUP` and `KEY_LANGUAGE` semantics vary across apps.

### `sources/multimedia/v4l-utils/utils/keytable/rc_keymaps/vp702x.toml`
- Purpose/Config/Deps/Role: VP702x minimal unknown map with only `KEY_1`/`KEY_2`.
- Risks/Study: Incomplete by design or placeholder; not useful for full remote control.

### `sources/multimedia/v4l-utils/utils/keytable/rc_keymaps/wetek_hub.toml`
- Purpose/Config/Deps/Role: WeTek Hub NEC map with concise Android box controls (power/home/nav/back/menu/volume).
- Risks/Study: Minimal set; no digits/media transport.

### `sources/multimedia/v4l-utils/utils/keytable/rc_keymaps/wetek_play2.toml`
- Purpose/Config/Deps/Role: WeTek Play2 NECX map with extensive STB/media functionality, digits, nav, colors, paging, transport, favorites/subtitle.
- Risks/Study: Multiple back keys and large keyset can create duplicate-action confusion.

### `sources/multimedia/v4l-utils/utils/keytable/rc_keymaps/winfast.toml`
- Purpose/Config/Deps/Role: Winfast unknown map with very broad TV/media/numeric/mode/color/channel/volume controls.
- Risks/Study: Dense legacy map with many special keys (`TV2`, `CANCEL`, `CHANNEL`, `MODE`) needs thorough end-to-end binding checks.

### `sources/multimedia/v4l-utils/utils/keytable/rc_keymaps/winfast_usbii_deluxe.toml`
- Purpose/Config/Deps/Role: Winfast USB II Deluxe unknown map, compact numeric/channel/volume/record/info/power and a few launcher keys.
- Risks/Study: Includes app-launch-like keys (`CYCLEWINDOWS`, `NEW`) that may be ignored by media frontends.

### `sources/multimedia/v4l-utils/utils/keytable/rc_keymaps/wobo_i5.toml`
- Purpose/Config/Deps/Role: Wobo i5 NEC map with very small control set (power/nav/playpause/menu/back).
- Risks/Study: Good for simple box control; insufficient for channel-entry workflows.

### `sources/multimedia/v4l-utils/utils/keytable/rc_keymaps/x96max.toml`
- Purpose/Config/Deps/Role: X96Max NEC map with nav/home/context menu, volume/mute, EPG, playback and numeric keys.
- Risks/Study: Mixed media/navigation semantics on some keys (`PREVIOUS/NEXT`) should be validated per UI.

### `sources/multimedia/v4l-utils/utils/keytable/rc_keymaps/xbox_dvd.toml`
- Purpose/Config/Deps/Role: Xbox DVD proprietary protocol map (`protocol=xbox_dvd`) for original Xbox DVD remote actions.
- Risks/Study: Niche protocol; decoder support and key repeat behavior are key integration points.

### `sources/multimedia/v4l-utils/utils/keytable/rc_keymaps/zx_irdec.toml`
- Purpose/Config/Deps/Role: ZX IR decoder NEC map with numeric/nav/channel/volume, media transport, appselect/back/menu and function keys.
- Risks/Study: Uses `KEY_F1..F4` and `KEY_SETUP`; confirm intended user-space bindings for modern systems.

