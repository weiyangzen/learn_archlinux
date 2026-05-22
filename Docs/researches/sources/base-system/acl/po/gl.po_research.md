# Research: sources/base-system/acl/po/gl.po

## Purpose
Galician (`gl`) translation catalog for ACL command-line and library messages.

## Important Symbols / Config
- Header: `Project-Id-Version: acl-2.2.43.1`, `POT-Creation-Date: 2021-03-02`, `PO-Revision-Date: 2007-03-16`, `charset=utf-8`.
- Includes translations for `chacl`, `setfacl`, `getfacl`, `do_set` diagnostics/options.
- `#, fuzzy` markers appear in 3 entries.

## Dependencies
- Linked to gettext-extracted msgids from ACL source tree.

## Integration Role
Provides Galician localization coverage where otherwise only English diagnostics would be available.

## Risks
- Fuzzy entries and old revision timestamp indicate potential semantic drift.
- Similar to `es.po`, fuzzy `Cannot change mode` mapping suggests likely inherited mistranslation.

## Study Notes
This file appears historically derived from the same translator/version era as `es.po`; coordinated maintenance of both locales would be efficient.
