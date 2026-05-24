# Research: sources/desktop/glib/po/uk.po

Source group: `group-009994-5d8d679549ff`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/glib/po/uk.po`

**Purpose**
- Ukrainian gettext catalog for GLib/GIO/GI runtime and CLI messages.
- Localizes errors, warnings, usage/help text, and date/time/unit display strings across many GLib subcomponents.

**Important Symbols / Configuration**
- PO header metadata is current (`POT-Creation-Date: 2026-02-27`, `PO-Revision-Date: 2026-02-28`, language `uk`).
- `Plural-Forms` is explicitly defined for Ukrainian (`nplurals=3`), critical for correct plural rendering.
- Extensive use of `#, c-format` entries: placeholder fidelity (`%s`, `%d`, `%u`, etc.) is mandatory.
- Uses `msgctxt` for disambiguation (notably `GDateTime`, month/weekday forms, `format-size`), enabling grammatically correct Ukrainian forms.
- Contains active + obsolete (`#~`) historical translations at the end.

**Dependencies**
- Gettext toolchain and PO/MO workflow (`xgettext`, `msgmerge`, `msgfmt`) for compile-time validation and runtime loading.
- Upstream source references span `gio/`, `glib/`, and `girepository/`; msgids are coupled to those code paths.
- Locale behavior depends on runtime locale selection (`uk`) and GLib i18n initialization.

**Integration Role**
- Acts as the Ukrainian localization layer for:
  - Core GLib runtime diagnostics.
  - GIO tooling (`gio`, `gsettings`, `gdbus`, `gresource`, schema/resource compilers).
  - Networking, filesystem, D-Bus, regex, spawn/process, URI, encoding, and unit-formatting messages.
- User-facing quality in Ukrainian environments is directly determined by this file’s correctness.

**Risks**
- Format-string mismatch risk in `c-format` entries can cause runtime formatting errors.
- High churn/coverage breadth increases drift risk when upstream msgids change.
- A few strings appear translation-suspicious (example: stray `L` in `Повідомлення %sL:`), worth targeted QA.
- Some terminology consistency issues may exist across very old vs. current entries (including obsolete block).

**Study Notes**
- Prioritize automated checks: `msgfmt --check --check-format` and plural-form validation.
- Review high-risk domains first: D-Bus serialization/auth, socket/network errors, CLI usage/help blocks.
- Compare suspicious entries against neighboring locales or upstream English msgids before editing.
- Keep an eye on grammatical-context strings (`msgctxt` month/day/unit forms), as they are linguistically sensitive and easy to regress.

