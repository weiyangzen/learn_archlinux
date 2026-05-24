# Research: sources/virtualization-containers/podman/test/tools/vendor/github.com/go-swagger/go-swagger/generator/templates/simpleschema/defaultsinit.gotmpl

Source group: `group-034953-22ace1ae392e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/test/tools/vendor/github.com/go-swagger/go-swagger/generator/templates/simpleschema/defaultsinit.gotmpl`

- **Purpose:** Emits generated Go code that *post-initializes* default values when direct literal assignment is not sufficient, especially for custom `strfmt`-like primitives and array/nested defaults.
- **Important symbols/configuration:**
  - Branching keys: `.IsPrimitive`, `.IsCustomFormatter`, `.IsArray`, `.Child.IsPrimitive`, `.Child.IsArray`.
  - Template helpers: `varname`, `stringContains`, `json`, `printf`.
  - Initialization paths:
    - Custom primitive formatter: `{{varname .ID}}Default.UnmarshalText([]byte("..."))`.
    - Arrays / guarded non-primitives: `json.Unmarshal([]byte(`...`), &{{varname .ID}}Default)`.
  - Error handling is explicit and fatal: constructs `msg := fmt.Sprintf(...)` then `panic(msg)`.
- **Dependencies:** Generated code depends on `fmt` and `encoding/json`, plus target type methods like `UnmarshalText([]byte)` for formatter-backed types.
- **Integration role:** Complements default variable declaration template(s) by handling cases that cannot be fully represented as compile-time Go literals.
- **Risks/edge cases:**
  - Invalid spec defaults cause startup panic in generated code (intentional fail-fast).
  - Guard branches marked “shouldn’t get there” indicate fallback behavior, suggesting upstream schema classification must stay correct.
  - JSON payload is embedded as a raw string literal; malformed serialization or escaping issues would surface at runtime via panic.
- **Study notes:** Check where this template is invoked relative to default var declaration to confirm `UnmarshalText`/`json.Unmarshal` runs before any default use.

## FILE: `sources/virtualization-containers/podman/test/tools/vendor/github.com/go-swagger/go-swagger/generator/templates/simpleschema/defaultsvar.gotmpl`

- **Purpose:** Emits declaration/initial assignment for `{{varname .ID}}Default`, selecting literal initialization strategy by schema shape and formatter status.
- **Important symbols/configuration:**
  - Core discriminator flags: `.IsPrimitive`, `.IsCustomFormatter`, `.IsArray`, `.Child.*`.
  - Template helpers: `varname`, `printGoLiteral`, `arrayInitializer`, `stringContains`.
  - Key strategies:
    - Primitive + non-custom: typed literal `{{.GoType}}({{printGoLiteral .Default}})`.
    - Primitive + custom:
      - If `.Zero` contains `("...")`, direct constructor-style init.
      - Else initialize with `.Zero` and rely on `defaultsinit.gotmpl` to call `UnmarshalText`.
    - Arrays:
      - Primitive child non-custom: slice literal via `arrayInitializer`.
      - Primitive child custom or nested arrays: initialize `.Zero` and defer to JSON unmarshal init.
- **Dependencies:** Relies on generator-time metadata (`.Zero`, `.GoType`, `.Default`, child typing info) and helper funcs from the template engine.
- **Integration role:** Provides the baseline declaration state that `defaultsinit.gotmpl` may later mutate for complex defaults.
- **Risks/edge cases:**
  - If post-init code is skipped, custom formatter defaults using `.Zero` may remain unset.
  - “Shouldn’t have that” fallback paths indicate tolerant emission but potential upstream schema/model mismatch.
  - Nested array defaults intentionally avoid deep literal init here, increasing reliance on runtime JSON unmarshal path.
- **Study notes:** Review paired generated output for formatter types (e.g., date/datetime/duration) to verify constructor-vs-`UnmarshalText` split behaves as intended.

