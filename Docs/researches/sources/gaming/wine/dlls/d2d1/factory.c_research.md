# Research: sources/gaming/wine/dlls/d2d1/factory.c

Source group: `group-018597-13f635641dbb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/d2d1/effect.c`

- **Purpose**
  - Implements Wine’s Direct2D effect subsystem core: effect instances (`ID2D1Effect`), effect properties (`ID2D1Properties`), effect context (`ID2D1EffectContext`), transform graph (`ID2D1TransformGraph`), transform node wrappers, and builtin effect registrations.
  - Provides mostly metadata/property plumbing; many rendering/advanced transform operations are still stubbed.

- **Important symbols / configuration**
  - COM wrappers and lifetimes: `d2d_effect_*`, `d2d_effect_context_*`, `d2d_transform_graph_*`, `d2d_draw_info_*`, `d2d_*_transform_*`.
  - Builtin registration entrypoint: `d2d_effects_init_builtins()`, mapping CLSIDs to XML descriptions + property bindings + factory functions.
  - Property system:
    - Dynamic property storage: `struct d2d_effect_properties`, `d2d_effect_properties_internal_add()`.
    - Generated getters/setters via macros: `EFFECT_PROPERTY_RW`, `BINDING_RW`.
    - Type helpers: `effect_property_type_size()`, `effect_impl_prop_get_helper()`, `effect_impl_prop_set_helper()`.
  - Effect creation flow: `d2d_effect_create()` (registry lookup -> property duplication -> graph create -> impl factory -> impl initialize -> graph node init).

- **Dependencies**
  - Internal D2D Wine structures/functions from `d2d1_private.h` (`d2d_factory_get_registered_effect`, device indexed-object store, array/list utilities).
  - COM/D2D interfaces (`ID2D1Effect*`, `ID2D1Transform*`, `ID2D1DrawInfo`), D3D11 shader creation APIs for `Load*Shader`.
  - XML-defined effect metadata consumed indirectly via registration in `factory.c`.

- **Integration role**
  - Runtime side of effect execution model: registered effect definitions become instantiable objects here.
  - Bridges app-facing D2D effect API calls into internal property state and transform graph topology.
  - Connects effect authoring model (properties + transform nodes) to device resources (shader cache, vertex buffers, color contexts).

- **Risks / gaps**
  - Significant `E_NOTIMPL`/`FIXME` surfaces: vertex buffer map/unmap, resource textures, transform-node-from-effect, many draw-info methods, output buffer/caching on transforms.
  - `d2d_effect_transform_graph_initialize_nodes()` currently errors on non-`ID2D1DrawTransform` nodes, despite probing broader transform kinds; may block valid graphs.
  - Property set path handles only limited primitive types without custom setter (`BOOL/UINT32/ENUM`), logs FIXME for others.
  - Float parsing for XML arrays ignores trailing garbage after last element by design; permissive parsing may hide malformed metadata.
  - Error-handling in deep property duplication/allocation paths can leak partially allocated nested structures if not cleaned at higher level.

- **Study notes**
  - Read together with `factory.c` parse/register path to understand how XML property schema maps into runtime property indices.
  - Track how `D2D1_PROPERTY_MIN_INPUTS/MAX_INPUTS/INPUTS` constrain `SetInputCount`.
  - For implementation work, prioritize stub clusters that gate real custom effects: draw info constant buffers, transform-node creation, resource textures.


## `sources/gaming/wine/dlls/d2d1/factory.c`

- **Purpose**
  - Implements `ID2D1Factory7` (and older factory interface compatibility), factory-wide object creation, effect registration/unregistration, and helper math/color conversion APIs exported by d2d1.
  - Owns builtin-effect lazy initialization and effect metadata parsing from XML (`RegisterEffectFromStream/String`).

- **Important symbols / configuration**
  - Global settings: `struct d2d_settings d2d_settings` with `max_version_factory` override (defaults to unlimited `~0u`).
  - Version gating in `d2d_factory_QueryInterface()` based on `d2d_settings.max_version_factory`.
  - Builtin init-once: `d2d_factory_init_builtin_effects()` + `InitOnceExecuteOnce`.
  - Effect registration pipeline:
    - `d2d_factory_register_effect_from_stream()/..._from_string()`
    - XML parser helpers: `parse_effect_xml()`, `parse_effect_property()`, `parse_effect_inputs()`.
  - Registry-config init at process attach: `d2d_settings_init()` reading:
    - `HKCU\Software\Wine\Direct2D`
    - `HKCU\Software\Wine\AppDefaults\<exe>\Direct2D`
    - key `max_version_factory`.

- **Dependencies**
  - `xmllite` (`IXmlReader`) for effect metadata parsing.
  - Wine list/utility infra (`wine/list.h`, list iteration macros).
  - D3D10/11/DXGI and internal d2d device/render-target constructors.
  - Internal effect/property helpers defined in effect module (`d2d_effect_init_properties`, `d2d_effect_properties_add`, etc.).

- **Integration role**
  - Central object factory for geometry, stroke style, state blocks, render targets, devices, and effect registration metadata.
  - Supplies effect registry consulted by `d2d_effect_create()` in `effect.c`.
  - Exposes thread model behavior via `ID2D1Multithread` shim (real CS enter/leave for MT factory, no-op for ST).

- **Risks / gaps**
  - XML parsing is strict in structure but limited in features: subproperties are explicitly ignored in `parse_effect_property()` (FIXME), potentially diverging from native behavior.
  - Duplicate registration logic increments `registration_count` for non-builtin effects; incorrect unregister balancing by callers can leave stale registrations.
  - Several factory APIs remain stubbed (`CreateGdiMetafile`), and behavior may differ from Windows under feature probes.
  - Configurable version limiting can intentionally hide interfaces; app compatibility may depend on registry state.
  - Error paths in parser/registration are mostly defensive, but malformed XML can still produce partial property state before cleanup.

- **Study notes**
  - Treat this as the authoritative “effect schema ingestion” layer; compare parsed property indices/types with how `effect.c` enforces set/get semantics.
  - For compatibility debugging, check `max_version_factory` first when QI to newer factory interfaces fails unexpectedly.
  - If extending custom effect support, start with parser coverage (`Property`, `Inputs`, subproperties) before runtime execution details.

