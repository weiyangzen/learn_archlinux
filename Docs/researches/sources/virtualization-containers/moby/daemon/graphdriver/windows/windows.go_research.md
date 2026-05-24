# Research: sources/virtualization-containers/moby/daemon/graphdriver/windows/windows.go

Source group: `group-032429-d280bac2b05b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/daemon/graphdriver/windows/windows.go`

### Purpose
Windows-specific implementation of Docker/Moby `graphdriver.Driver` (`windowsfilter`) using `hcsshim` layer APIs. It manages lifecycle of WCOW image/container layers: create/remove, mount/unmount, diff/apply, metadata, and layer chain persistence.

### Important symbols and configuration
- `init()`
  - Registers `windowsfilter` driver.
  - Registers re-exec entrypoint `docker-windows-write-layer` unless `DOCKER_WINDOWSFILTER_NOREEXEC` is set.
- `defaultSandboxSize = "127GB"`
  - Default RW sandbox VHD size (larger than WCOW platform default).
- `Driver`
  - `info hcsshim.DriverInfo`, `ctr *mountref.Counter`, `cache map[string]string`, `defaultStorageOpts`.
- Layer metadata files
  - `layerchain.json`: parent mount-path chain.
  - `layerID` read in `resolveID`; `setID` writes `layerId` (different casing).
- `mutatedFiles`
  - Special UtilityVM BCD files backed up during import because import mutates them.
- Storage option parsing
  - `parseStorageOpt` supports `size` (case-insensitive), parsed by `units.RAMInBytes`.

### Key dependencies
- `github.com/Microsoft/hcsshim`: core layer/container operations (`CreateLayer`, `PrepareLayer`, `DestroyLayer`, readers/writers).
- `github.com/Microsoft/go-winio` + `backuptar`: backup/restore stream handling, Windows privilege scopes.
- `github.com/Microsoft/go-winio/vhd`: VHD detach fallback during remove.
- `mountref.Counter`: reference counting for `Get`/`Put`.
- `reexec`: isolates privileged write-layer path in subprocess.

### Integration role
- Satisfies graphdriver contract for Windows:
  - Create/Remove/Get/Put/Cleanup
  - Diff/ApplyDiff/Changes/DiffSize
  - DiffGetter for tar-split direct file access
- Bridges Docker graphdriver abstraction to Windows Host Compute Service layer model and Windows privilege semantics.
- Persists chain state (`layerchain.json`) so future layer prep can reconstruct parent stack.

### Risks / sharp edges
- Potential filename inconsistency: `resolveID` reads `layerID` while `setID` writes `layerId`; may break alternate-ID persistence on case-sensitive filesystems or mixed tooling.
- `cache` map read path in `Get` (`d.cache[rID]`) is not locked, while writes are locked; possible race if concurrent access occurs.
- `Remove` uses legacy OS-version retry behavior and broad container enumeration; fragile and potentially expensive.
- Import/export requires backup/restore/security privileges; failures can be environment-policy dependent.
- Diff path unprepares layer and re-prepares later; interruption/failure windows could leave mount state inconsistent until cleanup/retry.

### Study notes
- Understand Windows layer semantics vs Linux overlay: chain is mount paths, not overlay lowerdir strings.
- Re-exec path is a reliability/security boundary for privileged tar import; compare behavior with `DOCKER_WINDOWSFILTER_NOREEXEC`.
- Pay attention to whiteout translation (`archive.WhiteoutPrefix`) and Windows backup stream conversion.
- Cleanup strategy (`*-removing` tombstones) is important for daemon crash recovery.

