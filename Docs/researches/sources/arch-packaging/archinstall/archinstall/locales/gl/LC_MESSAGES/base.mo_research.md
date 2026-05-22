# Research: sources/arch-packaging/archinstall/archinstall/locales/gl/LC_MESSAGES/base.mo

## Purpose
Compiled GNU gettext message catalog (`.mo`) for Archinstall’s Galician (`gl`) locale in the `LC_MESSAGES/base` domain. This is the runtime artifact consumed by gettext at execution time.

## Important Symbols / Config
- Catalog domain/file stem: `base`.
- Locale path contract: `.../locales/gl/LC_MESSAGES/base.mo`.
- File type: GNU message catalog, little endian, revision 0.0, 572 messages (`file` output).
- Size/metadata: 59,176 bytes; mode `-rw-r--r--`; mtime `May 22 11:16:33 2026`.
- SHA-256: `4a2d831d9f46238d50e147d45c1bc2fc751141292f2a2d1c0c1cab6f9202ccbe`.

## Dependencies
- Generated from corresponding PO source: `base.po` (same directory).
- Loaded by Python gettext/localization flow in Archinstall (locale + domain resolution).
- Requires exact directory naming (`gl/LC_MESSAGES`) for lookup.

## Integration Role
Acts as the deployable translation table for CLI/UI strings shown to Galician users during installation flows (disk setup, network, profiles, security options, post-install actions, etc.).

## Risks
- Binary drift risk: if `base.po` changes but `base.mo` is not rebuilt, runtime text diverges from source translation work.
- Encoding/format placeholder mismatches are opaque in binary form and must be caught before compilation.
- Message count (`572`) differs from PO entry count because obsolete/untranslated/fuzzy handling can change compiled output scope.

## Study Notes
- Binary is readable only as metadata without decompilation; provenance is validated via file type, size, hash, and sibling PO context.
- Neighbor context in `LC_MESSAGES` contains only `base.po` + `base.mo`, indicating a clean one-domain locale bundle for `gl`.
