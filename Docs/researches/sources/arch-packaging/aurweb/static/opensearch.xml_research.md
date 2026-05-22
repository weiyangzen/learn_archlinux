# Research: `sources/arch-packaging/aurweb/static/opensearch.xml`

## Purpose
Defines an OpenSearch Description (v1.1 XML) for AUR package search so browsers/search clients can install a custom search provider for AUR keyword queries.

## Important Symbols / Config
- Root: `<OpenSearchDescription xmlns="http://a9.com/-/spec/opensearch/1.1/">`
- Search labels:
  - `<ShortName>`: `AUR Packages`
  - `<LongName>`: `Arch Linux User Repository (AUR) Package Search`
  - `<Description>`: keyword search over package names/descriptions.
- UX metadata:
  - `<Tags>`: `linux archlinux aur package software`
  - `<Image ...>` favicon URL: `https://aur.archlinux.org/static/images/favicon.ico`
  - `<Language>`: `en-us`
- Encoding declarations:
  - `<InputEncoding>`: `UTF-8`
  - `<OutputEncoding>`: `UTF-8`
- Query and endpoint templates:
  - Example query: `<Query role="example" searchTerms="autojump"/>`
  - HTML search URL template: `https://aur.archlinux.org/packages?K={searchTerms}`
  - Self-description URL template: `https://archlinux.org/static/opensearch.xml`

## Dependencies
- OpenSearch 1.1 schema expectations by browsers/clients.
- AUR web route `/packages?K=...` on `aur.archlinux.org`.
- Static favicon asset hosted at `aur.archlinux.org/static/images/favicon.ico`.

## Integration Role
- Static asset likely served by aurweb static hosting.
- Enables discovery/registration of AUR search in clients that support OpenSearch descriptors.
- Bridges client query placeholder `{searchTerms}` into AUR’s `K` query parameter.

## Risks / Observations
- The `rel="self"` template points to `https://archlinux.org/static/opensearch.xml` rather than `aur.archlinux.org`; if this is not intentionally canonicalized, clients may resolve descriptor provenance inconsistently.
- Language is fixed to `en-us`; no locale variants are declared.
- Endpoint and icon are hardcoded absolute HTTPS URLs; domain/path migrations require manual update.

## Study Notes
- File is small, ASCII XML, and purely declarative (no templating logic in-file).
- Search parameter semantics depend on upstream AUR route behavior (`K` keyword matching).
