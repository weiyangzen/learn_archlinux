# Research: sources/security/gnutls/po/POTFILES.in

Source group: `group-026688-70f02ff78d5a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/security/gnutls/po/.gitignore`

- **Purpose:** Defines which files in the `po/` (translations) directory are generated and should not be tracked, while explicitly keeping `POTFILES.in` tracked.
- **Important symbols/configuration:**  
  - `*` ignores everything in this directory by default.  
  - `!POTFILES.in` is an exception that re-includes the translation source manifest.  
  - Named ignored files like `remove-potcdate.sed`, `insert-header.sed`, `Rules-quot`, `Makefile.in.in`, etc. are typical gettext/autotools-generated helper/build files.
- **Dependencies:** Implies use of gettext/autotools localization tooling that generates `.sed`, `.sin`, header templates, and makefile fragments.
- **Integration role:** Keeps VCS clean in a generated-artifact-heavy directory and enforces that only the source-of-truth input list (`POTFILES.in`) is maintained manually.
- **Risks:**  
  - Broad `*` rule can hide accidentally created important files unless explicitly unignored.  
  - Contributors unfamiliar with this pattern may think files are missing from repo when they are expected to be generated.
- **Study notes:** This is a “deny-all + allowlist” pattern. When adding new hand-maintained files under `po/`, they must be added as `!filename` exceptions.

## FILE: `sources/security/gnutls/po/POTFILES.in`

- **Purpose:** Lists source files that `xgettext` scans to extract translatable strings into POT/PO catalogs.
- **Important symbols/configuration:**  
  - Paths include `lib/` core TLS sources (`alert.c`, `cert-cred.c`, `errors.c`) and `lib/x509/` OCSP/output code.  
  - Includes `libdane/` files (`dane.c`, `errors.c`), indicating DANE-related user-facing messages are localized too.
- **Dependencies:** Depends on gettext extraction workflow and path stability; each listed file must exist and contain translatable strings/macros.
- **Integration role:** Connects runtime/user-visible diagnostics from security subsystems (TLS alerts, certificate handling, OCSP, DANE) into the i18n pipeline.
- **Risks:**  
  - Missing files here means untranslated strings never enter catalogs.  
  - Stale paths break extraction or silently reduce coverage depending on tooling strictness.  
  - Over-inclusion can add low-value/internal strings and increase translator burden.
- **Study notes:** Keep this list synchronized with code moves and newly added user-facing error/output paths, especially in `errors.c`-style modules where message churn is common.

