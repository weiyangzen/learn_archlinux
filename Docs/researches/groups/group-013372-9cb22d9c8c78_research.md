## `sources/desktop/qtbase/config.tests/.gitignore`

- **Purpose**: Keeps generated artifacts from Qt config test runs out of version control.
- **Important symbols/configuration**:
  - `*.rpp`
  - `*.rsg`
  These are glob patterns for file types produced during test/config generation.
- **Dependencies**: Relies on Git’s ignore mechanism; implicitly tied to tools in `config.tests` that emit these extensions.
- **Integration role**: Supports clean repository hygiene for `qtbase/config.tests`, preventing noisy diffs/accidental commits from local probe builds.
- **Risks**:
  - If meaningful files ever use `.rpp`/`.rsg`, they would be silently ignored.
  - If generators change extensions, new artifacts may start polluting status until ignore rules are updated.
- **Study notes**: Trace where `.rpp`/`.rsg` are produced in Qt’s config test tooling to confirm they are always disposable intermediates.

## `sources/desktop/qtbase/config.tests/.qmake.conf`

- **Purpose**: Intentionally isolates `config.tests` from parent qmake/project settings.
- **Important symbols/configuration**:
  - Comment indicates design intent: “detach the tests from the surroundings.”
  - No active key/value settings; presence of file itself is the configuration signal.
- **Dependencies**: Depends on qmake’s directory/config discovery behavior (this file alters how qmake inherits context).
- **Integration role**: Helps ensure config tests run in a controlled, local context, reducing cross-contamination from higher-level project configuration.
- **Risks**:
  - Easy to misread as unused since it is comment-only.
  - If qmake behavior changes, this “sentinel file” pattern could lose effect without obvious failure.
- **Study notes**: Verify in qmake docs/source how `.qmake.conf` in subdirectories affects inheritance, to confirm exact isolation semantics for test probes.
