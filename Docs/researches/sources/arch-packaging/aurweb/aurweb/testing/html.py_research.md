# Research: sources/arch-packaging/aurweb/aurweb/testing/html.py

## Purpose
Offers compact HTML parsing helpers for tests to extract common message lists (errors/successes) from rendered pages.

## Important Symbols / Config
- Module-level `parser = etree.HTMLParser()`.
- `parse_root(html)`: parses string into lxml tree.
- `get_errors(content)`: XPath `//ul[@class="errorlist"]/li`.
- `get_successes(content)`: XPath `//ul[@class="success"]/li`.

## Dependencies
- `lxml.etree`.
- `io.StringIO` for string-backed parse input.

## Integration Role
Centralizes HTML assertion logic in test suite so UI feedback checks stay short and consistent across endpoint/template tests.

## Risks
- XPath selectors are tightly coupled to CSS class names; template class changes break tests.
- Returns raw lxml elements, requiring caller-side text extraction/normalization.

## Study Notes
- Shared parser object is efficient for repeated use.
- Good candidate for extension if new flash-message patterns are introduced.
