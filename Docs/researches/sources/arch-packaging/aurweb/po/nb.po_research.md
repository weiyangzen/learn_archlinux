# Research: sources/arch-packaging/aurweb/po/nb.po

## Purpose
Norwegian Bokmål (`nb`) gettext catalog for `aurweb` UI/server messages. It localizes user-facing strings across account management, package actions, voting/proposals, requests, auth, notifications, and static error pages.

## Important symbols/config
- File type: GNU gettext PO.
- Header config:
  - `Project-Id-Version: aurweb`
  - `Language: nb`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
  - `POT-Creation-Date: 2020-01-31 09:29+0100`
  - `Last-Translator: Alexander F. Rødseth <rodseth@gmail.com>, 2015,2017-2019`
- Structure/volume:
  - ~527 translation entries (including pluralized entries).
  - 5 pluralized msgids (e.g. pending requests, package counts, remaining time).
  - `msgctxt`: none.
  - `msgfmt --statistics`: `449 translated`, `77 untranslated`.

## Dependencies
- Runtime i18n stack: GNU gettext-compatible loader in aurweb.
- Source string producers referenced by `#:` comments include:
  - `lib/pkgbasefuncs.inc.php`, `lib/acctfuncs.inc.php`
  - `html/home.php`, `html/account.php`, `html/addvote.php`
  - template files (`template/account_edit_form.php`, `template/pkg_details.php`, etc.)
  - `scripts/notify.py` (mail/notification text)

## Integration role
`nb.po` is the primary Bokmål locale catalog (generic language code). It is compiled into `.mo` and selected when user/session/system locale resolves to `nb`, providing translated strings across web routes and email-ish notification surfaces.

## Risks
- Coverage gap: 77 untranslated strings leave English fallbacks in UI.
- Governance/newer workflow strings show untranslated pockets (notably Package Maintainer proposal wording and some support/guideline text).
- `PO-Revision-Date` is old (2011) despite later translator activity metadata; automation relying on this field could misread freshness.
- Placeholder-sensitive entries (`%s`, `%d`) require strict format parity during future edits.

## Study notes
- Plural rule is straightforward and aligns with many Germanic languages (`n != 1`).
- High reference density in account/package templates indicates this catalog affects most critical user flows.
- Compared with sibling locales in this group, `nb` is mid-coverage: substantially better than `nb_NO`, behind `nl`.
