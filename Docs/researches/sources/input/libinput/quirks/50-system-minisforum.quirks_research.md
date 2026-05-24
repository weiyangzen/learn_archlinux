# Research: sources/input/libinput/quirks/50-system-minisforum.quirks

Source group: `group-022665-6ef21621c0d8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/input/libinput/quirks/10-generic-keyboard.quirks`
- Purpose: baseline keyboard classification and tablet-mode behavior defaults.
- Important symbols/config: `MatchUdevType`, `MatchBus`, `AttrKeyboardIntegration`, `ModelTabletModeNoSuspend`; DMI chassis matches `ct32` (detachable) and `ct30` (tablet).
- Dependencies/integration: depends on udev bus/type metadata plus DMI modalias; feeds libinput keyboard integration and tablet-mode suspend logic.
- Risks/study notes: broad PS/2 keyboard rules can affect many devices; correctness relies on firmware-reported chassis type.

### `sources/input/libinput/quirks/10-generic-mouse.quirks`
- Purpose: generic fix for a known emulated PS/2 wheel mouse issue.
- Important symbols/config: `MatchName=ImPS/2 Generic Wheel Mouse`, `ModelBouncingKeys=1`.
- Dependencies/integration: name-based matching only; activates libinput bouncing-key mitigation path.
- Risks/study notes: name match can catch clones with same string.

### `sources/input/libinput/quirks/10-generic-trackball.quirks`
- Purpose: generic detection of trackballs by device name.
- Important symbols/config: `MatchName=*Trackball*`, `ModelTrackball=1`.
- Dependencies/integration: string match drives trackball-specific libinput behavior.
- Risks/study notes: false positives/negatives possible if device naming is inconsistent.

### `sources/input/libinput/quirks/30-vendor-a4tech.quirks`
- Purpose: per-device debounce workaround for A4TECH X-710BK.
- Important symbols/config: exact USB VID:PID `0x09DA:0x9090`, `ModelBouncingKeys=1`.
- Dependencies/integration: relies on stable USB IDs; applies mouse button handling quirk.
- Risks/study notes: tightly scoped and low blast radius.

### `sources/input/libinput/quirks/30-vendor-aiptek.quirks`
- Purpose: tablet capability corrections for Aiptek devices.
- Important symbols/config: remove unsupported tilt (`AttrEventCode=-ABS_TILT_X;-ABS_TILT_Y;`), custom pressure thresholds (`AttrPressureRange=70:50` for `0x0010`).
- Dependencies/integration: USB tablet ID matching; influences pressure/axis interpretation.
- Risks/study notes: pressure tuning is device-specific and may degrade feel if reused broadly.

### `sources/input/libinput/quirks/30-vendor-alps.quirks`
- Purpose: ALPS touchpad/pointingstick model identification and threshold tuning.
- Important symbols/config: `ModelALPSSerialTouchpad=1`, `AttrPalmPressureThreshold=180` (I2C), `AttrSizeHint=100x55` and `AttrTrackpointMultiplier=0.125` for v8.
- Dependencies/integration: depends on bus, vendor/product, and firmware `MatchVersion`.
- Risks/study notes: overlapping ALPS rules require ordering awareness; version-specific behavior is sensitive.

### `sources/input/libinput/quirks/30-vendor-clevetura.quirks`
- Purpose: correct wrongly-declared clickpad properties on CLVX S touchpad.
- Important symbols/config: remove `INPUT_PROP_BUTTONPAD`, add right button event (`+BTN_RIGHT`).
- Dependencies/integration: exact Bluetooth VID:PID match; changes libinput button model.
- Risks/study notes: if hardware revisions differ under same IDs, behavior could mismatch.

### `sources/input/libinput/quirks/30-vendor-contour.quirks`
- Purpose: debounce fixes for multiple Contour RollerMouse variants.
- Important symbols/config: list of exact USB PIDs all setting `ModelBouncingKeys=1`.
- Dependencies/integration: pure VID:PID mapping into bouncing-key logic.
- Risks/study notes: maintenance-heavy PID list; missing new PID means regression until added.

