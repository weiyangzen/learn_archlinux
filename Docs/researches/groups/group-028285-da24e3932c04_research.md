## `sources/virtualization-containers/containerd/api/releases/v1.10.0.toml`

- **Purpose**: Release descriptor for containerd API `v1.10.0`, intended to generate/drive release metadata for the `api` submodule.
- **Important symbols/config**
  - `commit = "HEAD"`: release source is current HEAD at execution time.
  - `project_name = "containerd"`, `github_repo = "containerd/containerd"`.
  - `sub_path = "api"`: scopes release to API subtree.
  - `ignore_deps = ["github.com/containerd/containerd"]`: suppresses self-dependency noise/changelog deps.
  - `previous = "api/v1.9.0"`: diff/release baseline.
  - `pre_release = false`: stable release.
  - `preface`: states this is 11th 1.x API release, aligned to containerd `2.2`.
- **Dependencies**: Depends on prior release tag/reference `api/v1.9.0` and whatever tooling reads this TOML schema.
- **Integration role**: Part of a sequential release chain for dedicated API versioning, bridging containerd core version alignment in human-facing notes.
- **Risks**
  - `HEAD` is mutable; non-reproducible if rerun later.
  - Correctness depends on `previous` tag existing and matching intended history.
- **Study notes**: Confirms explicit mapping pattern: API `v1.10.0` ↔ containerd `2.2`.

## `sources/virtualization-containers/containerd/api/releases/v1.11.0.toml`

- **Purpose**: Release descriptor for API `v1.11.0`, next step in the same API release track.
- **Important symbols/config**
  - Same structural fields as `v1.10.0` (`commit`, repo identity, `sub_path`, `ignore_deps`, `pre_release`).
  - `previous = "api/v1.10.0"`: strict chained baseline.
  - `preface`: identifies 12th 1.x API release, aligned to containerd `2.3`.
- **Dependencies**: Requires `api/v1.10.0` reference continuity; consumed by the same release automation.
- **Integration role**: Continues API release lineage with explicit compatibility/alignment messaging.
- **Risks**
  - Same mutable-HEAD reproducibility risk.
  - If release tooling expects immutable commit hashes, this config requires careful release-time discipline.
- **Study notes**: Reinforces one-minor-per-containerd-major-minor alignment progression (`2.1`→`2.2`→`2.3` across nearby files).

## `sources/virtualization-containers/containerd/api/releases/v1.8.0.toml`

- **Purpose**: Marks the first **dedicated** containerd API release config in this set.
- **Important symbols/config**
  - Shared release metadata structure (`commit`, `project_name`, `github_repo`, `sub_path`, `ignore_deps`, `pre_release`).
  - `previous = "v1.7.0"` (not prefixed with `api/`).
  - `preface`: calls this the first dedicated API release and “9th minor release of the 1.x API.”
- **Dependencies**: Baseline points to `v1.7.0`, implying transitional linkage from an earlier/non-`api/` naming phase.
- **Integration role**: Migration pivot into dedicated API release stream; establishes later `api/v...` chain.
- **Risks**
  - Naming-format transition (`v1.7.0` vs later `api/v...`) can break tooling assumptions if prefix handling is rigid.
  - Same mutable-HEAD risk.
- **Study notes**: This file is key historical context for why later `previous` values use `api/` prefix.

## `sources/virtualization-containers/containerd/api/releases/v1.9.0.toml`

- **Purpose**: Release descriptor for API `v1.9.0`, following the dedicated API release start.
- **Important symbols/config**
  - Standard fields mirror adjacent versions.
  - `previous = "api/v1.8.0"`: confirms post-transition naming convention.
  - `preface`: labels as 10th 1.x API release, aligned to containerd `2.1`.
- **Dependencies**: Depends on successful `api/v1.8.0` tag/reference and same TOML-consuming release process.
- **Integration role**: First fully chained `api/...` successor in this group; anchors subsequent `v1.10.0` and `v1.11.0`.
- **Risks**
  - HEAD mutability and potential drift.
  - Any mismatch between stated alignment (`2.1`) and actual code state at HEAD would produce misleading release notes.
- **Study notes**: Useful checkpoint for validating naming/chain consistency after `v1.8.0` transition.
