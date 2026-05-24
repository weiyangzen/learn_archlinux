# Research: sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/gstreamer-sharp.dll.config

Source group: `group-025172-38f848b3bc81`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/AssemblyInfo.cs.in`
- **Purpose:** Template for C# assembly attributes, filled by build-time substitutions (`@...@`) to stamp package identity/version/signing data.
- **Important symbols/config:** `AssemblyTitle/Description/Company/Copyright/Version`, `AssemblyDelaySign(false)`, `AssemblyKeyFile("@ASSEMBLY_NAME@.snk")`.
- **Dependencies:** .NET `System.Reflection`; expects build system to provide token values and a `.snk` key file.
- **Integration role:** Feeds metadata/signing into produced `gstreamer-sharp` assembly; likely consumed by Meson/autotools-style configure substitution before compilation.
- **Risks:** Missing or wrong substitution values can produce broken identity/versioning; missing `.snk` causes signing/build failures; legacy `AssemblyKeyFile` path assumptions can break in modern SDK-style builds.
- **Study notes:** Verify where tokens are substituted and whether strong-name signing is still required in current pipeline.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/Gst-1.0-merged.metadata`
- **Purpose:** Post-processing metadata override for generated bindings.
- **Important symbols/config:** Removes `introspectable` attribute from methods named `ref` and `unref`.
- **Dependencies:** Consumed by the binding generator over GIR/API XML; depends on XPath-based metadata engine.
- **Integration role:** Ensures `ref/unref` methods are not treated with incorrect introspection semantics in merged Gst metadata.
- **Risks:** Broad XPath (`method[@name='ref'|'unref']`) may affect multiple types unintentionally; generator behavior may change if metadata schema changes.
- **Study notes:** Confirm whether this is a workaround for duplicate/manual lifetime management in custom code.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/gstreamer-sharp.csproj`
- **Purpose:** SDK-style .NET project definition for gstreamer-sharp managed assembly.
- **Important symbols/config:** `TargetFrameworks=netstandard2.0;net5.0`, `RootNamespace=Gst`, `LangVersion=10`, `AllowUnsafeBlocks=true` for Debug/Release.
- **Dependencies:** NuGet `GLibSharp.GLibSharp`, `GLibSharp.GioSharp`, `GLibSharp.AtkSharp` all pinned to `3.22.0`.
- **Integration role:** Defines managed compile targets and package dependencies when building outside Meson or in .NET tooling.
- **Risks:** Dual build systems (Meson + csproj) can drift; old target frameworks may constrain API usage; pinned package versions can lag ABI/API changes.
- **Study notes:** Check whether Meson and csproj compile the same source set and whether `AtkSharp` is actually needed by current code.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/gstreamer-sharp.dll.config`
- **Purpose:** Runtime native library remapping (`dllmap`) for P/Invoke names to platform-specific sonames.
- **Important symbols/config:** Maps Windows-style names (`gstreamer-1.0-0.dll`, etc.) to Linux `.so` and macOS `.dylib` equivalents for many Gst modules plus GLib/GObject/GThread.
- **Dependencies:** Mono/.NET runtime support for `dllmap`; presence of mapped native shared libraries in loader path.
- **Integration role:** Enables one managed binding to resolve native libraries cross-platform without code changes.
- **Risks:** No Windows mappings here (assumes default names there); soname/version mismatch across distros can break load; missing modules fail at runtime (late binding failures).
- **Study notes:** Validate this file is copied beside final assembly in all packaging flows; review if .NET Core runtime behavior differs from Mono expectations.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/gstreamer-sharp.metadata`
- **Purpose:** Core binding-generation override file that reshapes Gst GIR-derived API into usable C# surface.
- **Important symbols/config:** 
  - Namespace renames (`GstVideo` -> `Gst.Video`, etc.) and per-namespace native library mapping.
  - Extensive `hidden/opaque/parent/type/name` fixes for structs/boxed/object fields and methods.
  - Large set of `move-node/add-node/remove-node` transformations creating utility classes (`Parse`, `Debug`, `Application`, `Value`, `Tag`, `Util`) and relocating global functions.
  - Manual suppressions for introspection/bindinator failures, name clashes, array/pointer marshalling, deprecated fields, and reserved padding handling.
- **Dependencies:** Strongly coupled to GIR XML shape, metadata processor semantics, and custom C# wrappers in `custom/*.cs`.
- **Integration role:** Primary contract layer between raw C API introspection and stable managed API; determines what is generated vs manually implemented.
- **Risks:** Very high maintenance burden; fragile XPath selectors may silently stop matching after upstream API changes; hidden methods can reduce API completeness; pointer/array type coercions can introduce memory-safety bugs if wrong.
- **Study notes:** Treat as authoritative workaround inventory. For upgrades, diff regenerated API first, then validate each override category: ownership/lifetime, array marshalling, moved globals, hidden deprecated fields, and custom-bound methods.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/meson.build`
- **Purpose:** Meson build script orchestrating generated+custom C# binding compilation, dependency wiring, optional ABI tests, and config file installation.
- **Important symbols/config:** 
  - `raw_api_fname`, `metadata`, `abi_includes` define generator/test inputs.
  - `sources` lists custom C# augmentation files.
  - `shared_library('gstreamer-sharp', gst_generate_files, sources, cs_args ... '-unsafe')`.
  - Declares `gst_sharp_dep` and optional ABI test executables (`gst_sharp_c_abi`, `gst_sharp_cs_abi`) gated by C language availability and `mono` compiler.
  - Copies `gstreamer-sharp.dll.config` via `configure_file`.
- **Dependencies:** `glib_sharp_dep`, `gio_sharp_dep`, `gst_deps`, generated binding sources (`subdir('generated')`), Mono for ABI test path.
- **Integration role:** Main build entry in Meson-based GStreamer tree; ties metadata-driven generation with hand-written glue and optional ABI conformance checks.
- **Risks:** ABI tests run only under specific conditions (`csc.get_id() == 'mono'`), so coverage may be absent on modern .NET compilers; duplicated include entries in `abi_includes` suggest maintenance noise; mismatch risk between Meson and `.csproj` build definitions.
- **Study notes:** Confirm CI actually exercises ABI tests; check whether `gst_generate_files` pipeline explicitly consumes both metadata files and stays deterministic across GStreamer versions.