### `sources/input/libinput/quirks/30-vendor-cypress.quirks`
- Purpose: pressure/palm calibration for Cypress touchpads (I2C `cyapa` and PS/2).
- Important symbols/config: `AttrPressureRange=10:8`; PS/2 additionally `AttrPalmPressureThreshold=254`.
- Dependencies/integration: bus + name matching.
- Risks/study notes: name patterns (`*CyPS/2...`) are brittle to driver rename.

### `sources/input/libinput/quirks/30-vendor-elantech.quirks`
- Purpose: normalize Elantech/Elan touchpad resolution/pressure and mark a haptic device.
- Important symbols/config: `AttrResolutionHint=31x31`, `AttrPressureRange=10:8`, `AttrInputProp=+INPUT_PROP_PRESSUREPAD` for `04F3:3355`.
- Dependencies/integration: mostly name match; one exact I2C VID:PID rule.
- Risks/study notes: broad name-based pressure defaults can mask per-model differences.

### `sources/input/libinput/quirks/30-vendor-glorious.quirks`
- Purpose: debounce workaround for Glorious Model O.
- Important symbols/config: USB `258A:0036`, `ModelBouncingKeys=1`.
- Dependencies/integration: exact USB ID.
- Risks/study notes: minimal scope.

### `sources/input/libinput/quirks/30-vendor-goodix.quirks`
- Purpose: mark many Goodix GXTP haptic/pressure touchpads as pressurepads.
- Important symbols/config: multiple exact I2C `27C6:*` PIDs with `AttrInputProp=+INPUT_PROP_PRESSUREPAD`.
- Dependencies/integration: ID-based mapping; enables pressurepad behavior in libinput.
- Risks/study notes: long PID list needs ongoing updates; missing IDs likely for new laptop SKUs.

### `sources/input/libinput/quirks/30-vendor-hantick.quirks`
- Purpose: remove fake right-button capability for touchpad `0911:5288`.
- Important symbols/config: `MatchUdevType=touchpad`, `AttrEventCode=-BTN_RIGHT`.
- Dependencies/integration: relies on bus/vendor/product/type to avoid affecting similarly-ID’d mouse devices.
- Risks/study notes: type constraint is critical; without it, non-touchpad devices could break.

### `sources/input/libinput/quirks/30-vendor-huion.quirks`
- Purpose: set resolution hints for tablets using shared vendor ID `0x256C`.
- Important symbols/config: `AttrResolutionHint=205x328`.
- Dependencies/integration: vendor-wide USB tablet match.
- Risks/study notes: intentionally broad; may overfit/underfit devices from reusing vendors.

### `sources/input/libinput/quirks/30-vendor-ite.quirks`
- Purpose: classify ITE keyboards as internal by default with explicit external exceptions.
- Important symbols/config: vendor-wide `AttrKeyboardIntegration=internal`, exceptions for products `8295`, `8911`, `8297`, `C935`.
- Dependencies/integration: USB keyboard IDs affect DWT/palm-disable behavior.
- Risks/study notes: broad vendor rule can misclassify edge devices; exception list must be maintained.

### `sources/input/libinput/quirks/30-vendor-kensington.quirks`
- Purpose: trackball classification and middle-button suppression for Kensington Orbit Scroll Wheel.
- Important symbols/config: `ModelTrackball=1`, `AttrEventCode=-BTN_MIDDLE`.
- Dependencies/integration: exact USB ID rule.
- Risks/study notes: removes advertised capability by design; depends on observed device bug.

### `sources/input/libinput/quirks/30-vendor-logitech.quirks`
- Purpose: extensive Logitech-specific behavior tuning (trackballs, bounce, scroll inversion, middle-click scroll mode).
- Important symbols/config: `ModelTrackball`, `ModelBouncingKeys`, `ModelInvertHorizontalScrolling`, `ModelScrollOnMiddleClick`, targeted `AttrEventCode`/pressure thresholds.
- Dependencies/integration: mix of name-based and VID:PID rules across USB/Bluetooth.
- Risks/study notes: very large rule set; receiver-sharing note warns against overbroad receiver-level quirks.

