# Research: sources/virtualization-containers/moby/vendor/github.com/go-openapi/runtime/middleware/denco/README.md

Source group: `group-033334-8e08579c99fc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/go-openapi/runtime/middleware/denco/LICENSE`
- **Purpose:** MIT license grant for original `denco` code by Naoya Inada.
- **Important terms:** Free use/modification/distribution/sublicensing/sale with required copyright + permission notice retention.
- **Warranty/liability:** Explicit “AS IS” disclaimer and no author liability.
- **Integration role:** Governs vendored upstream portions; relevant because code files also carry SPDX headers indicating mixed provenance (MIT + Apache-2.0 notices).
- **Risks:** Compliance risk if notice text is stripped in redistribution.
- **Study notes:** Treat this as third-party license material, not runtime behavior.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/go-openapi/runtime/middleware/denco/README.md`
- **Purpose:** User-facing overview of `denco` as a fast Go HTTP router/mux using double-array trie ideas.
- **Important symbols/config:** Route syntax `:param`, `*wildcard`; APIs `New`, `Build`, `Lookup`, `NewMux`, method helpers (`GET`, `POST`, etc.); “most nearly matching” precedence rule.
- **Dependencies:** Go `net/http`; links to benchmarks and godoc.
- **Integration role:** Documents expected behavior for vendored router package used as internal middleware routing primitive.
- **Risks:** Docs include hard limits (`< 2^22` param records/internal elements) that can become operational constraints; README examples may lag implementation over time.
- **Study notes:** Precedence semantics are key for debugging ambiguous routes; confirm wildcard/param expectations against `router.go`.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/go-openapi/runtime/middleware/denco/router.go`
- **Purpose:** Core router implementation using a double-array structure with separate static-path map and param/wildcard trie.
- **Important symbols/config:**  
  - Constants: `ParamCharacter ':'`, `WildcardCharacter '*'`, `TerminationCharacter '#'`, `PathParamCharacter '='`, `MaxSize = (1<<22)-1`.  
  - Types: `Router`, `Param`, `Params`, internal `doubleArray`, `baseCheck`, `node`, `Record`.  
  - Key functions: `New`, `Build`, `Lookup`, `makeRecords`, `doubleArray.build`, `doubleArray.lookup`, `NextSeparator` usage.
- **Dependencies:** `errors`, `fmt`, `sort`, `strings`; relies on `util.go` helper.
- **Integration role:** Provides method-agnostic route compilation/lookup engine; consumed by `server.go` per HTTP method.
- **Risks:**  
  - Hard size limits enforced (`too many records`, internal slice overflow).  
  - `static` duplicate keys silently overwrite prior values via map assignment.  
  - Concurrency safety is not explicit; mutating `Build` and reading `Lookup` concurrently is unsafe.  
  - Parameter duplicate names in one path are rejected (`makeNode` error).  
- **Study notes:** `Lookup` collects backtracking points and resolves params in appearance order via stored `paramNames`; `makeRecords` treats RESTCONF-like `=:` as param route trigger.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/go-openapi/runtime/middleware/denco/server.go`
- **Purpose:** HTTP integration layer that wraps `Router` into an `http.Handler` multiplexer.
- **Important symbols/config:** `Mux`, `Handler`, `HandlerFunc`, `Build`, internal `serveMux`, global `NotFound` hook.
- **Dependencies:** `net/http`, plus local router package types.
- **Integration role:** Groups handlers by HTTP method, builds one `Router` per method, dispatches in `ServeHTTP`.
- **Risks:**  
  - `NotFound` is package-global mutable state; overrides affect all users in-process.  
  - Type assertion `handler.(HandlerFunc)` assumes router values are valid handler funcs (safe via `Mux.Build`, unsafe if mixed with arbitrary `Router` usage patterns).
- **Study notes:** Unknown method and path miss both route to `NotFound`; no built-in method-fallback/405 behavior.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/go-openapi/runtime/middleware/denco/util.go`
- **Purpose:** Small parsing helper for path segment boundary detection.
- **Important symbols/config:** `NextSeparator(path, start)` stops at `'/'` or `TerminationCharacter`.
- **Dependencies:** Package constants from `router.go`.
- **Integration role:** Used during route build/lookup to slice parameter and wildcard values correctly.
- **Risks:** Assumes ASCII byte-wise path scanning; no URL-decoding/UTF-8 rune semantics here.
- **Study notes:** Inclusion of termination marker handling is essential because param routes append `'#'` internally during build.

