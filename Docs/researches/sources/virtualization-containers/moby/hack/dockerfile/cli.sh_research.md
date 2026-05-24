# Research: sources/virtualization-containers/moby/hack/dockerfile/cli.sh

Source group: `group-032683-eac70506ee23`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/hack/dockerfile/cli.sh`

### Purpose
Builds/provisions a `docker` CLI binary into a target output directory for Docker/Moby build workflows, preferring official prebuilt static tarballs and falling back to source builds when unavailable.

### Important symbols / configuration
- `version="$1"`: version/tag selector (supports `v` prefix via `${version#v}`).
- `repository="$2"`: git remote used for source fallback.
- `outdir="$3"`: destination directory for final binary.
- `DOWNLOAD_URL=.../docker-${version#v}.tgz`: architecture-specific static release URL using `$(xx-info march)`.
- `CGO_ENABLED=0`: enforces fully static/non-cgo CLI build behavior in fallback build paths.
- `TARGET="${outdir}"` used by legacy build script path.
- Final integrity gate: `xx-verify "${outdir}/docker"`.

### Dependencies
- Network tools: `curl`.
- Archive tools: `tar`.
- VCS: `git`.
- Cross-build toolchain wrappers: `xx-info`, `xx-go`, `xx-verify` (from `xx` tooling).
- Source-build scripts/layout assumptions:
  - Newer layout: `./components/cli`, `./cmd/docker`.
  - Older layout: `./scripts/build/binary`.

### Integration role
Acts as a compatibility bridge in Dockerfile/build automation:
- Fast path: download official static CLI binary for current target architecture.
- Fallback path: fetch repo/tag and build CLI from source across multiple historical repo layouts.
- Ensures output artifact is always standardized as `${outdir}/docker` and verified before downstream stages consume it.

### Risks / edge cases
- `mkdir "$outdir"` fails if directory already exists (no `-p`), so caller must provide fresh path.
- Uses current working directory for `git init` and checkout; can clobber repo state if invoked in non-isolated workspace.
- Tar extraction assumes archive contains `docker/docker` path.
- Shallow fetch + tag assumptions may fail for unusual refs or renamed tags.
- Build behavior depends on external `xx-*` tooling presence and compatibility.

### Study notes
- The script preserves backward compatibility with both modern (`components/cli`) and legacy Docker/Moby source trees.
- `git reset --hard "${version}"` after modern-path build suggests cleanup against moved files (`mv ./components/cli/* ./`).
- Architectural targeting is delegated to `xx-info march` and `xx-go`, indicating cross-platform image build usage rather than host-only compilation.

