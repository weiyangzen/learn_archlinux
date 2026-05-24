# Research: sources/graphics/xserver/doc/Xinput.xml

Source group: `group-022347-e8d168cc73d4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/xserver/doc/.gitignore`
- **Purpose:** Keeps generated documentation artifacts out of version control in `doc/`.
- **Important configuration:**
  - Ignores `*.html`, `*.pdf`, `*.ps`, `*.txt`.
  - Implies source docs (e.g., XML) are canonical; rendered outputs are build products.
- **Dependencies:** Indirectly tied to whatever doc toolchain emits those formats.
- **Integration role:** Prevents noisy diffs/accidental commits during doc generation.
- **Risks:**
  - Broad `*.txt` ignore can hide intentional hand-written text docs if placed here.
  - If doc pipeline starts emitting new extensions (e.g., `*.epub`), they will not be ignored unless updated.
- **Study notes:** Check local doc build scripts to confirm all generated extensions are covered and no needed source files are unintentionally ignored.

## FILE: `sources/graphics/xserver/doc/Xinput.xml`
- **Purpose:** DocBook porting guide for integrating the X11 Input Extension (XI, legacy XI1-era model) into X server implementations.
- **Important symbols/configuration:**
  - Doc structure: `book id="porting"`, chapter `x11_input_extension_porting_document`.
  - External entity/deps: `/xserver/doc/xml/xserver.ent` for `&xserver.version;`; DocBook 4.3 DTD.
  - Core init flow and APIs: `InitInput`, `AddInputDevice(deviceProc, AutoStart)`, `RegisterPointerDevice`, `RegisterKeyboardDevice`, `RegisterOtherDevice`, `InitAndStartDevices`, `EnableDevice`.
  - Device lifecycle modes in sample `deviceProc`: `DEVICE_INIT`, `DEVICE_ON`, `DEVICE_OFF`, `DEVICE_CLOSE`.
  - Class init routines documented: `InitKeyClassDeviceStruct`, `InitButtonClassDeviceStruct`, `InitValuatorClassDeviceStruct`, `InitValuatorAxisStruct`, `InitFocusClassDeviceStruct`, `InitProximityClassDeviceStruct`, feedback init routines (`InitKbdFeedbackClassDeviceStruct`, `InitPtrFeedbackClassDeviceStruct`, `InitLedFeedbackClassDeviceStruct`, `InitBellFeedbackClassDeviceStruct`, `InitStringFeedbackClassDeviceStruct`, `InitIntegerFeedbackClassDeviceStruct`).
  - Naming/type APIs: `MakeAtom`, `AssignTypeAndName`.
  - Implementation-dependent hooks (default stubs in `extensions/server/xinput/xstubs.c`): `AddOtherInputDevices`, `OpenInputDevice`, `CloseInputDevice`, `SetDeviceMode`, `SetDeviceValuators`, `ChangePointerDevice`, `ChangeKeyboardDevice`.
  - Event packaging details: multi-`xEvent` wire encoding using `DeviceValuator`, `MORE_EVENTS`, dynamic extension event type IDs; references `extensions/include/XIproto.h` and `extensions/include/XI.h`.
- **Dependencies:**
  - X server DIX/DDX split and extension server code under `extensions/server/xinput`.
  - XI protocol headers and core server event structures.
  - DocBook toolchain for rendering.
- **Integration role:** Serves as implementation contract/guide between device-dependent drivers (DDX) and device-independent server logic (DIX) for extension devices, initialization policy, and event encoding.
- **Risks:**
  - Historical document (copyright years 1989–1991); may not match modern Xorg internals or XI2 behavior.
  - Sample code is illustrative and may not compile as-is.
  - Dynamic event IDs and multi-event wire packing are error-prone in real implementations.
  - Minor doc quality issue: typo `Proximitylass` suggests limited editorial maintenance.
- **Study notes:**
  - Treat as architecture reference, not authoritative API signature source.
  - Cross-check each routine against current server headers/source before implementing.
  - Verify whether current stack uses XI1 compatibility paths or XI2-centric pathways for new work.

