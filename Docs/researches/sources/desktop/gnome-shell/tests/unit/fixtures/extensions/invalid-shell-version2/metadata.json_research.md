# Research: sources/desktop/gnome-shell/tests/unit/fixtures/extensions/invalid-shell-version2/metadata.json

Source group: `group-010353-bbd169afcdea`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/gnome-shell/tests/unit/fixtures/extensions/invalid-shell-version2/metadata.json`

**Purpose**
- Test fixture for GNOME Shell unit tests, representing an extension metadata file with an intentionally invalid `shell-version` format.

**Important symbols / configuration**
- `uuid`: `invalid-shell-version2`
- `name`: `Some Name`
- `description`: `Some Description`
- `shell-version`: `[45, 46]` (numeric array)

**Why it is notable**
- In GNOME extension metadata, `shell-version` is typically expected as strings (for example `"45"`), not integers.
- This fixture likely validates parser/validator behavior for type mismatches in metadata.

**Dependencies**
- No runtime code dependencies in the file itself.
- Consumed by GNOME Shell test code that loads fixtures under `tests/unit/fixtures/extensions/...`.

**Integration role**
- Supports negative-path testing in extension metadata validation logic.
- Helps ensure malformed extension manifests are rejected or handled predictably.

**Risks**
- If validation rules evolve (for example permitting numeric versions), this fixture may become outdated and produce false test failures.
- Generic placeholder fields (`name`, `description`) are fine for type tests, but limited if tests later assert richer semantics.

**Study notes**
- Compare with sibling fixtures (valid and other invalid metadata cases) to map exact validation contract.
- Confirm whether tests assert specific error messages vs only failure state; this affects fixture stability during parser refactors.