### `sources/input/libinput/quirks/30-vendor-madcatz.quirks`
- Purpose: disable cycling mode-button keycodes that cause stuck-button states.
- Important symbols/config: `AttrEventCode=-EV_KEY:0x115...` (RAT3) and `0x118...0x11A` (RAT7).
- Dependencies/integration: exact USB mouse IDs; modifies exposed key capabilities.
- Risks/study notes: dropping events trades features for reliability.

### `sources/input/libinput/quirks/30-vendor-microsoft.quirks`
- Purpose: Surface-specific lid/keyboard/touchpad fixes plus one receiver debounce quirk.
- Important symbols/config: `AttrLidSwitchReliability=write_open`, surface keyboard internal integration + `-BTN_0`, pressure/palm tuning, `-BTN_RIGHT` for Surface Pro 10 Flex touchpad.
- Dependencies/integration: heavy DMI matching for Surface family plus VID:PID rules.
- Risks/study notes: DMI scoping is essential to avoid affecting non-Surface Microsoft peripherals.

### `sources/input/libinput/quirks/30-vendor-nulea.quirks`
- Purpose: mark Nulea M501 as trackball only in Bluetooth mode.
- Important symbols/config: `MatchBus=bluetooth`, `ModelTrackball=1`.
- Dependencies/integration: bus constraint avoids USB dongle ambiguity.
- Risks/study notes: deliberate split by transport; USB mode remains generic.

### `sources/input/libinput/quirks/30-vendor-oracle.quirks`
- Purpose: identify VirtualBox mouse integration device as virtual.
- Important symbols/config: `MatchName=*VirtualBox mouse integration*`, `AttrIsVirtual=1`.
- Dependencies/integration: name-based virtual-device handling path.
- Risks/study notes: name-dependent; clones/renames may bypass quirk.

### `sources/input/libinput/quirks/30-vendor-pixart.quirks`
- Purpose: remove fake right-button reporting on multiple Pixart touchpads.
- Important symbols/config: exact I2C PIDs (`093A:0255/0274/1336`) with `AttrEventCode=-BTN_RIGHT`.
- Dependencies/integration: interacts with system-level overrides (e.g., later files can re-add BTN_RIGHT).
- Risks/study notes: demonstrates layered override model; requires careful per-system exceptions.

### `sources/input/libinput/quirks/30-vendor-qemu.quirks`
- Purpose: mark SPICE vdagent tablet integration as virtual.
- Important symbols/config: `MatchName=*spice vdagent tablet*`, `AttrIsVirtual=1`.
- Dependencies/integration: virtualization path tuning in libinput.
- Risks/study notes: name matching could miss alternate agent naming.

### `sources/input/libinput/quirks/30-vendor-razer.quirks`
- Purpose: lid-switch reliability and large autogenerated mapping of Razer Blade keyboards as internal.
- Important symbols/config: `AttrLidSwitchReliability=write_open`; many USB VID/PID entries with `AttrKeyboardIntegration=internal`; explicit AUTOGENERATED boundary.
- Dependencies/integration: DMI + large device ID table, likely tooling-generated.
- Risks/study notes: manual edits below autogenerated marker will be overwritten; large list needs generation pipeline integrity.

### `sources/input/libinput/quirks/30-vendor-synaptics.quirks`
- Purpose: identify Synaptics serial touchpads and mark specific I2C models as pressurepads.
- Important symbols/config: `ModelSynapticsSerialTouchpad=1`, `AttrInputProp=+INPUT_PROP_PRESSUREPAD` for `06CB:CE37` and `06CB:CFD2`.
- Dependencies/integration: bus/vendor/product/type.
- Risks/study notes: model-specific pressurepad semantics are high-impact for click behavior.

### `sources/input/libinput/quirks/30-vendor-trust.quirks`
- Purpose: debounce fix for Trust GXT 25 gaming mouse.
- Important symbols/config: USB `1D57:AD03`, `ModelBouncingKeys=1`.
- Dependencies/integration: exact ID mapping.
- Risks/study notes: low complexity.

### `sources/input/libinput/quirks/30-vendor-vmware.quirks`
- Purpose: mark VMware virtual mouse devices as virtual.
- Important symbols/config: two name patterns, `AttrIsVirtual=1`.
- Dependencies/integration: virtualization handling via name match.
- Risks/study notes: relies on exact VMware naming strings.

