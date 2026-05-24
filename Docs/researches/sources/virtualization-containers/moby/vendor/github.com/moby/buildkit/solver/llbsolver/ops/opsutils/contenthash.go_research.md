# Research: sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/solver/llbsolver/ops/opsutils/contenthash.go

Source group: `group-033624-244621da607d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [contenthash.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/solver/llbsolver/ops/opsutils/contenthash.go)

- **Purpose:** Builds a `solver.ResultBasedCacheFunc` that computes deterministic cache keys from filesystem content in a `worker.WorkerRef`, optionally scoped/filtered by selector rules.
- **Important symbols/configuration:**  
  - `Selector`: path + matching controls (`Wildcard`, `FollowLinks`, `IncludePatterns`, `ExcludePatterns`, `RequiredPaths`).  
  - `HasWildcardOrFilters()`: quick check for non-trivial selection.  
  - `NewContentHashFunc(selectors []Selector)`: core factory; defaults to one empty selector when none provided.  
  - `contenthash.ChecksumOpts`: receives selector fields directly.  
  - Output digest composition: per-selector digests are byte-joined with `0x00` separator and hashed via `cachedigest.FromBytes(..., cachedigest.TypeDigestList)`.
- **Dependencies:** `contenthash` (actual checksum logic), `worker.WorkerRef` (result type contract), `solver`/`session` interfaces, `errgroup` for parallel selector hashing, `go-digest` for digest type, `pkg/errors` for wrapped errors.
- **Integration role:** Utility for LLB solver ops cache-key generation; converts runtime build results into stable cache digests sensitive to selected file subsets/patterns.
- **Risks:**  
  - Closure mutates captured `selectors` when initially empty; if returned func is invoked concurrently and starts from empty selectors, this can be a race.  
  - Parallel goroutines capture loop vars (`i`, `sel`); correctness depends on Go range capture semantics/toolchain expectations.  
  - Type assertion requires `res.Sys()` to be `*worker.WorkerRef`; incompatible result implementations fail hard.
- **Study notes:** Trace where this cache func is wired into specific ops (exec/file/source) to understand cache invalidation granularity and how include/exclude patterns affect rebuild behavior.

## [validate.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/solver/llbsolver/ops/opsutils/validate.go)

- **Purpose:** Performs structural sanity checks on `pb.Op` before execution/planning.
- **Important symbols/configuration:**  
  - `Validate(op *pb.Op) error`: single entry point.  
  - Type-switch checks for `Source`, `Exec`, `File`, `Build`, `Merge`, `Diff`.  
  - `Exec` requires `Meta`, non-empty `Meta.Args`, non-empty `Mounts`, and at least one mount with `Dest == pb.RootMount`.  
  - `File` requires non-empty `Actions`.
- **Dependencies:** `github.com/moby/buildkit/solver/pb` (protobuf op model), `pkg/errors` (error creation).
- **Integration role:** Early guardrail for malformed solver graph nodes; prevents deeper pipeline failures from obviously invalid op payloads.
- **Risks:**  
  - Unknown/unhandled `pb.Op` variants pass through without error (no default rejection), which may be intentional for forward compatibility but weakens strict validation.  
  - Validation is structural only; does not verify deeper semantics (mount conflicts, action correctness, arg validity, etc.).
- **Study notes:** Compare this utility with downstream runtime validation in individual op handlers to map where semantic enforcement actually occurs.

