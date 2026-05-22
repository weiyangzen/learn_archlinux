# Research: sources/arch-packaging/aurweb/test/test_l10n.py

## Purpose
Verifies translation plumbing, request language negotiation, raw translator lookup, and tn filter behavior.

## Important Symbols/Config
- `l10n.translator/get_translator_for_request`
- `Request Accept-Language headers`
- `filters.tn`

## Dependencies
- Test functions: 5
- Fixtures: none
- Key imports: aurweb.config, aurweb.filters, aurweb.l10n, aurweb.testing.requests.Request

## Integration Role
- Protects aurweb behavior in the test pyramid at model, utility, script, or route level depending on this module.
- File size profile: 93 lines; confidence anchor is the named tests in this module.

## Risks
- Depends on active translation catalogs and config language defaults.
- Limited negative-case coverage for malformed headers.

## Study Notes
- Confirms fallback behavior through request-bound translation helpers.
- Primary tests: test_translator, test_get_request_language, test_get_raw_translator_for_request, test_get_translator_for_request, test_tn_filter
