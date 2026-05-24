# Research: sources/virtualization-containers/moby/api/templates/structfield.gotmpl

Source group: `group-032321-7746d192c82f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: [sources/virtualization-containers/moby/api/templates/schema.gotmpl](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/api/templates/schema.gotmpl)

- **Purpose**: Custom Go template overriding go-swagger’s `schema.gotmpl` for Moby API codegen. It intentionally suppresses generated marshal/validate/context-validate/binary methods and keeps only selected type/interface scaffolding.
- **Important symbols/configuration**:
  - Branching on schema traits: `.IsBaseType`, `.IsSuperAlias`, `.IsEmbedded`, `.IsComplexObject`, `.IsTuple`, `.IsAdditionalProperties`, `.IsSubType`.
  - Custom behavior for polymorphism via discriminator getters/setters (`DiscriminatorField`, `DiscriminatorValue`).
  - Default JSON handling block (`.Default`) still generates `UnmarshalJSON`.
  - `mapOrSliceGetter` template defines interface signatures for `AdditionalProperties` / `AdditionalItems`.
  - Multiple upstream templates are explicitly commented out with `TODO(moby): Disabled for moby/api` (serializer/validator/context validator/marshal binary).
- **Dependencies**:
  - go-swagger template runtime functions and data model (`pascalize`, `camelize`, `humanize`, `json`, `stringContains`, `template` calls).
  - Generated code may still rely on `encoding/json` when default unmarshal is emitted.
  - Tied to upstream template structure from go-swagger `v0.33.1` (noted in file header).
- **Integration role**: Core generator override that changes what Moby API Go types implement. It reduces generated behavior surface (less runtime validation/serialization logic) while preserving type definitions and polymorphic accessors needed by API model code.
- **Risks**:
  - Validation and context validation are effectively disabled, so schema constraints may not be enforced in generated models.
  - Divergence from upstream template can break on go-swagger upgrades.
  - TODO-noted gaps around `AdditionalProperties` in base/subtypes can cause incomplete inheritance behavior.
  - Alias/base-type edge cases depend on nuanced branching and may regress silently.
- **Study notes**:
  - Compare against upstream `schema.gotmpl` to track exactly what Moby removed.
  - Audit downstream code paths for assumptions about `Validate()`/serializer presence.
  - Pay attention to discriminator and alias generation in polymorphic models.

### FILE: [sources/virtualization-containers/moby/api/templates/structfield.gotmpl](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/api/templates/structfield.gotmpl)

- **Purpose**: Custom struct-field template for Moby to fix name mangling of `IPv4`/`IPv6` during field generation.
- **Important symbols/configuration**:
  - `structfield` template rewrites `pascalize .Name` with `replace "IPV4" "IPv4"` and `replace "IPV6" "IPv6"`.
  - Preserves doc/validation comment emission for non-base types.
  - Defines tuple/interface/private field variants: `tuplefield`, `structfieldIface`, `tuplefieldIface`, `privstructfield`, `privtuplefield`.
- **Dependencies**:
  - go-swagger template functions (`pascalize`, `camelize`, `replace`) and schema metadata (`.Name`, `.PrintTags`, `.CustomTag`, `.IsBaseType`).
- **Integration role**: Low-level naming override used wherever model struct fields and related interfaces/private backing fields are emitted; ensures generated Go API types keep expected `IPv4`/`IPv6` casing.
- **Risks**:
  - Fix is narrow and string-based; other acronym/casing bugs remain possible.
  - Coupling to upstream field-generation semantics may require maintenance on generator upgrades.
- **Study notes**:
  - Validate generated models containing IPv4/IPv6 properties to ensure JSON tags and method names remain consistent.
  - Track whether upstream go-swagger has fixed this, to potentially remove local patch.

