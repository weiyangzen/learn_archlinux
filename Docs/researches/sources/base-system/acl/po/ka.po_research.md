# Research: sources/base-system/acl/po/ka.po

## Purpose
Georgian (`ka`) localization for ACL tooling and library messages.

## Important Symbols / Config
- Header: `Project-Id-Version: acl 2.3.1`, `POT-Creation-Date: 2022-09-24`, `PO-Revision-Date: 2022-09-24`, `charset=UTF-8`, `X-Generator: Poedit 3.1.1`.
- No fuzzy markers detected.
- Broad translation coverage for option help and runtime errors.

## Dependencies
- Uses gettext msgid map from ACL codebase (`libacl`, `tools`).

## Integration Role
Modern locale file likely aligned with newer upstream message templates; improves accessibility for Georgian-speaking operators.

## Risks
- At least one untranslated/inherited English string remains (`cannot get access ACL on '%s'`), indicating partial localization.
- Formatting density in long translated lines could affect terminal wrapping.

## Study Notes
Fresh metadata and no fuzzy flags suggest active maintenance; targeted pass for residual English msgstr entries would close quality gaps.
