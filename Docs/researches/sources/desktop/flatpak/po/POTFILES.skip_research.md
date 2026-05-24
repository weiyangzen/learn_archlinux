# Research: sources/desktop/flatpak/po/POTFILES.skip

Source group: `group-009675-211ffaf631da`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/flatpak/po/LINGUAS`
- **Purpose:** Declares which locale catalogs are part of the Flatpak gettext build for this `po/` domain.
- **Important symbols/config:** One locale code per line; includes broad coverage (European, Asian, and two Chinese variants: `zh_CN`, `zh_TW`).
- **Dependencies:** Consumed by gettext/autotools i18n targets (`make update-po`, install/dist packaging).
- **Integration role:** Governs which `.po` files are expected/processed during translation merge/compile.
- **Risks:** Missing locale here means an existing `.po` won’t be shipped/updated; wrong code breaks locale mapping.
- **Study notes:** Keep synchronized with actual `.po` files in `po/` and release expectations.

### `sources/desktop/flatpak/po/Makevars`
- **Purpose:** Central gettext behavior config for Flatpak’s translation extraction/merge flow.
- **Important symbols/config:**  
  - `DOMAIN=$(PACKAGE)` binds message domain to package name.  
  - `XGETTEXT_OPTIONS` includes context/plural keywords (`C_`, `NC_`, `g_dngettext`) and UTF-8 extraction.  
  - `USE_MSGCTXT=yes` enables msgctxt-aware catalogs.  
  - `MSGID_BUGS_ADDRESS` points translators to Flatpak GitHub issues.  
  - `PO_DEPENDS_ON_POT=no`, `DIST_DEPENDS_ON_UPDATE_PO=no` avoid forced regen on normal/dist builds.
- **Dependencies:** GNU gettext toolchain (`xgettext`, `msgmerge`, `msginit`), automake/autotools conventions.
- **Integration role:** Defines how source strings become POT/PO updates and how translator metadata is stamped.
- **Risks:** Keyword drift vs actual source macros can silently miss strings; `*_DEPENDS_* = no` can allow stale catalogs if update workflow is not enforced elsewhere.
- **Study notes:** Verify extraction keywords against current code macros when adding new translatable APIs.

### `sources/desktop/flatpak/po/POTFILES.in`
- **Purpose:** Authoritative list of translatable source files for POT generation.
- **Important symbols/config:** Sorted file list spanning CLI commands (`app/*`), core libs (`common/*`), portal/authenticator, and policy template.
- **Dependencies:** Read by gettext extraction scripts during POT generation.
- **Integration role:** Defines translation surface area; directly controls which user-facing strings enter catalogs.
- **Risks:** New source files with UI/CLI strings can be missed if not added; incorrect entries can cause extraction failures or noise.
- **Study notes:** Sorting requirement is explicit; this list reflects that localization includes operational/security messaging (not just UI text).

### `sources/desktop/flatpak/po/POTFILES.skip`
- **Purpose:** Explicit exclusion list for files that should not be translated.
- **Important symbols/config:** Mostly headers/internal parser/private files (`*.h`, internal C helper).
- **Dependencies:** Used alongside `POTFILES.in` by gettext tooling.
- **Integration role:** Prevents non-user-facing/internal strings from polluting translator workload.
- **Risks:** Over-skipping can hide legitimate user-visible strings; under-skipping increases low-value translation churn.
- **Study notes:** Keep alphabetized and revisit when excluded files gain user-facing diagnostics.

### `sources/desktop/flatpak/po/bg.po`
- **Purpose:** Bulgarian localization catalog for Flatpak’s message domain.
- **Important symbols/config:**  
  - Header metadata includes `Language: bg`, plural rule `nplurals=2; plural=(n != 1)`.  
  - `POT-Creation-Date: 2026-04-29` vs `PO-Revision-Date: 2025-02-17` indicates template is newer than translation revision.  
  - Contains many `#, fuzzy` entries and some empty `msgstr`, signaling incomplete/stale updates.
- **Dependencies:** Generated/merged via gettext (`msgmerge`) from POT derived from `POTFILES.in`; consumed at runtime by libc/gettext for `bg` locale.
- **Integration role:** Localizes CLI help, errors, warnings, security/auth prompts, and policy-related user text across Flatpak subsystems.
- **Risks:**  
  - Fuzzy/untranslated entries may fall back to English or produce inconsistent UX.  
  - Placeholder-heavy strings (`%s`, `%d`, format tokens) are high-risk for translation mistakes causing confusing output or runtime format issues.  
  - Security- and policy-related prompts require precise wording; mistranslation can affect user decisions.
- **Study notes:** Prioritize clearing fuzzy entries and validating format-placeholder parity; pay extra attention to authentication/policy and transaction-flow messages.

