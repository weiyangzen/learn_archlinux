# Research: sources/virtualization-containers/moby/vendor/github.com/go-openapi/spec/schemas/v2/schema.json

Source group: `group-033341-292b4edc8b37`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/go-openapi/spec/schemas/v2/schema.json`

### Purpose
Defines the full **Swagger/OpenAPI 2.0 document schema** (as JSON Schema draft-04) used to validate API specs.  
Top-level contract enforces `swagger`, `info`, and `paths`, with strict `additionalProperties: false` in most objects plus `x-` vendor-extension escape hatches.

### Important symbols / configuration
- Root metadata:
  - `id: http://swagger.io/v2/schema.json#`
  - `$schema: http://json-schema.org/draft-04/schema#`
  - `swagger` must be exactly `"2.0"`.
- Strictness model:
  - Widespread `additionalProperties: false`.
  - `patternProperties: "^x-"` allows extension fields via `vendorExtension`.
- Core structural defs:
  - `info`, `paths`, `definitions`, `parameters`, `responses`, `securityDefinitions`, `tags`.
- Operation/path model:
  - `pathItem` supports HTTP verbs + path-level `parameters`.
  - `operation` requires `responses`.
- Parameter model:
  - Split into `bodyParameter` vs `nonBodyParameter`.
  - Non-body branches: `header`, `query`, `formData`, `path` with location-specific constraints.
- Schema model:
  - `schema` is a Swagger-2-constrained JSON Schema-like object.
  - `fileSchema` isolates Swagger 2 `type: file` usage.
- Security model:
  - Supports `basic`, `apiKey`, and OAuth2 flows (`implicit`, `password`, `application`, `accessCode`).

### Dependencies
- Heavy external `$ref` dependency on **JSON Schema draft-04** canonical schema fragments (`properties/*`, `definitions/*`).
- Internal cross-references throughout `#/definitions/*`; consumers must resolve nested refs correctly.

### Integration role
Vendor asset for `go-openapi/spec` in Moby’s tree, likely consumed by tooling that parses/validates Swagger 2 specs before codegen, documentation, or API contract checks.  
Acts as a normative validation layer for legacy OpenAPI 2.0 descriptors.

### Risks
- Remote `$ref` URLs (json-schema.org) can be brittle in offline/air-gapped environments if resolver is not bundled/cached.
- Strict `additionalProperties: false` may reject producer-specific fields unless prefixed `x-`.
- Swagger 2.0 limitations are baked in (not OpenAPI 3.x), so feature mismatch is expected for modern specs.
- Complex `oneOf` branches for parameters/security can yield hard-to-debug validation errors.

### Study notes
- Start from root required fields, then trace `paths -> pathItem -> operation -> responses`.
- Compare `schema` vs full JSON Schema draft-04: this file intentionally narrows behavior.
- Pay attention to parameter-location rules (`path` requires `required: true`; `body` uses `schema`; `formData` allows `file`).
- Extension strategy is explicit: only `x-*` survives strict objects.

