# graph.c Research

## Purpose
Implements lightweight graph node allocation and teardown helpers for dependency traversal.

## Important Symbols And Config
- `_alpm_graph_new`.
- `_alpm_graph_free`.

## Dependencies
- `graph.h` and `alpm_list` cleanup.

## Integration Role
- Utility backing non-recursive DFS dependency sorting in `deps.c`.

## Risks
- Frees only node and child-list nodes; graph payload ownership remains caller responsibility.

## Study Notes
- Keeps graph lifecycle mechanics separate from traversal algorithms.
