# Research: sources/input/libinput/udev/90-libinput-fuzz-override.rules.in

Source group: `group-022685-4f6c82119dd7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/input/libinput/udev/80-libinput-device-groups.rules.in`
- **Purpose:** udev rule that computes and imports `LIBINPUT_DEVICE_GROUP` for input event devices so related kernel nodes can be grouped by libinput.
- **Important symbols/configuration:**  
  - `ACTION=="remove"` early exit.  
  - `KERNEL!="event[0-9]*"` filter to event nodes only.  
  - `ATTRS{phys}=="?*"` gate: only run helper when `phys` exists.  
  - `IMPORT{program}="@UDEV_TEST_PATH@libinput-device-group %S%p"` imports key/value output from helper.
- **Dependencies:** udev rule engine; external helper binary `libinput-device-group`; build-time path substitution via `@UDEV_TEST_PATH@`.
- **Integration role:** Front-door trigger for device grouping logic implemented in `libinput-device-group.c`.
- **Risks:** If `phys` is missing or unusual, grouping is skipped; helper output correctness directly affects grouping stability.
- **Study notes:** `%S%p` passes sysfs path; helper must print `KEY=VALUE` format for `IMPORT`.

### FILE: `sources/input/libinput/udev/90-libinput-fuzz-override.rules.in`
- **Purpose:** Model-specific fuzz handling pipeline for touchpads/touchscreens: extract fuzz into env props, then zero kernel fuzz.
- **Important symbols/configuration:**  
  - Guards: `ACTION!="remove"` and `KERNEL=="event*"`.  
  - Device class gating: `ENV{ID_INPUT_TOUCHPAD}=="1"` or `ENV{ID_INPUT_TOUCHSCREEN}=="1"`.  
  - Capability gate: `ATTRS{capabilities/abs}!="0"`.  
  - Two-step execution:  
    - `IMPORT{program}="@UDEV_TEST_PATH@libinput-fuzz-extract %S%p"`  
    - `RUN{program}+="@UDEV_TEST_PATH@libinput-fuzz-to-zero %S%p"`
- **Dependencies:** udev property population (including `60-evdev.hwdb` interaction), two helper binaries, substituted helper path.
- **Integration role:** Orchestrates ordering between property extraction and kernel mutation; bridges udev/hwdb semantics with libinput fuzz consumption.
- **Risks:** Explicitly documented re-trigger hazard: once fuzz is zeroed, repeated runs cannot recover original fuzz from kernel state.
- **Study notes:** The split across `IMPORT` and `RUN` is intentional for ordering semantics; changing it can break behavior.

### FILE: `sources/input/libinput/udev/libinput-device-group.c`
- **Purpose:** Helper program invoked by udev to emit `LIBINPUT_DEVICE_GROUP=...` for consistent grouping across related input interfaces.
- **Important symbols/configuration:**  
  - `main(argv[1]=syspath)` opens udev device and walks parents until `phys` exists.  
  - Reads `PRODUCT` (`bustype/vendor/product/version`) and builds group string.  
  - Normalization trims `"/input..."` suffix and some post-`-` dotted tails (Cintiq-specific heuristic).  
  - `#ifdef HAVE_LIBWACOM` path adds tablet-specific pairing logic.
  - Wacom helpers: `wacom_handle_paired`, `wacom_handle_ekr`, `find_tree_distance`.
- **Dependencies:** `libudev`; `libinput-util.h` helpers (`streq`, `safe_atoi_base`, `safe_strdup`, vendor/product constants); optional `libwacom`.
- **Integration role:** Data producer for `80-libinput-device-groups.rules.in` `IMPORT{program}`; defines grouping identity used by libinput higher layers.
- **Risks:**  
  - Heuristic string chopping may over/under-group non-target hardware patterns.  
  - Wacom path depends on runtime database quality and tree-distance assumptions.  
  - If `PRODUCT` parse fails, fallback string includes raw `product:phys`, potentially less stable.
- **Study notes:** The parent traversal and phys normalization are core; Wacom EKR handling is a targeted compatibility branch.

### FILE: `sources/input/libinput/udev/libinput-fuzz-extract.c`
- **Purpose:** Reads device fuzz values and prints `LIBINPUT_FUZZ_xx=value` properties for selected ABS axes.
- **Important symbols/configuration:**  
  - `handle_absfuzz`: reads live kernel abs fuzz via `libevdev` from device node (`O_RDONLY`).  
  - `handle_evdev_abs`: parses `EVDEV_ABS_XX` udev properties via `parse_evdev_abs_prop` to capture not-yet-applied hwdb fuzz.  
  - Axes handled: `ABS_X`, `ABS_Y`, `ABS_MT_POSITION_X`, `ABS_MT_POSITION_Y`.
- **Dependencies:** `libudev`, `libevdev`, Linux input ABI, local utilities (`util-files.h`, `util-macros.h`, `util-prop-parsers.h`).
- **Integration role:** First stage in fuzz override rule; emits env vars consumed by libinput after kernel fuzz is zeroed.
- **Risks:**  
  - Missing devnode/open/libevdev failures silently skip output.  
  - Duplicate/overlapping fuzz sources (kernel + EVDEV_ABS props) rely on consumer behavior for final interpretation.
- **Study notes:** Comment references kernel/hwdb timing issue; this file preserves fuzz metadata before mutation.

### FILE: `sources/input/libinput/udev/libinput-fuzz-to-zero.c`
- **Purpose:** Mutates kernel abs info to set fuzz=0 on selected axes after extraction.
- **Important symbols/configuration:**  
  - `reset_absfuzz_to_zero` opens devnode `O_RDWR`, checks `EV_ABS`, then for each target axis copies `input_absinfo`, sets `abs.fuzz=0`, and calls `libevdev_kernel_set_abs_info`.
  - Same axis set as extractor (`ABS_X`, `ABS_Y`, `ABS_MT_POSITION_X`, `ABS_MT_POSITION_Y`).
- **Dependencies:** `libudev`, `libevdev`, Linux input ABI, utility headers (`util-files.h`, `util-macros.h`).
- **Integration role:** Second stage in `90-libinput-fuzz-override.rules.in` (`RUN{program}`), ensuring kernel does not later reapply fuzz.
- **Risks:**  
  - Requires write permission/capability to input node; failures are non-fatal and may leave original fuzz active.  
  - Re-running after zeroing is irreversible for kernel state (matches rule-file caveat).
- **Study notes:** This tool intentionally does not print properties; it only performs state mutation after extractor has captured values.

