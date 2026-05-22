# graph.h Research

## Purpose
Defines graph vertex type and state enum for dependency traversal.

## Important Symbols And Config
- Enum `_alpm_graph_vertex_state`: unprocessed/processing/processed.
- Struct `alpm_graph_t`: payload pointer, parent link, children list, DFS iterator, weight, state.
- APIs: `_alpm_graph_new`, `_alpm_graph_free`.

## Dependencies
- `alpm_list.h`, system `off_t` type.

## Integration Role
- Shared internal repres- Shared int DFS dependency ordering and cycle detection.

## Risks
- State/iterator fields are algorithm-coupled and must be reset correctly if reused.

## Study Notes
- `parent` and `iterator` enable non-recursive DFS implementation.
