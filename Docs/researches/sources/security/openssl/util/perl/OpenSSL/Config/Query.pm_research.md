# Research: sources/security/openssl/util/perl/OpenSSL/Config/Query.pm

Source group: `group-027230-2eb5dbb02a55`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/security/openssl/util/perl/OpenSSL/Config/Query.pm`

### Purpose
`OpenSSL::Config::Query` is a small Perl query helper over OpenSSL’s unified build metadata (`%unified_info`) and config metadata (`%config`). It wraps direct hash traversal with methods that return normalized hashrefs for source and config lookups.

### Important symbols / configuration
- `new(%opts)`
  - Accepted options: `info => HASHREF`, `config => HASHREF`.
  - Validates option names/types via `_check_accepted_options`.
  - Defaults missing `info`/`config` to `{}`.
- `get_sources(@products)`
  - Input: end-product names (programs/modules/libraries).
  - Reads from:
    - `$self->{info}->{sources}`
    - `$self->{info}->{depends}`
    - `$self->{info}->{generate}`
  - Recursively resolves:
    - direct sources,
    - static library deps (`.a` only),
    - generator source (only when generator is not itself compiled from other sources).
  - Returns `{ product_name => \@resolved_source_like_items }`.
- `get_config(@keys)`
  - Returns `{ key => $self->{config}->{key} }` for requested keys.
- `_check_accepted_options($opts, %conds)`
  - Detects unknown options and reference-type mismatches.
  - Used only by constructor.

### Dependencies
- Core Perl requirements: `use 5.10.0`, `strict`, `warnings`.
- `Carp` for `croak` (constructor validation failures).
- No non-core third-party dependencies in this file.

### Integration role
This module is a read/query facade for build scripts that consume OpenSSL’s generated configuration structures. It centralizes recursion and filtering logic so callers do not duplicate `%unified_info` traversal rules.

### Risks / edge cases
- Recursive traversal has no explicit cycle detection; correctness depends on acyclic `sources/depends/generate` graphs.
- Static dependency recursion is limited to names ending in `.a`; other artifact types are intentionally excluded.
- Generator handling deliberately drops generators that are compiled programs; this is policy-heavy and may surprise callers expecting full provenance.
- `get_config` returns keys even if missing (`undef` values), which callers must handle.

### Study notes
- Key behavior to remember: `get_sources` is not “all transitive build inputs”; it is “source-like inputs” with special exclusions for compiled generators.
- Return type is always hashref, keyed by queried product/config names; consumers should not expect plain lists/scalars.
- Constructor does shallow assignment of provided refs (no deep copy), so external mutation of source hashes affects query results.

