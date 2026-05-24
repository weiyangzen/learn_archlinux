# Research: sources/multimedia/gstreamer/subprojects/gst-docs/markdown/deploying/multiplatform-using-cerbero.md

Source group: `group-023938-2f05044a838c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-docs/markdown/deploying/index.md`

- **Purpose**
  - Top-level deployment decision guide for shipping GStreamer apps.
  - Frames two decision axes: packaging model (multi-platform vs per-platform) and runtime model (shared vs private, dynamic vs static).

- **Important symbols / configuration**
  - References **Cerbero** as GStreamer’s cross-platform build/packaging system.
  - Describes shared install discovery via environment variables (without naming exact vars here).
  - Links downstream docs: `deploying/mac-osx.md`, `deploying/windows.md`, `deploying/multiplatform-using-cerbero.md`.

- **Dependencies and integration role**
  - Serves as a navigation hub and conceptual prerequisite for platform-specific deployment docs.
  - Integrates licensing/deployment concerns at a policy level (especially static-link redistribution obligations).

- **Risks / caveats**
  - Shared deployment risks runtime breakage from external tampering/corruption.
  - Private deployment increases disk footprint across multiple apps.
  - Static linking adds license-compliance burden for relinking support.

- **Study notes**
  - Treat this file as the architecture decision record for deployment strategy.
  - Use it first to choose packaging and linking model before implementing installer logic.

---

## `sources/multimedia/gstreamer/subprojects/gst-docs/markdown/deploying/mac-osx.md`

- **Purpose**
  - macOS-focused deployment playbook for shared install, private framework bundling, minimal/manual selection, and package-based selection.
  - Includes detailed relocation guidance for bundled/private GStreamer frameworks.

- **Important symbols / configuration**
  - Installer flow examples: `hdiutil`, `installer -pkg`, `msi`-equivalent mac package steps.
  - Private bundle location: `MyApp.app/Contents/Frameworks/GStreamer.framework`.
  - Binary inspection/edit tools: `otool`, `install_name_tool`.
  - Cerbero relocation helper: `cerbero/tools/osxrelocator.py` with `(directory, old_prefix, new_prefix, -r)`.
  - Critical runtime env vars after relocation:
    - `GST_PLUGIN_SYSTEM_PATH`
    - `GST_PLUGIN_SCANNER`
    - `GTK_PATH`
    - `GIO_EXTRA_MODULES`
  - Linker path tokens discussed: `@executable_path`, `@loader_path`, `@rpath`.

- **Dependencies and integration role**
  - Depends conceptually on `deploying/index.md`.
  - Pulls in Apple bundle/linker conventions and Cerbero relocation tooling.
  - Connects packaging choice to concrete app-bundle layout and runtime plugin discovery.

- **Risks / caveats**
  - Marked outdated areas: explicit `FIXME` says PackageMaker is dead.
  - Many examples use old versioned paths (`0.10`, `1.8.1`), so commands may be historical.
  - Manual file picking is fragile due to plugin-based runtime loading.
  - Incorrect relocation or env vars causes runtime loader/plugin failures.

- **Study notes**
  - Most operationally critical part is relocation mechanics and env var setup.
  - Validate modern macOS packaging alternatives before adopting the PackageMaker workflow.
  - Keep license/patent-sensitive package selections in mind (`-gpl`, `-restricted` sets).

---

## `sources/multimedia/gstreamer/subprojects/gst-docs/markdown/deploying/multiplatform-using-cerbero.md`

- **Purpose**
  - End-to-end guide for using Cerbero to build and package an app plus GStreamer dependencies across platforms.

- **Important symbols / configuration**
  - Main CLI workflow:
    - `./cerbero-uninstalled add-recipe my-app 1.0`
    - `./cerbero-uninstalled build my-app`
    - `./cerbero-uninstalled add-package my-app 1.0`
    - `./cerbero-uninstalled package your-package`
  - Recipe metadata model: `name`, `version`, `licenses`, `deps`, `platform_deps`, `remotes`, `commit`, `config_sh`, `configure_options`, `btype`, `stype`, `files_*`, `platform_files_*`.
  - Package metadata model: `name`, `version`, `license`, `uuid`, `deps`, `sys_deps`, `files`, `files_devel`, `platform_files`, `platform_files_devel`.
  - Explicit rule: at least one `files*` category must be set (recipe/package).
  - Strategy split:
    - **Private GStreamer**: include files directly; use different prefix.
    - **Shared GStreamer**: depend via `deps`; match GStreamer `prefix` and `packages_prefix`.

- **Dependencies and integration role**
  - Integrates with Cerbero internals (`recipes/`, `packages/`, enums/build types).
  - Bridges build-time dependency graph and distributable artifacts.
  - Defines how custom app artifacts fit into GStreamer’s existing packaging ecosystem.

- **Risks / caveats**
  - Missing category mapping in `files` leads to incomplete runtime artifacts.
  - Prefix misconfiguration can create file conflicts (private mode) or broken shared integration.
  - Dependency omissions may package successfully but fail at runtime.
  - Doc contains a likely typo/inconsistency (“build Snappy” in a generic section).

- **Study notes**
  - This is the core operational doc if choosing cross-platform automation.
  - Build confidence by diffing against existing `cerbero/recipes` and `cerbero/packages` examples.
  - Treat dependency and file-category declarations as the highest-risk correctness area.

---

## `sources/multimedia/gstreamer/subprojects/gst-docs/markdown/deploying/windows.md`

- **Purpose**
  - Windows-specific deployment options for GStreamer: shared installer chaining, private install dir, manual DLL curation, and Merge Module composition.

- **Important symbols / configuration**
  - Installer command examples:
    - `msiexec /i gstreamer-1.0-x86-1.8.1.msi`
    - `msiexec /passive INSTALLDIR=C:\Desired\Folder /i ...`
  - Merge Module approach targeted at Visual Studio (Professional-era deployment projects) and WiX.
  - Package matrix mirrors macOS doc (core/codecs/net/playback/etc, dependencies, licenses).

- **Dependencies and integration role**
  - Depends on `deploying/index.md` for strategy context.
  - Integrates with Windows Installer tooling (`msiexec`) and MSI merge-module-based installers.
  - Serves as platform implementation counterpart to Cerbero/private/shared policy decisions.

- **Risks / caveats**
  - Version/tooling references are old (`1.8.1`, VS 2010-era link), likely historical.
  - Manual DLL picking is high-risk for plugin-based workloads.
  - Merge module dependency omissions can pass install-time checks but fail at app startup.

- **Study notes**
  - For practical reliability, dependency-complete module inclusion is the key point.
  - Shared vs private on Windows mainly shifts maintenance/isolation tradeoffs rather than mechanism complexity.
  - Re-validate modern installer ecosystem assumptions before direct adoption.