### `sources/input/libinput/quirks/30-vendor-wacom.quirks`
- Purpose: Wacom touchpad/tablet model and axis quirks, including tilt removal for specific pens.
- Important symbols/config: `ModelWacomTouchpad=1`, `+INPUT_PROP_SEMI_MT`, `AttrPalmSizeThreshold=5`, `-ABS_DISTANCE`, `-ABS_TILT_X/-ABS_TILT_Y`.
- Dependencies/integration: mix of vendor-wide and exact product rules.
- Risks/study notes: vendor-wide touchpad model rule broadens impact; product-specific pen axis removals are safer.

### `sources/input/libinput/quirks/50-system-acer.quirks`
- Purpose: Acer model-specific tablet-mode and detachable keyboard integration rules.
- Important symbols/config: `ModelTabletModeNoSuspend=1` on Spin model; multiple detachable keyboard VID/PID entries marked internal.
- Dependencies/integration: DMI + USB IDs; system-layer override for DWT behavior.
- Risks/study notes: detachable keyboard classification strongly affects touchpad-while-typing policy.

### `sources/input/libinput/quirks/50-system-apple.quirks`
- Purpose: comprehensive Apple touchpad/keyboard/magic-device behavior tuning across USB/Bluetooth/SPI/MTP.
- Important symbols/config: `ModelAppleTouchpad`, size/touch/palm/pressure thresholds, `ModelAppleTouchpadOneButton`, `AttrKeyboardIntegration=internal`, `-EV_ABS` for MagicMouse, 2024 Magic Trackpad USB-C/BT tuning.
- Dependencies/integration: uses vendor IDs `0x05AC` and new BT `0x004C`, bus and name matching.
- Risks/study notes: dense rule matrix across transports; ordering/overlap can materially change gesture and palm rejection.

### `sources/input/libinput/quirks/50-system-asus.quirks`
- Purpose: ASUS laptop-specific touchpad/tablet-switch and keyboard integration fixes.
- Important symbols/config: visible marker toggles, pressure/event-code overrides, `ModelTabletModeSwitchUnreliable=1`, several USB keyboard internal-integration entries.
- Dependencies/integration: name + DMI + USB IDs.
- Risks/study notes: comments show known firmware bugs; some rules are narrow and model-fragile.

### `sources/input/libinput/quirks/50-system-cyborg.quirks`
- Purpose: disable problematic cycling mode keycodes for Saitek Cyborg RAT5.
- Important symbols/config: `AttrEventCode=-EV_KEY:0x118;-EV_KEY:0x119;-EV_KEY:0x11a`.
- Dependencies/integration: exact USB match.
- Risks/study notes: same tradeoff as Madcatz: stability over extra buttons.

### `sources/input/libinput/quirks/50-system-dell.quirks`
- Purpose: large Dell system catalog for touchpad markers, pressure/palm tuning, trackpoint scaling, detachable/tablet-mode behavior, pressurepad declarations.
- Important symbols/config: `ModelTouchpadVisibleMarker`, `AttrMscTimestamp=watch`, many `AttrTrackpointMultiplier`, `ModelTabletModeNoSuspend`, `ModelTouchpadPhantomClicks`, many `+INPUT_PROP_PRESSUREPAD`.
- Dependencies/integration: extensive DMI targeting plus vendor/product/bus matching.
- Risks/study notes: highest maintenance surface; many overlapping model rules make regression risk non-trivial.

### `sources/input/libinput/quirks/50-system-framework.quirks`
- Purpose: classify Framework Laptop 16 keyboard module as internal.
- Important symbols/config: name pattern + DMI `Framework:pnLaptop16*`, `AttrKeyboardIntegration=internal`.
- Dependencies/integration: system-level keyboard pairing for DWT.
- Risks/study notes: scoped to Laptop 16 naming.

### `sources/input/libinput/quirks/50-system-gigabyte.quirks`
- Purpose: Gigabyte model-specific touchpad palm threshold and keyboard integration.
- Important symbols/config: AERO15 touchpad `AttrPalmSizeThreshold=800`; AORUS15BKF keyboard internal integration.
- Dependencies/integration: DMI plus bus/ID matches.
- Risks/study notes: small targeted set.

