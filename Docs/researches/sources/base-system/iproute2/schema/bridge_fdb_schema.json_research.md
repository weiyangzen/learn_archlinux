# Research: sources/base-system/iproute2/schema/bridge_fdb_schema.json

Source group: `group-003355-4d3c6eb473bc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/iproute2/schema/bridge_fdb_schema.json`

### Purpose
Defines a JSON Schema (Draft-04) for validating/parsing output shaped like `bridge fdb show` records: an array of forwarding database (FDB) entry objects.

### Important symbols / configuration
- Top-level:
  - `"$schema": "http://json-schema.org/draft-04/schema#"`
  - `"type": "array"` with object `"items"`.
- Entry fields (all optional in this schema):
  - Interface/ownership: `dev`, `master`, `viaIf`, `viaIfIndex`, `linkNetNsId`
  - Addressing: `mac`, `dst`, `vlan`, `vni`, `port`
  - State/lifecycle: `state`, `used`, `updated`, `opCode`
  - Flags:
    - `flags` is an array of enum values: `self`, `master`, `router`, `offload`
    - `uniqueItems: true` prevents duplicate flags
  - `opCode` enum only allows `"deleted"` (deletion marker use case)

### Dependencies
- Depends on a JSON Schema validator that supports Draft-04 semantics.
- Implicitly coupled to `iproute2`/`bridge` JSON output conventions for FDB fields.

### Integration role
Acts as a contract between raw `bridge fdb` data producers and downstream consumers (parsers, telemetry, tests, or API layers), ensuring field types and constrained enum values are consistent.

### Risks / limitations
- No `required` list: accepts empty objects and partial records.
- No `additionalProperties: false`: unknown keys pass validation.
- `mac` and `dst` are plain strings (no format/pattern constraints).
- Integer fields have no min/max bounds.
- `state` is free-form string despite documented patterns (`permanent`, `static`, etc.).

### Study notes
- This schema is permissive by design; likely intended for compatibility across kernel/iproute2 variants.
- If stricter validation is needed, likely extensions are:
  - add `required` for core keys (`mac`, `dev` etc.),
  - constrain `mac` with regex,
  - tighten `state` into enum/pattern,
  - disable unknown keys with `additionalProperties: false`.

