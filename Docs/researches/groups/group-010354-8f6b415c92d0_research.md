### `sources/desktop/gnome-shell/tests/unit/fixtures/extensions/invalid-uuid/metadata.json`

**Purpose**
- Test fixture representing an **invalid GNOME extension metadata file** where `uuid` has the wrong type.
- Used to verify metadata validation/error handling in unit tests.

**Important symbols / configuration**
- `uuid`: `{}` (object)  
  - Key issue: GNOME extension metadata normally expects a string UUID; this intentionally violates schema/type expectations.
- `name`: `"Some Name"` and `description`: `"Some Description"`  
  - Plausible values to isolate the test failure to `uuid`.
- `shell-version`: `["45", "46"]`  
  - Valid-looking version list, again keeping focus on UUID invalidity.

**Dependencies**
- Consumed by GNOME Shell unit tests under `tests/unit/fixtures/extensions/...`.
- Implicit dependency on metadata parser/validator logic that reads `metadata.json` and type-checks required fields.

**Integration role**
- Acts as a negative test input for extension discovery/loading logic.
- Helps ensure invalid metadata is rejected deterministically and does not proceed as a loadable extension.

**Risks**
- If validator behavior changes (e.g., permissive coercion), this fixture may stop triggering failure and reduce test coverage quality.
- If tests assert exact error messages, minor wording changes in parser errors could cause brittle failures.

**Study notes**
- Useful companion check: compare against a valid fixture to map which fields are required vs. type-constrained.
- Core research takeaway: this fixture is focused on **schema/type validation**, not compatibility/version validation.
