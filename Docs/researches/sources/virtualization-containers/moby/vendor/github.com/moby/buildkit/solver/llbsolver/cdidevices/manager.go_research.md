# Research: sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/solver/llbsolver/cdidevices/manager.go

Source group: `group-033616-481201b50b71`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/solver/llbsolver/cdidevices/manager.go`

### Purpose
Central CDI device manager for BuildKit’s LLB solver path. It:
- Enumerates CDI devices from cache.
- Resolves requested `pb.CDIDevice` selectors to concrete CDI device names.
- Injects resolved devices into OCI runtime spec.
- Supports on-demand device provisioning via pluggable installers.

### Important Symbols / Configuration
- `deviceAnnotationClass` (`org.mobyproject.buildkit.device.class`): alternate matching key when qualifier parsing fails or direct lookup misses.
- `deviceAnnotationAutoAllow` (`org.mobyproject.buildkit.device.autoallow`): annotation-based auto-allow override.
- `installers map[string]Setup`: global registry of on-demand installers.
- `Setup` interface:
  - `Validate() error`: precondition check.
  - `Run(ctx) error`: create/register device.
- `Device` DTO:
  - `Name`, `AutoAllow`, `OnDemand`, `Annotations`.
- `Manager` fields:
  - `cache *cdi.Cache`, `locker *locker.Locker`, `autoAllowed map[string]struct{}`.
- Key methods:
  - `ListDevices()`: cached + on-demand-capable pseudo devices.
  - `FindDevices(...)`: resolves protobuf requests into CDI device strings.
  - `parseDevice(...)`: matching logic (`kind=`, wildcard `*`, exact, class annotation fallback).
  - `InjectDevices(...)`: cache-driven OCI spec mutation.
  - `OnDemandInstaller(name)`: returns guarded install closure if installer exists and device kind absent.

### Dependencies
- BuildKit internals:
  - `github.com/moby/buildkit/solver/pb` (`pb.CDIDevice`)
  - `github.com/moby/buildkit/util/bklog` (debug/warn logs)
- CDI stack:
  - `tags.cncf.io/container-device-interface/pkg/cdi` (`Cache`, `Device`)
  - `tags.cncf.io/container-device-interface/pkg/parser` (qualifier/vendor parsing)
- OCI runtime:
  - `github.com/opencontainers/runtime-spec/specs-go` (`specs.Spec`)
- Concurrency/util:
  - `github.com/moby/locker` (per-name install lock)
  - stdlib `maps`, `strings`, `strconv`, `context`
  - `github.com/pkg/errors` (wrapped errors)

### Integration Role
- Sits between BuildKit solver device requests (`pb.CDIDevice`) and CDI runtime injection.
- Enables both:
  - Pre-registered CDI device use (through cache),
  - Lazy provisioning for known device kinds (through global `Register` + `OnDemandInstaller`).
- Feeds auto-allow decisions from startup config + annotations + dynamic install side effect.

### Risks / Edge Cases
- Global mutable `installers` has no synchronization; registration timing/thread-safety depends on caller discipline.
- `m.autoAllowed` map is written in on-demand install closure without lock around map itself (lock is per device name, not global map safety if concurrent writes to different names).
- Auto-allow persistence gap noted in code (`TODO`): runtime-only map update is lost across reboot.
- `hasDevice` checks by kind (`kind == name`), not full device identity; semantics are kind-level presence.
- `parseDevice` fallback via class annotation can broaden matches unexpectedly if multiple devices share class.
- `InjectDevices` logging uses `context.TODO()` instead of caller context.

### Study Notes
- Device selector grammar relies on CDI qualifier parsing (`vendor` present means qualifier valid).
- Matching precedence:
  1. Qualifier-based selection (`kind=`, `kind=*`, exact),
  2. Class-annotation fallback.
- Optional requests (`dev.Optional`) suppress hard error and emit warning when unresolved.
- Annotation merge behavior in `deviceAnnotations`: spec annotations copied first, then device annotations, so device-level keys override spec-level duplicates.
- `dedupSlice` preserves first-seen order while removing duplicates.

