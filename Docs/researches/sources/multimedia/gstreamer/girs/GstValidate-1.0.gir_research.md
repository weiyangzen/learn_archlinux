# Research: sources/multimedia/gstreamer/girs/GstValidate-1.0.gir

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/multimedia/gstreamer/girs/GstValidate-1.0.gir`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/multimedia/gstreamer/girs/GstValidate-1.0.gir/chunk-577b7162ed75-00001-of-00002_research.md` |
| 2 | 262144-273254 | `Docs/researches/chunks/sources/multimedia/gstreamer/girs/GstValidate-1.0.gir/chunk-577b7162ed75-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-577b7162ed75-00001-of-00002`

## CHUNK: `sources/multimedia/gstreamer/girs/GstValidate-1.0.gir` (bytes 0–262144, part 1/2)

### Purpose
This GIR file is the GObject Introspection surface for `libgstvalidate-1.0.so.0` (`gstreamer-validate-1.0`). It exposes the public Validate API used to:
- run validation sessions (`Runner`),
- monitor GStreamer objects (`Monitor` and subclasses),
- execute scripted scenario actions (`Scenario`, `Action`, `ActionType`),
- collect/report issues (`Issue`, `Report`, `Reporter`),
- compare/serialize media descriptors (`MediaDescriptor*`).

It is generated from C headers/sources, so it is an ABI/API description layer, not implementation logic.

### Important symbols and configuration surfaces
- Core orchestration:
  - `Runner` (subclass of `GstTracer`) manages run lifecycle, report collection, output (`printf`, `exit`), and signals (`report-added`, `stopping`).
  - `Monitor` base class + factory function `gst_validate_monitor_factory_create`.
- Monitor hierarchy:
  - `Monitor` -> `ElementMonitor` -> `BinMonitor` -> `PipelineMonitor`
  - `Monitor` -> `PadMonitor`
- Scenario/action system:
  - `Scenario` (action queue execution, seek execution helper, action lifecycle signals).
  - `Action`, `ActionType`, `ActionParameter`.
  - `register_action_type` / `register_action_type_dynamic`.
  - `ActionReturn` and `ActionTypeFlags` define execution semantics (sync/async/non-blocking/check/etc).
- Reporting system:
  - `Reporter` interface (implemented broadly by monitors/scenario/override/media descriptor objects).
  - `Issue` + `IssueFlags` + `IssueId` (quark-based IDs).
  - `Report` + `ReportLevel` + `ReportingDetails`.
  - Macros/functions for emitting reports (`REPORT`, `REPORT_ACTION`, `gst_validate_report*`).
- Override hooks:
  - `Override`, `OverrideRegistry`, callback handlers for buffer/event/query/caps/element-added interception.
- Media descriptor subsystem:
  - `MediaDescriptor` abstract base.
  - `MediaDescriptorParser` / `MediaDescriptorWriter`.
  - `MediaInfo` struct utilities (`inspect_uri`, `compare`, `save`, `load` non-introspectable).
- Config/env semantics visible in docs:
  - `GST_VALIDATE_REPORTING_DETAILS` controls report detail granularity.
  - `GST_VALIDATE_FILE` output sink for runner printing.
  - Scenario config mentions `scenario-action-execution-interval`.

### Dependencies
Declared GIR includes:
- `GLib`, `GObject`, `GModule`, `Gio`
- `Gst` 1.0
- `GstPbutils` 1.0

C-level dependency shape:
- heavy use of GObject types/interfaces/signals,
- GStreamer core objects (`GstPipeline`, `GstElement`, `GstPad`, `GstCaps`, `GstEvent`, `GstQuery`, etc.),
- miniobject-style manual ref/unref for some validate structs (`Action`, `Report`).

### Integration role in the larger codebase
This file is the contract used by language bindings and introspection consumers (Python/JS/etc) for GstValidate. It maps C APIs into introspectable classes/methods/properties/signals and records version/deprecation metadata (`version`, `deprecated-version`, `moved-to`), enabling:
- scripting validation runs,
- custom action type registration,
- report interception/policy control,
- media baseline capture/compare workflows.

### Risks and caveats
- Threading constraints are explicit in docs for `Action` (“Only access it from the default main context”).
- Ownership semantics are mixed and easy to misuse from bindings (`transfer-ownership` varies widely; many `full` returns).
- Several macros and varargs APIs are non-introspectable, so bindings may need wrapper functions (`introspectable="0"`).
- Deprecated aliases remain (`INTERLACED` -> `NON_BLOCKING`), which can cause compatibility confusion.
- `MediaDescriptorWriterFlags.NONE` value is `1` (not `0`), unusual for flags and worth careful handling.
- Some docs are placeholder `TODO`, so behavior details require consulting C sources.
- This is partial (chunk 1/2); tail APIs and any later declarations are not yet visible.

