# Research: sources/desktop/flatpak/po/tr.po

Source group: `group-009700-7179e701b54d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: [sources/desktop/flatpak/po/tr.po](/home/sansha/Github/learn_archlinux/sources/desktop/flatpak/po/tr.po)

**Purpose**
- Turkish gettext catalog for Flatpak, translating CLI help text, runtime errors/warnings, policy prompts, and portal/authentication messaging.
- Covers a very broad surface: `app/*` command handlers, `common/*` runtime/library diagnostics, `portal/*`, `oci-authenticator/*`, and `system-helper/*.policy.in`.

**Important symbols / configuration**
- PO header metadata defines translation behavior and lifecycle:
  - `Project-Id-Version: Flatpak master`
  - `POT-Creation-Date: 2026-04-29`
  - `PO-Revision-Date: 2026-04-18`
  - `Language: tr`
  - `Plural-Forms: nplurals=1; plural=0;` (Turkish single plural form)
- `msgid`/`msgstr` pairs preserve source identifiers and translated output.
- `#, c-format` entries are format-sensitive (`%s`, `%d`, `%u`, positional `%1$s`), requiring exact placeholder compatibility.
- Source references (`#: app/flatpak-builtins-*.c:...`) map each string to implementation locations.

**Dependencies**
- GNU gettext toolchain (`xgettext/msgmerge/msgfmt`) and Flatpak i18n build pipeline.
- Tight coupling to C source strings in Flatpak command modules and shared libraries.
- Runtime dependency on locale resolution (`tr`) so translated messages appear in CLI/system dialogs.

**Integration role**
- User-facing language layer for nearly all operational flows:
  - install/update/uninstall/search/list/info
  - repo/remote management
  - build/export/sign/import
  - permission/portal/authentication/polkit flows
- Also localizes safety/security-critical prompts (authentication required, parental-controls override, policy actions), affecting user decisions.

**Risks**
- Placeholder mismatch risk in `c-format` strings can cause runtime formatting errors or malformed output.
- Semantic drift risk due to scale and churn: `PO-Revision-Date` predates `POT-Creation-Date`, so newly extracted strings may be untranslated or outdated.
- Terminology consistency risk across repeated technical terms (`runtime`, `ref`, `commit`, `branch`, `remote`, `summary`, `sideload`), which can impact usability.
- Translator comments indicating uncertainty/fuzzy wording suggest pockets needing review.

**Study notes**
- Prioritize automated checks: `msgfmt --check-format` and placeholder audits on `%`-heavy entries.
- Review consistency of core glossary (especially security/policy prompts and repo/OCI terminology).
- Validate high-impact interactive prompts (install/remove/auth/update confirmations) for clarity and irreversibility cues.
- Reconcile catalog freshness against latest POT extraction before downstream release packaging.

