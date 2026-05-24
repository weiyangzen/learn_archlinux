# Research: sources/desktop/qtbase/src/corelib/doc/snippets/qversionnumber/main.cpp

Source group: `group-014179-7e2394bfed0b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/src/corelib/doc/snippets/qversionnumber/main.cpp`

### Purpose
Demonstration snippet file for `QVersionNumber` usage in Qt docs. It shows core behaviors: construction, comparison, prefix checks, parsing from text, and normalization vs strict equality.

### Important symbols / configuration
- `QVersionNumber version(1, 2, 3)`: basic semantic-style version construction.
- `QVersionNumber::compare(v1, v2)`: lexical/numeric comparison; `1.2` is less than `1.2.0` here (`-1`).
- `v1.isPrefixOf(v2)`: checks whether one version is a leading prefix of another (`5.3` prefix of `5.3.1`).
- `QVersionNumber::fromString(string, &suffixIndex)`: parses numeric prefix from a string with suffix (`"5.4.0-alpha"`), exposing where suffix begins.
- `normalized()`: removes trailing zeros so logical-equivalent versions can be compared (`5.4` vs `5.4.0`).
- `operator==`: strict structural equality, so trailing components matter unless normalized first.

### Dependencies
- Qt Core APIs:
  - `<QVersionNumber>`
  - `QLatin1StringView`
  - `qsizetype`
- No external/project-local dependencies visible.

### Integration role
- Located under `doc/snippets`, so it is intended for documentation extraction and educational examples rather than runtime product logic.
- The `//! [tag]` markers indicate snippet boundaries consumed by Qt documentation tooling.

### Risks / pitfalls
- Potential reader confusion between:
  - `compare()` ordering semantics,
  - strict `==`,
  - and `normalized()` equivalence.
- `fromString()` only parses numeric version prefix; suffix handling depends on `suffixIndex` and can be ignored accidentally.
- Prefix matching (`isPrefixOf`) is not full compatibility logic; it’s a structural prefix test only.

### Study notes
- Key takeaway: choose comparison method by intent:
  - ordering: `compare()`,
  - structural exactness: `==`,
  - logical version equivalence across trailing zeros: `normalized() == normalized()`.
- Good micro-reference for parsing mixed version labels like pre-release strings.

