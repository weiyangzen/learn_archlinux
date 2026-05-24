# Research: sources/security/gnutls/devel/DCO/people-dco.txt

Source group: `group-026520-b265051be8f9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/security/gnutls/devel/DCO/people-dco.txt`

**Purpose**
- Maintainer record of individuals who submitted a Developer Certificate of Origin (DCO) acknowledgment for GnuTLS.
- Acts as lightweight legal/process evidence tying contributor identity, receipt date, and an archival permalink.

**Important symbols / configuration**
- No code symbols or runtime configuration.
- Structured as repeated triples per person:
  - `Name <email-obfuscated-with-||>`
  - Date and receipt note (sometimes includes channel/context, e.g., personal mail to maintainer)
  - Gmane permalink to the mailing-list proof
- Header lines (`===`) indicate this is a human-maintained ledger document.

**Dependencies**
- External dependency on historical message archives (Gmane permalink URLs) for verifiability.
- Organizational dependency on contributor workflow/policy requiring DCO confirmation before or alongside contributions.

**Integration role**
- Sits in `devel/DCO/`, so it likely supports release/maintainer governance rather than build/runtime behavior.
- Complements contribution acceptance and audit trails for provenance/compliance in the source tree.

**Risks**
- Link rot risk: Gmane permalinks may become unavailable, weakening proof traceability.
- Staleness risk: manual list can fall out of sync with actual accepted contributors.
- Identity ambiguity risk: obfuscated emails (`||`) improve scraping resistance but can complicate automated matching.
- Inconsistent metadata detail (some entries include extra receipt context, others do not).

**Study notes**
- Treat as process/compliance artifact, not technical implementation.
- If researching contribution policy, pair with DCO text and CONTRIBUTING docs to confirm required scope and update process.
- For migration/automation work, this file would need normalization rules (name, canonical email form, date format, archive source).