### Study notes / follow-up focus for chunk 2
- Confirm remaining global functions and enum/flag completions not fully shown at the end of this chunk.
- Map execution flow end-to-end:
  - `Runner` creation -> monitor factory -> scenario creation -> action execution -> report emission.
- Validate binding safety hotspots:
  - refcounted records (`Action`, `Report`, `Issue`) and ownership transfer correctness.
- Review how overrides are loaded/preloaded and attached in practice (`OverrideRegistry.preload/attach_overrides`).

### Chunk 2: `chunk-577b7162ed75-00002-of-00002`

## CHUNK: `sources/multimedia/gstreamer/girs/GstValidate-1.0.gir` (bytes `262144-273254`)

### Purpose
This chunk defines part of the `GstValidate` GIR API surface, focused on utility helpers for:
- parsing scenario/structure files,
- resolving variables in `GstStructure`,
- converting string values to enums/flags,
- extracting typed values (clock time, string arrays),
- lightweight expression parsing,
- fault/debug behavior (`spin_on_fault_signals`).

It is primarily introspection metadata (function signatures, ownership, nullability), not implementation logic.

### Important symbols and configuration cues
- `gst_validate_spin_on_fault_signals()`: void utility likely for debugging/crash handling behavior.
- `gst_validate_structs_parse_from_gfile()` / `gst_validate_utils_structs_parse_from_filename()`:
  - return `GList*` of parsed items (`gpointer`-typed entries),
  - use callback `GstValidateGetIncludePathsFunc` for include path resolution,
  - marked `introspectable="0"` (not exported to GI bindings).
- `gst_validate_structure_resolve_variables(source, structure, local_variables, flags)`:
  - applies variable substitution with `GstValidateStructureResolveVariablesFlags`.
- `gst_validate_structure_set_variables_from_struct_file(vars, struct_file)`:
  - imports variables from an external struct file.
- `gst_validate_utils_enum_from_str(type, str_enum, out enum_value)`:
  - returns `gboolean` success/failure.
- `gst_validate_utils_flags_from_str(type, str_flags)`:
  - returns bitmask (`guint`) directly.
- `gst_validate_utils_get_clocktime(structure, name, out retval)`:
  - documented to accept multiple numeric input types and normalize to `GstClockTime`.
- `gst_validate_utils_get_strv(str, fieldname)`:
  - returns owned `gchar**` from a `GstValueList` field.
- `gst_validate_utils_parse_expression(...)`:
  - expression evaluator with variable callback + error string output,
  - `introspectable="0"`.
- `gst_validate_utils_test_file_get_meta(testfile, use_fakesinks)`:
  - returns owned `GstStructure*` metadata.

### Dependencies visible in this chunk
- GLib/GObject: `GType`, `gboolean`, `guint`, `gchar**`, `GList`, `gpointer`.
- GStreamer core: `GstStructure`, `GstClockTime`.
- GIO: `GFile`.
- GstValidate-specific callback/flags types:
  - `GstValidateGetIncludePathsFunc`
  - `GstValidateParseVariableFunc`
  - `GstValidateStructureResolveVariablesFlags`

### Integration role
This appears to be the “plumbing” API layer used by validation/scenario tooling to:
- load structured test/scenario definitions,
- map textual config into typed runtime values,
- resolve variable scopes and expressions,
- extract media/test metadata for validation pipelines.

The GIR metadata enables language bindings where introspectable; non-introspectable functions remain C-only/internal-facing.

### Risks and edge cases
- Ownership/lifetime pitfalls:
  - multiple functions return owned pointers (`GstStructure*`, `gchar**`) that must be freed correctly.
- Ambiguous typed containers:
  - `GList<gpointer>` weak typing can lead to misuse if caller assumptions differ.
- Partial GI exposure:
  - `introspectable="0"` functions may create feature gaps for non-C consumers.
- Parsing robustness:
  - enum/flags/expression parsing depends on string correctness and callback behavior; error handling paths must be checked by callers.
- Variable resolution side effects:
  - resolution mutates structures and may depend on local/global variable precedence implied by flags.

### Study notes
- Follow up in corresponding C sources mentioned in docs (`gst-validate-utils.c/.h`) to confirm:
  - exact memory-free contracts for list elements and returned arrays/structures,
  - expected grammar and failure modes for `parse_expression`,
  - precedence/semantics of `StructureResolveVariablesFlags`,
  - behavior of `use_fakesinks` in metadata extraction.
