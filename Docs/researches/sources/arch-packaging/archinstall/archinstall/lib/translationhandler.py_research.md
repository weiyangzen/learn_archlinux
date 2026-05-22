# Research: sources/arch-packaging/archinstall/archinstall/lib/translationhandler.py

- Purpose: Internationalization manager for language discovery, translation activation, translation coverage metadata, and console-font handling in ISO runtime.
- Important symbols/config: `Language` dataclass, `TranslationHandler` (`activate`, `apply_console_font`, `save_console_font`, `restore_console_font`, language lookup helpers), deferred translation mechanism `tr()` via `_DeferredTranslation` and `builtins._` swap.
- Dependencies: gettext catalogs under `archinstall/locales`, `languages.json`, command runner (`setfont`), ISO-detection utility.
- Integration role: Provides translatable strings across UI modules and controls terminal font compatibility for non-Latin languages during live install.
- Risks: Font operations depend on ISO/runtime tools; direct access to gettext internal catalog (`_catalog`) is fragile against upstream changes.
- Study notes: The deferred translation pattern avoids early-binding translation before active language is set.
