# Research: sources/arch-packaging/archinstall/archinstall/lib/plugins.py

- Purpose: Plugin discovery/loading and runtime registry for extending installer behavior.
- Important symbols/config: global `plugins` dict; entry-point auto-loading via `metadata.entry_points().select(group='archinstall.plugin')`; decorator hook `plugin()`; dynamic loaders `_localize_path`, `_import_via_path`, `load_plugin()` with optional URL source.
- Dependencies: Python import machinery, entry points metadata, urllib, logging, version checks.
- Integration role: Installer/menu modules call plugin hooks (`on_install`, `on_mirrors`, `on_user_create`, etc.) to override or augment default behavior.
- Risks: Remote plugin loading executes arbitrary Python from URL/local path. Version compatibility check relies on plugin-defined `__archinstall__version__` and loose float comparison semantics.
- Study notes: High-extensibility/high-risk boundary; primary place for sandboxing and trust policy discussions.
