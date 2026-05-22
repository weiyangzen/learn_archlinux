# Research: sources/arch-packaging/archinstall/archinstall/locales/ur/LC_MESSAGES/base.mo

## Purpose
Compiled GNU gettext catalog for Urdu (`ur`) localization in `archinstall`. This binary is the runtime artifact consumed by gettext at execution time for translated UI/CLI strings.

## Metadata / Provenance
- Path: `sources/arch-packaging/archinstall/archinstall/locales/ur/LC_MESSAGES/base.mo`
- Size: `49,795` bytes
- File type: `GNU message catalog (little endian), revision 0.0`
- Catalog hint from `file`: `477 messages`
- Permissions: `-rw-r--r--`
- Mtime: `2026-05-22 11:16:33`
- Surrounding context: sibling source catalog `base.po` exists in the same locale directory and is larger (`59,045` bytes), indicating active source translations are maintained in `.po` and compiled into this `.mo`.

## Important Symbols / Config
- Binary gettext lookup table keyed by original English `msgid` strings.
- Locale placement follows gettext convention: `locales/ur/LC_MESSAGES/base.mo`.
- Domain appears to be `base` (from filename and directory semantics).

## Dependencies
- GNU gettext-compatible loader in Python/runtime environment.
- `archinstall` i18n path resolution logic for locale discovery.
- UTF-8 capable terminal font/rendering for Urdu script visibility.

## Integration Role
Acts as the deployed translation payload for Urdu during installation workflow prompts, validation messages, partitioning/network/profile menus, and post-install guidance.

## Risks
- Potential drift vs `base.po` when source translations change but `.mo` is not regenerated.
- Placeholder mismatch risk (`{}` / `{name}` tokens) cannot be safely audited from binary alone.
- Incomplete coverage if message count in runtime template grows faster than compiled catalog updates.

## Study Notes
- Treat this file as build output; edits should happen in `base.po` then recompiled with gettext tooling (`msgfmt`).
- For review tasks, combine this binary provenance with `.po` semantic checks (fuzzy flags, formatting placeholders, untranslated entries).
