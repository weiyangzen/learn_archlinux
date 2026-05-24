# Research: sources/multimedia/alsa-lib/modules/mixer/simple/python/common.py

Source group: `group-022888-aff2c40fb2c4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/alsa-lib/modules/mixer/simple/python/common.py`

### Purpose
Shared runtime for Python-based ALSA simple-mixer modules. It defines mixer element classes, control attachment/update behavior, and event wiring from `pyalsa` hcontrol events to mixer element objects.

### Important symbols / configuration
- `MIXER`, `MIXERS`: derived from `InterfaceId['Mixer']`, used to build control keys.
- `BaseElement(InternalMElement)`: common channel/range handling and value scaling (`volumeToUser`, `volumeFromUser`).
- `StandardElement`: handles Playback/Capture Volume/Switch controls, with capability flags (`CAP_PVOLUME`, `CAP_CVOLUME`, `CAP_PSWITCH`, `CAP_CSWITCH`).
- `EnumElement` (+ playback/capture subclasses): handles enumerated controls and enum capability flags (`CAP_PENUM`, `CAP_CENUM`).
- Global `ELEMS`: tracks created frontend mixer elements.
- `element_add()`: maps low-level `helem` to frontend mixer elements via global `CONTROLS`.
- `eventHandler()`: dispatches add/value/remove events.
- `init()`: attaches `HControl(device, load=False)` to global `mixer` and registers it.

### Dependencies
- `pyalsa.alsahcontrol`: `HControl`, `HInfo`, `HValue`, `InterfaceId`, `EventMask`, `EventMaskRemove`.
- Implicit globals not defined here: `InternalMElement`, `mixer`, `device`, `CONTROLS`.

### Integration role
Core library loaded by hardware-specific modules (e.g., `hda.py`) via `alsacode('common')`; provides shared class behavior and event plumbing while hardware modules provide control maps.

### Risks / gotchas
- Python 2 style code (`has_key`, `execfile`, old `raise` style elsewhere), not Python 3 compatible as-is.
- `opsSetSwitch` assigns `self.switcharray[dir] = int(value)`; this appears to replace an array with scalar before `setArray`, potentially incorrect for multi-channel switches.
- Heavy reliance on ambient globals makes control flow fragile and harder to test.
- String-suffix matching in `attach()` is naming-sensitive (`... Playback Volume`, etc.).

### Study notes
- Trace lifecycle: `eventHandler(Add)` -> `element_add` -> `attach` -> capability/channel setup.
- Compare `update()` paths for volume/switch/enum consistency.
- Verify expectations of `HValue.setArray` argument shape for switch writes.

---

## `sources/multimedia/alsa-lib/modules/mixer/simple/python/hda.py`

### Purpose
Hardware profile for HDA components. It maps ALSA control identifiers to logical mixer elements and classes, then delegates event handling/init to shared logic.

### Important symbols / configuration
- `alsacode('common')`: loads shared framework.
- `CONTROLS`: key map of `'name//index//interface' -> [logical_name, logical_index, weight, class_name]`.
  - Uses `MIXERS` from `common.py` to bind interface id.
  - Mix of `StandardElement` and `EnumElementCapture`.
- `event(...)`: thin wrapper to `eventHandler(...)`.
- `init()`: called at import time to register hcontrol/mixer linkage.

### Dependencies
- Depends on symbols from `common.py`: `MIXERS`, `eventHandler`, `init`, element classes, globals.
- Expects ALSA control names exactly matching map keys (e.g., `Front Playback Volume`, `Input Source`).

### Integration role
Acts as the concrete control manifest for HDA cards; transforms generic event framework into a usable mixer surface by declaring which controls exist and how they should be grouped.

### Risks / gotchas
- Strict string-key mapping: renamed/variant control labels will silently fail to attach (ignored in `element_add`).
- Import-time `init()` creates side effects immediately.
- Coverage limited to listed controls; missing controls are not represented.

### Study notes
- `weight` values in map likely define ordering/prioritization in mixer UI.
- Multiple `Capture`/`Input Source` entries by index indicate multi-input routing model.

---

## `sources/multimedia/alsa-lib/modules/mixer/simple/python/main.py`

### Purpose
Entry selector/loader. Detects hardware component type from ALSA card info and loads the corresponding Python mixer module.

### Important symbols / configuration
- `alsacode(module)`: `execfile` loader of sibling module files into shared globals.
- `Control(device)` -> `cardInfo()` -> `components`.
- Selection rule:
  - If `components` contains `'HDA:'`, load `hda`.
  - Else raise `ValueError("Mixer for this hardware is not implemented in python")`.

### Dependencies
- `pyalsa.alsacontrol.Control`.
- Globals expected from host environment: `device`.
- Runtime module files in same directory (`common.py`, `hda.py`, etc.).

### Integration role
Top-level bootstrap for Python mixer backend; chooses hardware-specific control map and triggers full registration path (`hda.py` -> `common.py` init/event handling).

### Risks / gotchas
- Hardcoded hardware detection supports only HDA path in this code.
- `execfile` and old exception syntax are Python 2 specific.
- Global namespace execution can create implicit coupling and load-order sensitivity.

### Study notes
- Module architecture is plugin-like but implemented via dynamic script execution, not imports/classes.
- Extending hardware support means adding new module file + detection branch on `components`.

