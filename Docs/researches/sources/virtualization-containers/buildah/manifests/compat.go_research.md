# Research: sources/virtualization-containers/buildah/manifests/compat.go

Source group: `group-027286-92c59fbbdaf8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/buildah/manifests/compat.go`

### Purpose
This file is a deprecation/compatibility shim. It preserves the old `buildah/manifests` package surface while forwarding all behavior to `go.podman.io/common/libimage/manifests`, so older callers keep compiling without functional divergence.

### Important Symbols / Configuration
- `type List = manifests.List`
- `type PushOptions = manifests.PushOptions`  
  Both are type aliases (not wrappers), so downstream code sees the underlying types directly.
- `var ErrListImageUnknown = manifests.ErrListImageUnknown`  
  Re-exports the upstream sentinel error.
- `func Create() List`  
  Thin pass-through to `manifests.Create()`.
- `func LoadFromImage(store storage.Store, image string) (string, List, error)`  
  Thin pass-through to `manifests.LoadFromImage`.

No local configuration logic exists; behavior is entirely delegated.

### Dependencies
- `go.podman.io/common/libimage/manifests` (primary implementation source)
- `go.podman.io/storage` (for `storage.Store` in `LoadFromImage` signature)

### Integration Role
Acts as an API bridge during migration from old import paths to the newer `libimage/manifests` package. It minimizes upgrade friction by keeping call sites stable while centralizing implementation in a shared upstream module.

### Risks
- Deprecation drift risk: if upstream API changes incompatibly, this shim may break or stop being sufficient.
- Hidden dependency coupling: consumers may think they depend on Buildah-local logic, but runtime semantics are fully upstream.
- Deferred migration: compatibility layers can delay cleanup of old imports across the repo.

### Study Notes
- This file intentionally contains no business logic; research focus should move to `go.podman.io/common/libimage/manifests` for behavior.
- Because aliases are used, type identity is preserved, which reduces adaptation overhead compared to wrapper structs/interfaces.
- Useful migration strategy: replace old imports with upstream package directly and remove reliance on this shim over time.

