# Research: sources/desktop/mutter/clutter/clutter/clutter-virtual-input-device.h

Source group: `group-011539-d937824ba2d6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/mutter/clutter/clutter/clutter-types.h`

- **Purpose**
  - Core public type hub for Clutter: forward declarations, boxed/opaque structs, and foundational value types (`ClutterActorBox`, `ClutterPaintVolume`, `ClutterMargin`), plus progress-function API for interpolation.
  - Enforces include discipline: only via `<clutter/clutter.h>` unless `CLUTTER_COMPILATION`.

- **Important symbols/configuration**
  - Type macros: `CLUTTER_TYPE_ACTOR_BOX`, `CLUTTER_TYPE_MARGIN`, `CLUTTER_TYPE_PAINT_VOLUME`, `CLUTTER_TYPE_PERSPECTIVE`.
  - Sentinels/macros: `CLUTTER_ACTOR_BOX_INIT`, `CLUTTER_ACTOR_BOX_INIT_ZERO`, `CLUTTER_ACTOR_BOX_UNINITIALIZED` (uses infinities).
  - API groups:
    - `ClutterActorBox` geometry ops (`init`, `get_*`, `contains`, `interpolate`, `clamp_to_pixel`, `union`, `is_initialized`).
    - `ClutterPaintVolume` 3D bounds ops (origin/size/depth/scale/union/from-allocation).
    - `ClutterMargin` boxed helpers (`new/copy/free`).
    - `ClutterProgressFunc` + `clutter_interval_register_progress_func()` for type-specific interpolation.
  - Uses `G_DEFINE_AUTOPTR_CLEANUP_FUNC` for RAII-like cleanup in GLib C.

- **Dependencies**
  - GLib/GObject (`GType`, `GValue`, boxed types).
  - Graphene (`graphene_point3d_t`) for geometry.
  - Cogl and Clutter enums/macros headers.

- **Integration role**
  - Shared ABI contract across most of Clutter’s actor/layout/animation pipeline.
  - Progress function registration is consumed by interval/timeline animation machinery.

- **Risks**
  - `ClutterActorBox` uses floating geometry and sentinel infinities; callers must handle initialization checks consistently.
  - `clutter_interval_register_progress_func()` is global behavior per `GType`; conflicting registrations can affect unrelated animation code.

- **Study notes**
  - Pair with implementations in `clutter-actor-box.c`, `clutter-paint-volume.c`, and interval code (`clutter-interval*.c`) to understand semantics and edge cases.

---

## `sources/desktop/mutter/clutter/clutter/clutter-util.c`

- **Purpose**
  - Internal utility implementation for:
    - Full vertex transform/projection into viewport coordinates.
    - Runtime registry/dispatch of per-`GType` animation progress functions.

- **Important symbols/configuration**
  - `_clutter_util_fully_transform_vertices(...)`:
    - Fast path for `n_vertices >= 4`: multiply `modelview * projection` once, then project.
    - Small-vertex path: transform then project separately.
    - Converts from GL NDC-ish space to window coords via `MTX_GL_SCALE_*`, rounds x/y to 1/256 (`clutter_round_to_256ths`).
  - Progress registry:
    - `ProgressData { GType value_type; ClutterProgressFunc func; }`
    - Static `GHashTable *progress_funcs`, guarded by `G_LOCK(progress_funcs)`.
    - `_clutter_has_progress_function`, `_clutter_run_progress_function`, public `clutter_interval_register_progress_func`.

- **Dependencies**
  - Graphene matrix math + Cogl matrix projection helpers.
  - GLib hash table and thread lock primitives.
  - Clutter private headers and interval API.

- **Integration role**
  - Geometry utility underpins picking/painting coordinate conversion paths.
  - Progress-function registry supports extensible interpolation behavior used by `ClutterInterval`.

- **Risks**
  - Potential lock contention in progress-function lookup/dispatch if heavily used from multiple threads.
  - Manual memory handling around hash entries must stay consistent with `g_hash_table_new_full` destroy callbacks.
  - Coordinate conversion assumptions (viewport layout, W component behavior) are critical for correctness.

- **Study notes**
  - Verify call sites of `_clutter_util_fully_transform_vertices` for viewport conventions.
  - Check interval compute path to confirm when `_clutter_run_progress_function` fallback occurs.

