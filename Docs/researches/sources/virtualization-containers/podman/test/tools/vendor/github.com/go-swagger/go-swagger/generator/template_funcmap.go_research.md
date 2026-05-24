# Research: sources/virtualization-containers/podman/test/tools/vendor/github.com/go-swagger/go-swagger/generator/template_funcmap.go

Source group: `group-034943-197f5ef35127`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/podman/test/tools/vendor/github.com/go-swagger/go-swagger/generator/template_funcmap.go`

- Purpose: helper functions exposed to Go templates used by go-swagger code generation (naming, docs rendering, type/doc formatting, validation-friendly helpers, CLI naming helpers).
- Important symbols/configuration:
  - Serialization/helpers: `asJSON`, `asPrettyJSON`, `dict`, `isInteger`.
  - Naming/text transforms: `pascalize`, `prefixForName`, `pluralizeFirstWord`, `dropPackage`, `containsPkgStr`, `cleanupEnumVariant`.
  - Template formatting: `padSurround`, `padComment`, `blockComment`, `markdownBlock`.
  - Doc type resolution: `resolvedDocType`, `resolvedDocSchemaType`, `resolvedDocElemType`, `resolvedDocCollectionFormat`.
  - Runtime/doc utilities: `httpStatus`, `gt0`, `errorPath`.
  - Globals: `mdNewLineReplacer`, `interfaceReplacer`; constant `mdNewLine = "</br>"`.
- Dependencies:
  - Stdlib: `encoding/json`, `fmt`, `math`, `reflect`, `strconv`, `strings`, `unicode`.
  - External: `go-openapi/inflect`, `go-openapi/runtime`, `go-openapi/swag`.
  - Internal generator types: `GenSchema`, `GenDefinition`, `GenParameter`, `GenResponse`, `GenOperation`, `GenItems`, `GenHeader`, `resolvedType`, `docFormat`.
- Integration role: these are the concrete function implementations that `DefaultFuncMap` wires into template execution; behavior here directly affects generated model/client/server/CLI code and markdown docs.
- Risks:
  - `errorPath` returns error on unexpected input type; template misuse can fail generation.
  - `schemaDocType` callers panic on wrong type upstream (in funcmap wrapper), making template contracts strict.
  - `mdNewLine` uses `</br>` (non-standard HTML; usually `<br/>`), potentially odd markdown rendering.
  - `isInteger` string parsing uses base-10 int64 only; large/unsigned string edge cases excluded.
- Study notes:
  - Trace together with `template_repo.go` `DefaultFuncMap` to see which helpers are actually template-visible.
  - `resolvedDoc*` functions are documentation-only type renderers, separate from actual Go type resolution in `types.go`.

## `sources/virtualization-containers/podman/test/tools/vendor/github.com/go-swagger/go-swagger/generator/template_repo.go`

- Purpose: template repository system for loading embedded/default/contrib/custom `.gotmpl` files, registering template functions, protecting core template names, and resolving inter-template dependencies.
- Important symbols/configuration:
  - Global init: `initTemplateRepo()` sets `FuncMapFunc = DefaultFuncMap`, `swag.GoNamePrefixFunc = prefixForName`, loads assets/protected templates, initializes `docFormat`.
  - Func map assembly: `DefaultFuncMap(*LanguageOpts)` merges Sprig + generator-specific helpers.
  - Template sources: `defaultAssets()` (embedded template payload map), `defaultProtectedTemplates()` (reserved template names).
  - Repository API: `NewRepository`, `LoadDefaults`, `LoadDir`, `LoadContrib`, `AddFile`, `Get`, `MustGet`, `DumpTemplates`, `ShallowClone`, `SetAllowOverride`.
  - Dependency machinery: `flattenDependencies`, `addDependencies`, `findDependencies(parse.Node)`.
  - Protection/override controls: `allowOverride` field and `protectedTemplates` map.
- Dependencies:
  - Stdlib: `text/template`, `text/template/parse`, filesystem/path utilities, `sync`, `log`, `maps`.
  - External: `Masterminds/sprig/v3`, `kr/pretty`, `go-openapi/swag`.
  - Internal symbols from same package: helper funcs from `template_funcmap.go`, `MustAsset`, `AssetNames`, `LanguageOpts`.
- Integration role:
  - Central template registry for generator pipeline; every codegen surface (models/validators/server/client/cli/markdown) is bootstrapped through this repository.
  - Ensures templates can be extended while preventing accidental overwrite of protected core fragments unless explicitly allowed.
- Risks:
  - `Repository` map access is only partially synchronized (`ShallowClone` locks; `addFile`/`Get` do not), so shared concurrent mutation/use may race.
  - `LoadDir` skips unreadable files silently; missing template updates may be hard to notice.
  - `addFile` overwrite rules are broad at template-definition level; a single protected `define` blocks whole file.
  - Dependency discovery only walks selected parse node kinds; unusual template constructs could evade detection.
- Study notes:
  - For customization behavior, focus on `addFile()` protection logic and naming (`swag.ToJSONName` of file path).
  - For failure modes, inspect `addDependencies()` errors (`could not find template X`) and template parse failures.

## `sources/virtualization-containers/podman/test/tools/vendor/github.com/go-swagger/go-swagger/generator/types.go`

- Purpose: core Swagger/OpenAPI schema-to-Go type resolution engine used by generator templates and code emission, including nullability, formats, refs, arrays/maps/objects, aliases, and `x-go-type` external type support.
- Important symbols/configuration:
  - Constants for Swagger primitives and supported extensions (`x-go-type`, `x-nullable`, `x-isnullable`, `x-go-name`, `x-go-enum-ci`, etc.).
  - `typeResolver` with document/package context and definition tracking (`KnownDefs`, `definitionPkg`, keep-definitions package behavior).
  - Main resolver flow: `ResolveSchema`, `resolveSchemaRef`, `resolveFormat`, `resolveArray`, `resolveObject`, `knownDefGoType`, `goTypeName`.
  - Nullability policy helpers: `isNullable`, `isNullableOverride`, `nullableBool`, `nullableNumber`, `nullableString`, `nullableStrfmt`.
  - Validation guards: `guardValidations`, `guardFormatConflicts`.
  - Type model: `resolvedType` struct plus methods `Zero`, `ToString`, `setExtensions`, `setKind`.
  - External type decoding: `externalTypeDefinition`, `hasExternalType`, `shortCircuitResolveExternal`.
- Dependencies:
  - Stdlib: `fmt`, `log`, `filepath`, `reflect`, `strings`.
  - External: `go-openapi/spec`, `go-openapi/loads`, `go-openapi/swag`, `go-viper/mapstructure/v2`, `kr/pretty`.
  - Internal globals/maps expected elsewhere: `typeMapping`, `formatMapping`, `customFormatters`, `primitives`, `zeroes`.
- Integration role:
  - Feeds resolved typing metadata into `GenSchema` and template logic; determines generated signatures, pointer semantics, map/slice element types, and validation behavior across model/server/client generation.
  - Directly consumed by template helpers (`schemaDocType`, enum/nullable logic downstream).
- Risks:
  - High cognitive complexity paths (`ResolveSchema`, `resolveObject`) increase regression risk on edge-case specs.
  - Nullable decisions are nuanced and context-dependent; small changes can alter wire/API semantics in generated code.
  - External type hints (`x-go-type`) can bypass normal validation/type inference; malformed hints degrade to warnings.
  - Multiple-type JSON Schema handling is limited (`firstType` takes first and warns), so mixed-type schemas are only partially supported.
  - Validation mutators (`guardValidations`) intentionally drop incompatible validations, potentially surprising users who expect strict preservation.
- Study notes:
  - Read in sequence: `ResolveSchema` -> `resolveSchemaRef` -> `resolveFormat` -> `resolveArray`/`resolveObject`.
  - Track where `isRequired` is threaded; it strongly affects pointer/nullability output.
  - For debugging generated-type oddities, inspect extension handling (`x-nullable`, `x-go-type`, `x-go-name`) before template layer.

