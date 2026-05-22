# Research: sources/base-system/acl/po/sv.po

## Purpose
Swedish (`sv`) translation catalog for ACL package messages.

## Important Symbols / Config
- File type/encoding: `text/x-po; charset=iso-8859-1` (latin1).
- Header: `Project-Id-Version: acl 2.2.37`, `POT-Creation-Date: 2021-03-02`, `PO-Revision-Date: 2006-05-23`.
- `#, fuzzy` markers present in 3 entries.

## Dependencies
- Gettext runtime and ACL msgid extraction pipeline.
- Terminal/rendering path must correctly interpret latin1 or perform safe recoding.

## Integration Role
Maintains Swedish localization but in legacy encoding format unlike other UTF-8 locale files.

## Risks
- Legacy `iso-8859-1` plus modern UTF-8-first tooling can produce mojibake if conversion is mishandled.
- Fuzzy entries indicate unresolved translation uncertainty.
- Very old revision date strongly suggests stale terminology/options.

## Study Notes
This file should be prioritized for UTF-8 normalization and fuzzy cleanup. Current displayed replacement glyphs during UTF-8 reads are a practical warning sign for integration pipelines.
