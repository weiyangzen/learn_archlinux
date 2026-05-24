### `sources/virtualization-containers/podman/vendor/golang.org/x/tools/internal/stdlib/manifest.go` (chunk 3/3)

**Purpose**
- This chunk is the tail of a generated stdlib API manifest: package name → list of exported symbols.
- Each entry shape is `{"Name", Kind, VersionIndex, "Signature?"}` and covers const/type/field/func/method/var metadata.

**Important symbols/configuration in this chunk**
- Finishes a very large `syscall` package table (constants, structs, syscalls, socket/netlink/ioctl APIs, process/memory APIs).
- Adds complete blocks for:
  - `syscall/js`
  - `testing`, `testing/cryptotest`, `testing/fstest`, `testing/iotest`, `testing/quick`, `testing/slogtest`, `testing/synctest`
  - `text/scanner`, `text/tabwriter`, `text/template`, `text/template/parse`
  - `time`
  - `unicode`, `unicode/utf16`, `unicode/utf8`
  - `unique`, `unsafe`, `weak`
- High `VersionIndex` values (e.g., `23`, `24`, `25`, `26`) flag symbols introduced in newer Go releases; exact mapping to Go versions is defined elsewhere in the file/tooling.

**Dependencies**
- Relies on types/consts defined earlier in this file (e.g., symbol kind enum values like `Const`, `Func`, `Method`, `Type`, `Field`, `Var`).
- Consumed by `golang.org/x/tools/internal/stdlib` clients in vendored `x/tools` (typically analyzers/type-check helpers) rather than by runtime syscall paths.

**Integration role**
- Provides authoritative API-availability data for stdlib symbol resolution and version gating in tooling.
- In this repo (Podman vendor tree), it supports build-time analysis behavior in bundled Go tooling, not container runtime behavior directly.

**Risks**
- Manual edits are fragile: one wrong symbol/version/signature can cause incorrect diagnostics or compatibility checks.
- Vendored drift risk: if Go toolchain version advances but manifest is stale, analyzers may miss or misreport newer APIs.
- Large cross-platform `syscall` surface increases chance of subtle version/index mistakes.

**Study notes**
- This tail chunk is especially useful for understanding Go-version feature detection:
  - newer testing APIs (`ArtifactDir`, `Attr`, `Loop`, etc.),
  - new packages like `unique` and `weak`,
  - incremental additions in `time`, `unicode`, and `text/template/parse`.
- Treat the numeric version field as the key compatibility signal; signatures are only present where needed for funcs/methods.
