# Research: sources/multimedia/gstreamer/subprojects/gstreamer-sharp/ges/generated/gst-editing-services-abi.cs

Source group: `group-025163-3ddbc52d54d3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/ges/generated/gst-editing-services-abi.c`

- **Purpose**
  - Native-side ABI probe: prints `sizeof(...)` and `G_STRUCT_OFFSET(...)` for many GES classes/instances.
  - Produces machine-readable key/value lines (JSON-like strings) to be compared against managed binding expectations.

- **Important symbols/configuration**
  - `#include <ges/ges.h>` is the sole API source for type layouts.
  - `G_STRUCT_OFFSET(Type, field)` is used for field offset checks.
  - `G_GUINT64_FORMAT` + `(guint64)` normalize numeric output formatting.
  - Covers both class structs (virtual method slots/signals) and instance structs (`priv`, `uri`, timeline fields, etc.).

- **Dependencies**
  - GES/GStreamer C headers and GLib macros/types (`g_print`, `guint64`, `G_STRUCT_OFFSET`).

- **Integration role**
  - Acts as the authoritative native snapshot in an ABI compatibility test flow for `gstreamer-sharp` GES bindings.
  - Likely paired with the C# probe output to detect generator/binding drift.

- **Risks**
  - Auto-generated file: manual edits are lost.
  - Layout values are ABI/platform dependent (arch/compiler/options/library version), so comparisons must run in matched environments.
  - Checks many internal/private fields (`priv`), making tests sensitive to upstream struct changes.

- **Study notes**
  - Treat as generated fixture, not hand-maintained logic.
  - Focus review on output schema consistency and coverage breadth rather than code style.
  - For troubleshooting mismatches, map failing key to the exact C type/field printed here.

## `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/ges/generated/gst-editing-services-abi.cs`

- **Purpose**
  - Managed-side ABI probe mirroring the C probe: prints size and field offsets from generated C# binding metadata.
  - Validates that binding ABI metadata matches native GES layouts.

- **Important symbols/configuration**
  - Uses per-type metadata objects:
    - `Type.class_abi.Size`, `Type.class_abi.GetFieldOffset("...")`
    - `Type.abi_info.Size`, `Type.abi_info.GetFieldOffset("...")`
  - Output keys intentionally match C probe keys (e.g., `"GESAssetClass.start_loading"`), enabling direct diff.
  - Namespace imports include many `Gst.*` modules plus `GES`; only `GES`/`System` appear functionally required in this file, suggesting generator template-wide imports.

- **Dependencies**
  - Generated `gstreamer-sharp` bindings exposing `abi_info`/`class_abi`.
  - .NET runtime and GES binding assemblies.

- **Integration role**
  - Companion to `gst-editing-services-abi.c`; together they form native-vs-managed ABI conformance checks for GES bindings.
  - Helps catch breakage when upstream GES ABI changes or binding generation lags.

- **Risks**
  - Auto-generated; direct edits are not durable.
  - Relies on exact field-name strings; generator/native naming divergence breaks checks.
  - Same platform/version sensitivity as native side; cross-machine comparisons can produce false alarms.

- **Study notes**
  - This file is effectively a mirror map of C-side assertions encoded as runtime metadata queries.
  - When a mismatch appears, first verify environment parity, then inspect the corresponding binding type’s generated ABI metadata.