### `sources/input/libinput/quirks/50-system-google.quirks`
- Purpose: broad Chromebook family tuning (model tagging, pressure/palm/thumb thresholds, keyboard integration for EC devices).
- Important symbols/config: `ModelChromebook=1`, many board/model-specific `AttrPressureRange`, `AttrThumbPressureThreshold`, `AttrPalmPressureThreshold`, plus Lazor keyboard internal rule.
- Dependencies/integration: uses `MatchDeviceTree`, DMI modalias, bus/name/vendor IDs.
- Risks/study notes: mixed ARM/x86 identification sources; device-tree matching is powerful but board-name sensitive.

### `sources/input/libinput/quirks/50-system-gpd.quirks`
- Purpose: fix wrong clickpad property on GPD MicroPC 2 touchpad.
- Important symbols/config: `AttrInputProp=-INPUT_PROP_BUTTONPAD` on specific named touchpad + DMI model.
- Dependencies/integration: name + DMI matching.
- Risks/study notes: precise and low risk.

### `sources/input/libinput/quirks/50-system-graviton.quirks`
- Purpose: correct two Graviton model touchpads that wrongly advertise buttonpad.
- Important symbols/config: `-INPUT_PROP_BUTTONPAD` and `+BTN_RIGHT`.
- Dependencies/integration: named device entries gated by Graviton DMI.
- Risks/study notes: similar pattern to vendor clevetura/hantick; system scoping prevents collateral effects.

### `sources/input/libinput/quirks/50-system-honor.quirks`
- Purpose: HONOR MagicBook Art 14 touchpad button/pressurepad correction.
- Important symbols/config: `-BTN_RIGHT`, `+INPUT_PROP_PRESSUREPAD`.
- Dependencies/integration: DMI+name/type matching.
- Risks/study notes: combines button suppression with pressurepad mode, which significantly changes click semantics.

### `sources/input/libinput/quirks/50-system-hp.quirks`
- Purpose: HP/Chromebook/Convertible-specific fixes for pressure, bogus capabilities, tablet-mode handling, and custom model quirks.
- Important symbols/config: event-code removals (`BTN_TOOL_*`), `ModelTabletModeNoSuspend`, pressure/palm/thumb thresholds, `+INPUT_PROP_BUTTONPAD`, model flags (`ModelHPPavilionDM4Touchpad`, `ModelHPZBookStudioG3`).
- Dependencies/integration: heavy DMI-based targeting with name matches.
- Risks/study notes: many legacy model rules; comments indicate firmware-behavior dependencies that may change after updates.

### `sources/input/libinput/quirks/50-system-huawei.quirks`
- Purpose: Huawei MateBook touchpad right-button false-capability fixes; 2024 adds pressurepad property.
- Important symbols/config: `-BTN_RIGHT`; `+INPUT_PROP_PRESSUREPAD` for 2024 DMI variant.
- Dependencies/integration: same touchpad name with different DMI scopes.
- Risks/study notes: demonstrates why DMI disambiguation is needed across product years.

### `sources/input/libinput/quirks/50-system-icl.quirks`
- Purpose: ICL system-specific correction for `0911:5288` touchpad buttonpad misreporting.
- Important symbols/config: `-INPUT_PROP_BUTTONPAD`, `+BTN_RIGHT`.
- Dependencies/integration: name + DMI family (`rnSi16`) scoping.
- Risks/study notes: narrow, mirrors Graviton pattern.

### `sources/input/libinput/quirks/50-system-lenovo.quirks`
- Purpose: very broad Lenovo/ThinkPad catalog: trackpoint multipliers, touchpad model flags, buttonpad fixes, tablet-mode no-suspend, detachable keyboard internal integration, and ScrollPoint behavior.
- Important symbols/config: `AttrTrackpointMultiplier`, `ModelLenovoT450Touchpad`, `ModelTabletModeNoSuspend`, `+INPUT_PROP_BUTTONPAD`, `ModelLenovoScrollPoint`, many detachable keyboard VID/PID entries.
- Dependencies/integration: extensive DMI product-version matching plus USB IDs and name-based matches.
- Risks/study notes: largest complexity area; overlapping wildcard DMI patterns (`*50`, `*60`, `X*Tablet`) need careful regression testing.

