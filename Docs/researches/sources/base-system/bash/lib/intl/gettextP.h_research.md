# Research: sources/base-system/bash/lib/intl/gettextP.h
- Purpose: Internal master header for libintl runtime structures, globals, and cross-module function contracts.
- Important symbols/config: structs `loaded_domain`, `binding`, `converted_domain`; globals `_nl_msg_cat_cntr`, `_nl_domain_bindings`, default domain/dir names; internal APIs `_nl_find_domain`, `_nl_load_domain`, `_nl_find_msg`.
- Dependencies: `loadinfo.h`, `gmo.h`, lock abstraction, optional iconv/gconv interfaces, generated public header inclusion strategy.
- Integration role: Defines the shared ABI among implementation files (`dcigettext`, `loadmsgcat`, `bindtextdom`, etc.).
- Risks: Any struct layout or macro-name drift here can break multiple modules simultaneously; conditional renaming for static-link coexistence is delicate.
- Study notes: Critical file for understanding state ownership and symbol namespace remapping (`libintl_*` vs libc symbols).
