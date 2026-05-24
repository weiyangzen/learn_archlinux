### FILE: `sources/graphics/mesa/src/util/tests/drirc_home/.drirc`

**Purpose**
- Test fixture for Mesa `driconf`/`drirc` parsing under a simulated user home config (`drirc_home`).
- Defines a minimal valid XML config with one `device`, one `application`, and one `option`.

**Important symbols / configuration**
- Inline DTD defines allowed structure and attributes:
  - Root: `driconf` containing one or more `device`.
  - `device` can contain `application` or `engine` entries.
  - `application` requires `name`; may include `executable`, regex/version metadata, etc.
  - `engine` requires `engine_name_match` and `engine_versions`.
  - `option` is empty element with required `name` and `value`.
- Actual configured entry:
  - `application name="Application 3" executable="app3"`
  - `option name="mesa_drirc_option" value="10"`

**Dependencies**
- XML parser + Mesa drirc configuration loader that understands this DTD/shape.
- Test harness that points config lookup to this `drirc_home` directory.

**Integration role**
- Serves as deterministic input for tests validating that per-application options are discovered and applied when executable is `app3`.
- Also implicitly checks acceptance of the declared DTD schema and option extraction.

**Risks / edge cases**
- Fixture covers only a narrow path (single device/app/option), so it may miss:
  - Multi-device precedence behavior.
  - `engine` matching logic.
  - Regex/version matching branches.
- If parser behavior changes around DTD handling, this fixture alone may not catch broader regressions.

**Study notes**
- Good starting sample for understanding expected drirc XML contract.
- To deepen coverage, compare with sibling test fixtures that exercise `engine_*`, regex matching, and version ranges.
