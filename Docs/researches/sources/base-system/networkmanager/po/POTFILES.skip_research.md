# Research: sources/base-system/networkmanager/po/POTFILES.skip

Source group: `group-003916-0fd8fecb35a2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/networkmanager/po/ChangeLog`
- **Purpose**: Tombstone file for legacy PO changelog practice; explicitly redirects history lookup to git and release notes.
- **Important symbols/configuration**: No build symbols. Contains 3 canonical references:
  - last maintained `po/ChangeLog` snapshot
  - `po` git log
  - top-level `NEWS` for notable release changes
- **Dependencies**: Human/documentation dependency on upstream cgit URLs.
- **Integration role**: Prevents consumers from expecting in-file incremental changelog updates; establishes source-of-truth locations.
- **Risks**: Linked URLs may drift or become unavailable; automation that expects local changelog entries will fail.
- **Study notes**: For chronology, use git history; for user-facing deltas, use `NEWS`, not this file.

### `sources/base-system/networkmanager/po/LINGUAS`
- **Purpose**: Declares enabled translation locales for gettext PO processing.
- **Important symbols/configuration**: Alphabetically sorted locale codes (with variants like `be@latin`, `sr@latin`, `pt_BR`, `zh_*`).
- **Dependencies**: Consumed by gettext tooling during catalog update/build/install.
- **Integration role**: Controls which language catalogs are included in translation workflow and distribution artifacts.
- **Risks**:  
  - Missing locale here means existing `.po` may be ignored.  
  - Sort/order drift can create review noise and merge conflicts.
- **Study notes**: Treat this as allowlist; adding a translation requires both locale presence and corresponding PO maintenance.

### `sources/base-system/networkmanager/po/Makevars`
- **Purpose**: Central gettext behavior configuration for the `po/` subtree.
- **Important symbols/configuration**:
  - `DOMAIN=$(PACKAGE)`, `subdir=po`, `top_builddir=..`
  - `XGETTEXT_OPTIONS` includes UTF-8 and keyword extractors: `_`, `N_`, `C_`, `NC_`, `g_dngettext`
  - `COPYRIGHT_HOLDER=The NetworkManager Authors.`
  - `PACKAGE_GNU=no`
  - `MSGID_BUGS_ADDRESS` points to GitLab issues
  - `USE_MSGCTXT=yes`
  - `PO_DEPENDS_ON_POT=no`, `DIST_DEPENDS_ON_UPDATE_PO=no`
- **Dependencies**: GNU gettext toolchain (`xgettext`, `msgmerge`, `msginit`) and project build metadata (`PACKAGE`).
- **Integration role**: Defines extraction semantics and update policy, especially context-aware strings and non-regeneration defaults.
- **Risks**:
  - Wrong keyword/context config causes missing or incorrect msgids.
  - `PO_DEPENDS_ON_POT=no` can let catalogs go stale if update workflow is not enforced elsewhere.
- **Study notes**: `USE_MSGCTXT=yes` + contextual keywords is a critical detail for avoiding ambiguous translations.

### `sources/base-system/networkmanager/po/POTFILES.in`
- **Purpose**: Authoritative include list of source files scanned for translatable strings.
- **Important symbols/configuration**: Large, alphabetically maintained path list spanning policy files, daemon/core, libnm layers, `nmcli`, `nmtui`, crypto/logging/helper modules.
- **Dependencies**: Used by gettext extraction (`xgettext`/`intltool` flow via build system).
- **Integration role**: Defines i18n coverage boundary; only listed files contribute msgids to the POT.
- **Risks**:
  - New source files with UI/CLI strings can be missed if not added.
  - Sorting/duplication errors can complicate maintenance.
  - Header/template entries (`*.h`, `*.h.in`) require careful macro usage for extraction correctness.
- **Study notes**: Coverage is intentionally broad across daemon, client library, CLI, and TUI, indicating unified translation domain rather than per-component catalogs.

### `sources/base-system/networkmanager/po/POTFILES.skip`
- **Purpose**: Explicit exclusion list for paths/files not to scan for translatable strings.
- **Important symbols/configuration**: Excludes service unit templates, contrib helpers, vendor/shared imported code paths, and specific plugin utility sources.
- **Dependencies**: Interpreted alongside `POTFILES.in` by potfile validation/extraction tooling.
- **Integration role**: Prevents noisy or inappropriate string harvesting from non-user-facing or externally managed files.
- **Risks**:
  - Over-skipping can hide legitimate user-visible strings.
  - Under-skipping may import unwanted strings from generated/system integration files.
- **Study notes**: Skip list suggests deliberate boundary between user-facing NM UI/CLI text and system/service plumbing text.

### `sources/base-system/networkmanager/po/meson.build`
- **Purpose**: Meson entry for i18n setup and potfile consistency testing.
- **Important symbols/configuration**:
  - `i18n.gettext(nm_name, preset: 'glib')`
  - test target `check-potfile-list` invoking `src/tests/check-potfile-list.py`
- **Dependencies**: Meson `i18n` module and repository test script.
- **Integration role**: Hooks gettext generation into build system and enforces potfile list hygiene in test phase.
- **Risks**:
  - If `check-potfile-list.py` lags project conventions, false positives/negatives can occur.
  - Build/test portability depends on script availability at expected path.
- **Study notes**: Presence of a dedicated potfile-list test indicates translation-file curation is treated as a CI-validated invariant.

