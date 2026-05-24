# Research: sources/desktop/flatpak/po/eo.po

Source group: `group-009680-d91efea5f20c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/flatpak/po/eo.po`

### Purpose
Esperanto (`eo`) GNU gettext catalog for Flatpak UI/CLI text. It localizes user-facing strings across commands, errors, prompts, policy dialogs, and portal/system-helper messaging.

### Important symbols and configuration
- PO header metadata:
  - `Project-Id-Version: flatpak master`
  - `POT-Creation-Date: 2026-04-29`
  - `PO-Revision-Date: 2026-03-20`
  - `Language: eo`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
  - `X-Generator: Gtranslator 49.0`
- Uses standard gettext keys:
  - `msgid` (source English)
  - `msgstr` (Esperanto translation)
  - source refs like `#: app/flatpak-builtins-*.c:line`
  - format flags (`#, c-format`) for `%s/%d/%u`-style substitution safety.
- Covers command metavars and syntax tokens (`ARCH`, `FILE`, `OLDID=NEWID`, etc.), plus long operational/security text from `system-helper/org.freedesktop.Flatpak.policy.in`.

### Dependencies
- Gettext toolchain (`xgettext`/`msgmerge`/`msgfmt`) and Flatpak i18n build flow.
- Directly coupled to msgids emitted by many Flatpak components:
  - CLI builtins (`app/flatpak-builtins-*`)
  - transaction/runtime internals (`common/*`)
  - portal/authenticator code (`portal/*`, `oci-authenticator/*`)
  - policy templates (`system-helper/*.policy.in`).

### Integration role
This file is compiled into locale binaries (MO) and loaded when Flatpak runs under Esperanto locale. It affects:
- CLI UX and diagnostics
- install/update/uninstall prompts
- sandbox/runtime/security error messaging
- policy/authentication interaction text.

### Risks
- **Staleness risk:** `PO-Revision-Date` predates `POT-Creation-Date`, suggesting catalog lag after template updates.
- **Format/placeholder risk:** many `c-format` entries; any mismatch in `%` placeholders can break runtime output.
- **Terminology drift risk:** some translations appear inconsistent or semantically off for technical terms and option syntax.
- **Syntax-token risk:** translated command syntax/metavar tokens may confuse users if docs/help expect canonical English tokens.
- **Coverage risk:** fuzzy/empty translations are visible in snippet (for example some `msgid` blocks with `#, fuzzy` or blank `msgstr`), potentially causing mixed-language output.

### Study notes
- Prioritize validation with `msgfmt --check --verbose eo.po`.
- Audit high-impact domains first:
  - install/update/remove flows
  - security/policy/auth prompts
  - argument/usage/help syntax.
- Review all `#, fuzzy`, empty `msgstr`, and `c-format` entries.
- Compare technical token consistency (`REF`, `BRANCH`, `KEY=VALUE`, etc.) against Flatpak docs and actual CLI behavior.

