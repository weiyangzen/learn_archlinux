# Research: sources/base-system/acl/po/es.po

## Purpose
Spanish (`es`) gettext catalog for ACL libraries/tools command help and diagnostic output.

## Important Symbols / Config
- Header: `Project-Id-Version: acl-2.2.43.1`, `POT-Creation-Date: 2021-03-02`, `PO-Revision-Date: 2007-03-16`, `charset=utf-8`.
- Includes complete option/help blocks for `setfacl` and `getfacl`.
- `#, fuzzy` markers present (3 entries), including option/help segments.

## Dependencies
- Depends on stable msgid keys from ACL C sources and gettext compilation.

## Integration Role
Enables Spanish-language operational feedback for ACL manipulation utilities.

## Risks
- Fuzzy entries may ship semantically incorrect or outdated strings.
- One visible mismatch: `Cannot change mode` is mapped to owner/group-change text in a fuzzy block, indicating correctness risk.
- Old PO revision date increases drift probability.

## Study Notes
Useful signal file for localization QA: fuzzy markers and stale revision imply this locale should be prioritized for refresh during ACL version upgrades.