### `sources/input/libinput/quirks/50-system-lg.quirks`
- Purpose: phantom-click mitigation for specific LG gram 14 2023 model.
- Important symbols/config: `ModelTouchpadPhantomClicks=1`.
- Dependencies/integration: DMI + generic touchpad name match.
- Risks/study notes: narrow model scope.

### `sources/input/libinput/quirks/50-system-minisforum.quirks`
- Purpose: classify Minisforum V3 detachable keyboards as internal.
- Important symbols/config: two USB VID/PID rules with `AttrKeyboardIntegration=internal`.
- Dependencies/integration: keyboard integration influences DWT behavior.
- Risks/study notes: PID-specific; future revisions may need additions.

### `sources/input/libinput/quirks/50-system-pine64.quirks`
- Purpose: classify PineBook Pro keyboard as internal.
- Important symbols/config: USB `258A:001E`, `AttrKeyboardIntegration=internal`.
- Dependencies/integration: exact keyboard ID.
- Risks/study notes: simple and scoped.

### `sources/input/libinput/quirks/50-system-positivo.quirks`
- Purpose: system override to re-enable right button on a Pixart touchpad model where vendor file removed it.
- Important symbols/config: `AttrEventCode=+BTN_RIGHT` for Positivo VAIO FE15 DMI.
- Dependencies/integration: relies on read-order override (`50-system-*` superseding `30-vendor-pixart`).
- Risks/study notes: clear example of layered override strategy.

### `sources/input/libinput/quirks/50-system-sony.quirks`
- Purpose: pressure override for Sony Vaio VPCEG Synaptics touchpads.
- Important symbols/config: `AttrPressureRange=45:40`.
- Dependencies/integration: DMI + name matching.
- Risks/study notes: legacy model tuning.

### `sources/input/libinput/quirks/50-system-starlabs.quirks`
- Purpose: Star Labs touchpad correction for clickpad/button behavior.
- Important symbols/config: `-BTN_RIGHT`, `+INPUT_PROP_BUTTONPAD`.
- Dependencies/integration: DMI vendor scope with generic touchpad name.
- Risks/study notes: broad across StarLabs lineup; assumes consistent hardware behavior.

### `sources/input/libinput/quirks/50-system-system76.quirks`
- Purpose: System76/Clevo model flags for Synaptics touchpad behavior.
- Important symbols/config: `ModelSystem76Bonobo`, `ModelClevoW740SU`, `ModelSystem76Galago`, `ModelSystem76Kudu`.
- Dependencies/integration: DMI product-version/board matching.
- Risks/study notes: model flags imply special code paths outside this file; behavior depends on libinput internals.

### `sources/input/libinput/quirks/50-system-toshiba.quirks`
- Purpose: pressure override for Toshiba Satellite L855 family.
- Important symbols/config: `AttrPressureRange=45:44`.
- Dependencies/integration: DMI vendor/product plus Synaptics name match.
- Risks/study notes: comment indicates DMI casing inconsistency concern.

### `sources/input/libinput/quirks/50-system-wareus.quirks`
- Purpose: remove false right-button capability for Wareus B15 touchpad.
- Important symbols/config: `AttrEventCode=-BTN_RIGHT`.
- Dependencies/integration: name/type with DMI scoping.
- Risks/study notes: straightforward model-specific fix.

### `sources/input/libinput/quirks/README.md`
- Purpose: authoritative format/spec guidance for libinput quirks files.
- Important symbols/config: file order (`10` generic, `30` vendor, `50` system), section requirements (`Match*` + `Attr*`/`Model*`), parser constraints (no leading whitespace, uppercase hex, no repeated match keys, model values `0/1`).
- Dependencies/integration: defines parse/merge behavior and tooling (`libinput quirks list --data-dir ... --verbose`).
- Risks/study notes: explicitly not stable API/config API; out-of-tree quirks may break after updates, and any parser violation disables quirks loading.

