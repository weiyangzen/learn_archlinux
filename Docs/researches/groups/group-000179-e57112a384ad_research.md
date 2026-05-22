# Group Research: `group-000179-e57112a384ad`

## Scope
Processed manifest item count: 1

## Source Files Reviewed
1. `sources/arch-packaging/aurweb/static/opensearch.xml` (876 bytes, XML text)

## Group Summary
This group contains a single OpenSearch descriptor used to integrate AUR package keyword search into OpenSearch-capable clients. The file is static and configuration-focused, with key operational coupling to AUR search URL shape (`/packages?K={searchTerms}`) and absolute domain references.

Primary watchpoint: the descriptor `rel="self"` URL references `archlinux.org` while search/icon URLs reference `aur.archlinux.org`; verify this cross-domain self-reference is intentional for deployment and client discovery behavior.

## Per-File Research Docs Written
1. `Docs/researches/sources/arch-packaging/aurweb/static/opensearch.xml_research.md`
