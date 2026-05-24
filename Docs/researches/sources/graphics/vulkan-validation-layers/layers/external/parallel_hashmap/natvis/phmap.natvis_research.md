# Research: sources/graphics/vulkan-validation-layers/layers/external/parallel_hashmap/natvis/phmap.natvis

Source group: `group-022028-258f360158af`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/vulkan-validation-layers/layers/external/parallel_hashmap/natvis/phmap.natvis`

- **Purpose:** Visual Studio `.natvis` visualizer rules for `parallel_hashmap` container/iterator types, so debugger views show logical elements instead of raw internal storage.
- **Important symbols/configuration:**  
  - `Type` / `AlternativeType` entries cover `flat_hash_*`, `node_hash_*`, `parallel_*`, and iterator specializations.  
  - `DisplayString` shows compact summaries (`{size = {size_}}`, iterator state like `unset`, `end()`).  
  - `CustomListItems` loops over internal arrays using `ctrl_`, `slots_`, `capacity_`; emits elements when `*ctrl >= -1`.  
  - Node variants use `**slot` / `**slot_` (pointer-indirect storage) vs flat variants `*slot` / `*slot_`.  
  - Parallel variants iterate shard array `sets_._Elems[idx]`, deriving shard count from template arg placeholders (`$T5` / `$T6`) via `maxidx = 2 << maxidx`.
- **Dependencies:**  
  - Natvis schema: `http://schemas.microsoft.com/vstudio/debugger/natvis/2010`.  
  - Strongly coupled to `phmap` internal field names/layout (`ctrl_`, `slots_`, `capacity_`, `set_`, `sets_._Elems`, iterator members).
- **Integration role:**  
  - Developer-experience support file in vendored `parallel_hashmap` under Vulkan validation layers; affects debug visualization only, not runtime behavior.
- **Risks:**  
  - Fragile against upstream `phmap` internal refactors or STL layout differences (member names/shape hardcoded).  
  - Parallel-container `DisplayString` shows `size = ?`, so summary is intentionally incomplete.  
  - Control-byte predicate (`*ctrl >= -1`) assumes specific control encoding; if encoding changes, debugger may show wrong items.
- **Study notes:**  
  - Good reference for how Swiss-table-style containers are introspected in Natvis.  
  - Key Natvis techniques used: typed pattern matching with wildcards, conditional display strings, custom loops with `Exec`, and non-allocating element rendering (`na`).

