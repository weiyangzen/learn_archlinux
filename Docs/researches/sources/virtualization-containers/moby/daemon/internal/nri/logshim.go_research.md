# Research: sources/virtualization-containers/moby/daemon/internal/nri/logshim.go

Source group: `group-032477-89d2a4dba67f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/daemon/internal/nri/logshim.go`
- **Purpose**: Adapts containerd NRI logging interface (`nrilog.Logger`) to Docker/containerd contextual logger (`log.G(ctx)`), and prefixes all messages with `NRI: `.
- **Important symbols/config**: `type logShim struct{}`; compile-time interface assertion `var _ nrilog.Logger = (*logShim)(nil)`; methods `Debugf/Infof/Warnf/Errorf`.
- **Dependencies**: `github.com/containerd/log` for context-aware logging; `github.com/containerd/nri/pkg/log` for logger interface.
- **Integration role**: Installed via `nrilog.Set(&logShim{})` in `NewNRI`, so NRI framework/plugin logs are routed into daemon logging.
- **Risks**: Fixed prefixing is simple but global `nrilog.Set` means process-wide logger replacement; behavior depends on initialization order if other components also set NRI logger.
- **Study notes**: Very small adapter; useful anchor for tracing NRI log provenance in daemon logs.

### `sources/virtualization-containers/moby/daemon/internal/nri/nri.go`
- **Purpose**: Main Docker daemon integration layer for NRI adaptation lifecycle: init/start, reload, shutdown, sync callbacks, container create hook, and limited adjustment application.
- **Important symbols/config**:  
  - `type NRI` with `mu sync.RWMutex`, `cfg Config`, `adap *adaptation.Adaptation`.  
  - `Config` includes `opts.NRIOpts` and `ContainerLister`.  
  - `NewNRI`, `Shutdown`, `PrepareReload`, `GetInfo`.  
  - Callback hooks: `syncFn`, `updateFn`.  
  - Conversion/adjustment path: `containerToNRI`, `stateToNRI`, `applyAdjustments`, `applyEnvVars`, `applyMounts`, `checkForUnsupportedAdjustments`.  
  - Default path constants: `defaultPluginSubdir`, `defaultPluginConfigSubdir`.
- **Dependencies**:  
  - NRI framework: `github.com/containerd/nri/pkg/adaptation`, `.../pkg/log`.  
  - Daemon/container types: `container`, `containertypes`, `mount`, `system`, `opts`.  
  - Runtime env/rootless helpers: `rootless`, `homedir`.  
  - Version injection: `dockerversion.Version`.
- **Integration role**: Bridges Docker container lifecycle into NRI plugin model. On create, sends `CreateContainer` request, validates response (rejects update/evict), and applies supported adjustments (env + mounts). On plugin register, sends full container snapshot via `syncFn`.
- **Risks / limitations**:  
  - `containerToNRI` is explicitly incomplete (many fields nil/zero), so plugin decisions may lack critical context.  
  - `updateFn` unimplemented; async plugin updates unsupported.  
  - Many adjustment categories rejected as unsupported (`hooks`, most Linux resources/devices, rlimits, CDI, args, annotations).  
  - `stateToNRI` logs at `Errorf` for every mapping call, likely noisy/misleveled.  
  - `syncFn` holds global write lock for full sync; can block create/remove paths during slow plugin sync.  
  - `applyMounts` only accepts `ro/readonly` options; any other mount option hard-fails container create hook path.
- **Study notes**:  
  - Concurrency model is intentional: read lock for normal operations, write lock for sync/reload/shutdown.  
  - Reload path prebuilds new adaptation, then swaps under lock and starts outside lock to avoid callback deadlock.  
  - Rootless path defaults are derived dynamically via `homedir.GetLibexecHome/GetConfigHome`; rootful defaults are `/usr/libexec/docker/nri-plugins` and `/etc/docker/nri/conf.d`.