---

## `sources/desktop/mutter/clutter/clutter/clutter-virtual-input-device.c`

- **Purpose**
  - Base GObject implementation of virtual input device abstraction; forwards synthetic input notifications to class vfuncs and stores immutable construction properties (`seat`, `device-type`).

- **Important symbols/configuration**
  - Private struct:
    - `ClutterSeat *seat`
    - `ClutterInputDeviceType device_type`
  - Public forwarding methods:
    - Motion: relative/absolute.
    - Buttons/keys/keyvals.
    - Scroll: discrete/continuous.
    - Touch: down/motion/up with slot range checks against `CLUTTER_VIRTUAL_INPUT_DEVICE_MAX_TOUCH_SLOTS`.
  - Properties (construct-only):
    - `"seat"` (`CLUTTER_TYPE_SEAT`)
    - `"device-type"` (`CLUTTER_TYPE_INPUT_DEVICE_TYPE`, default `CLUTTER_POINTER_DEVICE`).

- **Dependencies**
  - GObject property system.
  - Clutter seat and enum type systems.
  - Class vfunc contract from header.

- **Integration role**
  - Framework layer used by backend-specific subclasses to inject synthetic input into Clutter/Mutter input stack.

- **Risks**
  - Most notify methods call vfuncs without null checks; subclasses are expected to implement handlers.
  - `seat` is assigned from property without explicit ref-management in this file; relies on object construction/lifetime conventions elsewhere.
  - `get_device_type()` returns `int` not enum type in signature, reducing type safety.

- **Study notes**
  - Inspect backend subclasses for concrete vfunc implementations and ownership patterns of `seat`.

---

## `sources/desktop/mutter/clutter/clutter/clutter-virtual-input-device.h`

- **Purpose**
  - Public/semipublic API declaration for virtual input device type and event injection interface.

- **Important symbols/configuration**
  - `G_DECLARE_DERIVABLE_TYPE(ClutterVirtualInputDevice, ...)`.
  - `CLUTTER_VIRTUAL_INPUT_DEVICE_MAX_TOUCH_SLOTS 32u`.
  - Input state enums:
    - `ClutterButtonState` (`RELEASED`, `PRESSED`)
    - `ClutterKeyState` (`RELEASED`, `PRESSED`)
  - Class vfunc table defines full synthetic event surface (motion, button/key, scroll, touch).
  - Accessors:
    - `clutter_virtual_input_device_get_device_type()`
    - `clutter_virtual_input_device_get_seat()`.

- **Dependencies**
  - GLib object types, fixed-width integers, and `clutter-seat.h` for seat and scroll enums/flags.

- **Integration role**
  - Contract that backend implementations must satisfy; C file provides shared dispatch wrappers.

- **Risks**
  - API assumes subclass completeness; missing vfunc implementations can crash at dispatch time.
  - Touch-slot cap is compile-time constant; mismatch with backend capabilities must be handled upstream.

- **Study notes**
  - Cross-check with `clutter-seat` and input device internals to map how synthetic events become regular Clutter events.

---

## `sources/desktop/mutter/clutter/clutter/clutter.h`

- **Purpose**
  - Umbrella public header for Clutter: single include point exporting most actor/effects/layout/input/timeline APIs.

- **Important symbols/configuration**
  - Defines `__CLUTTER_H_INSIDE__` before including internals, then undefines it.
  - Includes `clutter-types.h` first, then broad API surface (actors, effects, input, stage, transitions, etc.).
  - Includes `clutter-virtual-input-device.h`, exposing synthetic input abstraction in umbrella API.

- **Dependencies**
  - Depends transitively on nearly entire clutter public header set.

- **Integration role**
  - Primary entrypoint for consumers and for enforcing include policy used by other headers (`clutter-types.h` guard).

- **Risks**
  - Large transitive include footprint can increase build times and leak broader API surface than needed.
  - Header-order coupling matters due to compile guards/macros.

- **Study notes**
  - For minimal compile dependencies, internal code may prefer narrower headers instead of this umbrella.

---

## `sources/desktop/mutter/clutter/clutter/gen-keyname-table.py`

