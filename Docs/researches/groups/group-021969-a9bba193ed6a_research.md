## FILE: `sources/graphics/vulkan-tools/icd/generated/.clang-format`

**Purpose**
- Local formatting override for the `generated` directory.
- Explicitly prevents automated style rewrites of generated Vulkan ICD sources.

**Important symbols / configuration**
- `DisableFormat: true`: tells `clang-format` to skip formatting for files under this scope.
- `SortIncludes: false`: prevents include reordering (important for generated output stability).
- YAML document markers `---` / `...` indicate a standalone config file.

**Dependencies**
- Consumed by `clang-format` tooling (CLI/editor integrations/CI hooks that respect `.clang-format`).
- No runtime dependency; this is build/tooling metadata.

**Integration role**
- Protects generated code from human/editor auto-formatters.
- Helps preserve deterministic generator output and avoids noisy diffs in vendored/generated trees.

**Risks**
- If tooling ignores local `.clang-format` or forces formatting, generated files may churn unexpectedly.
- Manual edits inside `generated/` can remain unformatted by design, which may reduce readability.
- `SortIncludes: false` preserves order but can hide include hygiene issues if this directory is edited manually.

**Study notes**
- Treat this directory as generator-owned; prefer updating generators/templates over hand-editing outputs.
- When reviewing diffs under `generated/`, expect semantic changes from generation, not style normalization.
