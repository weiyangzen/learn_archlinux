# Research: sources/graphics/mesa/src/gallium/drivers/ethosu/rules-ng.xsd

Source group: `group-021026-686279f946a8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/mesa/src/gallium/drivers/ethosu/rules-ng.xsd`

**Purpose**
- Defines an XML Schema (XSD) for Nouveau-style register database files (`rules-ng` format), validating structure for hardware domains, register layouts, bitfields/enums, and embedded documentation metadata.
- Acts as a contract for machine-readable register descriptions plus human-oriented docs (`brief`, `doc`, formatting/list tags).

**Important Symbols / Configuration**
- Root/schema setup:
  - `targetNamespace="http://nouveau.freedesktop.org/"`, `elementFormDefault="qualified"`, alias `rng`.
- Core top-level elements:
  - `database`, `import`, `copyright`, `domain`, `group`, `enum`, `bitset`.
- Register/modeling elements:
  - `reg8/reg16/reg32/reg64` (all use `registerType`), `array`, `stripe`, `use-group`, `bitfield`, `value`.
- Reusable structural groups:
  - `topGroup`, `regarrayGroup`, `docGroup`, `textformatGroup`, `listGroup`.
- Key attribute/simple types:
  - `Hexadecimal`, `HexOrNumber`, `Boolean` (`true/1/yes`, `false/0/no`), `Access` (`r/w/rw`), `DomainWidth` (`8/16/32/64`).
- Variant/config knobs across many types:
  - `varset`, `variants`, and occasionally `addvariant`, enabling conditional/variant register definitions.

**Dependencies**
- Standard XSD namespace: `http://www.w3.org/2001/XMLSchema`.
- Implicit dependency on producers/consumers of `rules-ng` XML (parsers/generators in Nouveau tooling or related Mesa/Nouveau data pipelines).
- References external format documentation in comments (`rules-ng-format.txt` from historical Nouveau CVS context).

**Integration Role**
- Validation layer for register database inputs likely consumed by tooling that generates code/docs or performs register decoding/introspection.
- Ensures consistent schema across hierarchical constructs:
  - chip/domain scopes (`domain`, `group`)
  - repeated layouts (`array`, `stripe`)
  - register semantics (`registerType`, `bitfieldType`, `enumType`)
  - docs embedded near definitions.

**Risks / Observations**
- `Hexadecimal` pattern allows only single decimal digit via `[0-9]` (not multi-digit decimal), which may be stricter than intended.
- `0x` patterns require at least one hex digit and separate upper/lowercase patterns; mixed-case hex literals are not accepted.
- Commented FIXME indicates `brief` should be limited to one per parent, but schema currently allows repeated `docGroup` in many places (`maxOccurs="unbounded"`), so that constraint is not enforced.
- `valueType.value` is free-form `string`, which weakens numeric validation for enum/value literals.
- Some optional structural attributes (`offsets`, `doffsets`, `index`, `usage`) are untyped `string`, pushing correctness checks to downstream tooling.

**Study Notes**
- Understand this schema in three layers:
  1. Top-level composition (`topGroup` under `database`/`domain`/`group`),
  2. Register-array composition (`regarrayGroup` recursion via `array`/`stripe`),
  3. Semantic leaf nodes (`registerType` + `bitfield` + `value`/`enum`).
- For parser work, pay special attention to variant fields (`varset`, `variants`) and mixed-content documentation nodes (`docType`, `listitemType`), since they combine text and nested tags.

