# Research: sources/base-system/bash/lib/intl/loadinfo.h
- Purpose: Declares locale/candidate-file lookup APIs and shared constants for catalog discovery pipeline.
- Important symbols/config: `PATH_SEPARATOR`, XPG mask bits (`XPG_*`), `struct loaded_l10nfile`, prototypes `_nl_make_l10nflist`, `_nl_expand_alias`, `_nl_explode_name`, `_nl_normalize_codeset`.
- Dependencies: Used by `explodename.c`, `l10nflist.c`, `finddomain.c`, and internals via `gettextP.h`.
- Integration role: Contract layer between locale parsing, alias expansion, and domain search graph construction.
- Risks: Data-structure expectations (successor list, filename ownership) must stay synchronized with implementation files.
- Study notes: Comments clearly describe ownership/lifetime expectations for normalized codeset and alias pointers.
