# Research: sources/security/openssl/external/perl/Text-Template-1.56/lib/Text/Template/Preprocess.pm

Source group: `group-027014-6265e1add3c9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/security/openssl/external/perl/Text-Template-1.56/lib/Text/Template/Preprocess.pm`

### Purpose
Adds a thin subclass layer over `Text::Template` to support preprocessing template source before normal `fill_in` evaluation.

### Important symbols / configuration
- `@ISA = qw(Text::Template)`: inheritance from base template engine.
- `fill_in(%args)` override:
  - Resolves preprocessor from `PREPROCESSOR` arg, falling back to `$self->{PREPROCESSOR}`.
  - If set, loads current source into localized `$_`, runs preprocessor (`&$pp`), writes back via `set_source_data($_, $type)`.
  - Delegates rendering to `SUPER::fill_in(@_)`.
- `preprocessor($pp?)`:
  - Getter/setter for default object preprocessor.
  - Returns previous value; allows explicit `undef` to clear.

### Dependencies
- Core pragmas: `strict`, `warnings`.
- External module: `Text::Template` (primary runtime dependency and behavior base).

### Integration role
This module is an adapter for callers that need source normalization/escaping before Perl fragment execution (for example, avoiding delimiter collisions in mixed-content templates), while preserving `Text::Template` API compatibility.

### Risks / caveats
- Security-sensitive by design: template evaluation is Perl execution; preprocessors can further transform executable fragments.
- No type check for `PREPROCESSOR`; non-coderef values will fail at runtime on `&$pp`.
- Preprocessing rewrites the template source in-object (`set_source_data`), so repeated `fill_in` calls may depend on mutation behavior and preprocessor idempotency.
- Preprocessor contract relies on mutating `$_`, which is implicit and easy to misuse.

### Study notes
- Behavior is intentionally minimal: only source-rewrite hook + inherited rendering path.
- POD confirms usage pattern and precedence (per-call `PREPROCESSOR` overrides object default).
- Documentation appears to contain a naming typo (`Text::Template::Preprocessor` vs package `...::Preprocess`) in descriptive text; worth noting during source audits.