- **Purpose**
  - Build-time generator that converts `keynames.txt` into `clutter-keyname-table.h` containing:
    - NUL-separated key name blob.
    - keyval→offset lookup table.

- **Important symbols/configuration**
  - `Key` dataclass: `name`, `keyval`, computed `offset`.
  - Input parsing regex: `^\s*(0x[0-9a-f]+)\s+([\w_]*\S)\s+(1)?\s*$`.
    - Accepts optional third flag but ignores it semantically.
  - Skips comment lines starting with `!`.
  - Emits generation timestamp (`time.gmtime()`).

- **Dependencies**
  - Python stdlib only: `dataclasses`, `sys`, `re`, `time`.

- **Integration role**
  - Produces static C data likely consumed by keyval/keyname conversion routines (`clutter-keyval.c` / related tables).

- **Risks**
  - Regex only accepts lowercase hex digits (`[0-9a-f]`); uppercase hex input would fail.
  - No sorting/deduplication; output preserves source order including aliases/duplicate keyvals.
  - Build reproducibility impacted by embedded timestamp unless build system strips/replaces.

- **Study notes**
  - Confirm Meson custom target wiring elsewhere (not shown in provided snippet) to ensure table regeneration on input changes.

---

## `sources/desktop/mutter/clutter/clutter/keynames.txt`

- **Purpose**
  - Canonical mapping dataset of X/keysym-style key names to numeric keyvals, including many aliases and international/script-specific entries.

- **Important symbols/configuration**
  - Format: `0xHEX name [optional-flag]`.
  - Contains intentional duplicate keyvals with alternate names (`Oslash`/`Ooblique`, `Mode_switch` variants, etc.).
  - Covers broad domains: ASCII, Latin extensions, Cyrillic/Greek/Arabic/Hangul/Thai/Armenian/Georgian, braille, XF86 multimedia/system keys, virtual terminal switches.

- **Dependencies**
  - Consumed by `gen-keyname-table.py` to generate C lookup table.

- **Integration role**
  - Data backbone for human-readable key name translation and reverse lookup flows in Clutter input/key handling.

- **Risks**
  - Duplicate mappings can create ambiguity if reverse lookup expects unique name per keyval.
  - Any malformed line breaks generator hard (`sys.exit` on parse failure).
  - File scale is large; manual edits are error-prone without validation tooling.

- **Study notes**
  - If updating entries, keep alias behavior intentional and verify downstream lookup semantics (first-match vs multi-name awareness).

---

## `sources/desktop/mutter/clutter/clutter/meson.build`

- **Purpose**
  - Build definition for the Clutter sublibrary inside Mutter (`libmutter-clutter-<api_version>`), including source/header lists, generated code, introspection, install/export metadata.

- **Important symbols/configuration**
  - Header/source inventories:
    - `clutter_headers`, `clutter_sources`, `clutter_private_headers`.
    - Optional font/pango sets gated by `have_fonts`.
  - Generated artifacts:
    - `gnome.mkenums` → `clutter-enum-types.[ch]`.
    - `gnome.genmarshal` → `clutter-marshal.[ch]`.
  - Library config:
    - `gnu_symbol_visibility: 'hidden'`, version `0.0.0`, soversion `0`.
    - Links with `libmutter_cogl`; uses `clutter_deps`.
  - Introspection (`have_introspection`):
    - Generates GIR with includes for GLib/GObject/Gio/Atk/Pango and Mutter Cogl/Mtk GIRs.
  - Installs headers and emits pkg-config via `pkg.generate`.

- **Dependencies**
  - Meson + GNOME module APIs.
  - Clutter, Cogl, Mtk, GLib stack, optional Pango font path.

- **Integration role**
  - Central assembly point controlling what compiles, what is installed, and what is introspected for bindings.

- **Risks**
  - Manually maintained source/header lists can drift from filesystem (missing new files or stale entries).
  - Feature-flag branches (`have_fonts`, `have_introspection`) can hide build breakage in less-tested configurations.
  - Symbol visibility hidden by default means export correctness depends on proper `CLUTTER_EXPORT` annotations.

- **Study notes**
  - For API surface changes, update both header/source lists and introspection source/header sets consistently.
  - Check where `gen-keyname-table.py` is wired into Meson targets (not present in this snippet) when auditing key table updates.

