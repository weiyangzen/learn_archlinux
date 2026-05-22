# Research: sources/arch-packaging/devtools/src/lib/api/gitlab.sh

## Purpose
Implements the main GitLab API/GraphQL integration layer for devtools packaging workflows: querying projects/issues/notes, creating and editing issues, moving issues, searching blobs, project-name normalization, cache-backed project-id mapping, and label/status/severity/priority/scope/resolution conversions for CLI display.

## Important symbols/config
- Include guard and shared libs:
  - `DEVTOOLS_INCLUDE_API_GITLAB_SH`.
  - Sources `common.sh`, `cache.sh`, `config.sh`, `valid-issue.sh`.
- Global prerequisites:
  - Requires `GITLAB_TOKEN` for all API entrypoints.
  - Uses `GITLAB_HOST`, `GIT_PACKAGING_NAMESPACE_ID`, and issue validation arrays from config modules.
  - Uses `WORKDIR` temp workspace (`setup_workdir`, `mktemp`).
- Core API primitives:
  - `graphql_api_call(outfile, request, node_type, data)`:
    - Normalizes GraphQL payload, paginates via `pageInfo.hasNextPage/endCursor`, flattens `.data.<node_type>.nodes` from each page with `jq --slurp add`.
  - `gitlab_api_call(outfile, request, endpoint, data?)`:
    - REST v4 wrapper with `PRIVATE-TOKEN`, central error check via `gitlab_check_api_errors`.
  - `gitlab_api_call_paged(outfile, status_file, request, endpoint, data?)`:
    - Paginates REST queries using response headers `x-next-page` and `x-total-pages`, updates spinner status file, merges page arrays via `jq --slurp add`.
- Error handling helpers:
  - `gitlab_check_api_errors(file)` handles array responses, `.error`, and structured `.message` cases.
  - `graphql_check_api_errors(file)` emits all `.errors[].message` entries.
- Query/mutation helpers:
  - User and project metadata: `gitlab_api_get_user`, `gitlab_api_get_project_name_mapping`, `gitlab_lookup_project_names`, `longest_package_name_from_ids`.
  - Project path conversion and creation: `gitlab_project_name_to_path`, `gitlab_api_create_project`, `gitlab_project`.
  - Search/listing: `gitlab_api_search`, `gitlab_projects_issues_list`, `gitlab_group_issue_list`, `gitlab_project_issue_notes`.
  - Issue lifecycle: `gitlab_project_issue`, `gitlab_project_issue_create`, `gitlab_project_issue_edit`, `gitlab_create_project_issue_note`, `gitlab_project_issue_move`.
- Label/value mapping and display helpers:
  - Parse or build labels: severity/priority/scope/status/resolution (`*_from_labels`, `*_as_gitlab_label`).
  - Presentation helpers: `gitlab_scope_short`, `gitlab_issue_state_display`, and color selectors (`gitlab_*_color`).

## Dependencies
- Internal modules:
  - `common.sh` for messaging (`msg_error`, `msg_warn`), locking helpers, workdir setup, formatting color vars, array helpers (`in_array`, `join_by`).
  - `cache.sh` for `get_cache_file`.
  - `config.sh` and `valid-issue.sh` for environment and allowed issue taxonomy.
- External tools:
  - `curl`, `jq`, `sed`, `grep`, `awk`, `mktemp`, `mv`, `cp`, `tr`.
- External services:
  - GitLab REST API v4 and GraphQL endpoint.

## Integration role
This file is the API boundary between command-level devtools UX and GitLab backend state. Other scripts can remain mostly business-logic oriented by calling these wrappers for transport, pagination, normalization, caching, and label taxonomy conversions.

## Risks
- `gitlab_api_call_paged` assumes page payloads are JSON arrays; non-array paged responses would break `jq --slurp add` semantics.
- GraphQL cursor substitution uses regex-limited cursor charset `[a-zA-Z0-9]*`; unexpected cursor formats may not be replaced correctly.
- Several functions `exit 1` on token/lookup failures (`gitlab_api_get_user`, `gitlab_api_get_project_name_mapping`), which can terminate callers unexpectedly if used as library-style functions.
- `gitlab_lookup_project_names` appends cache entries without deduplication; repeated runs can accumulate duplicate id->name rows.
- URL construction often expects already-escaped path/query fragments; mixed escaped/unescaped inputs could cause subtle API failures.
- Status spinner writes via temporary file rename; callers must provide writable `status_file` location.

## Study notes
- The module intentionally separates transport helpers from domain helpers, making it a strong target for unit-style shell tests around JSON fixtures.
- Multiple `TODO: parallelize` markers indicate known performance bottlenecks for search/issues/notes listing.
- Project-name canonicalization embeds GitLab policy constraints (notably reserved keyword `tree` -> `unix-tree`), which is critical for deterministic repository provisioning.
