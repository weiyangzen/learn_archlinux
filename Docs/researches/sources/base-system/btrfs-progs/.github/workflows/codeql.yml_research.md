# Research: sources/base-system/btrfs-progs/.github/workflows/codeql.yml

## Purpose
Run GitHub CodeQL advanced security analysis for both C/C++ and Python paths on `devel` and `master`.

## Important Symbols/Config
- Workflow name: `CodeQL (Advanced)`.
- Trigger: `push` on `devel`, `master`.
- Job matrix:
- `language: c-cpp`, `build-mode: manual`.
- `language: python`, `build-mode: none`.
- CodeQL init queries: `security-extended,security-and-quality`.
- Manual build step gated by `if: matrix.build-mode == 'manual'`.
- C build config: `./configure --disable-documentation --enable-experimental`.

## Dependencies
- Actions: `actions/checkout@v6`, `github/codeql-action/init@v4`, `github/codeql-action/analyze@v4`.
- GitHub permissions: `security-events: write`, plus `packages/actions/contents` read.
- APT deps for compiled analysis (compression/fs libs).

## Integration Role
Provides static-analysis security/safety signal complementary to compile-and-run CI; feeds code scanning alerts in GitHub Security.

## Risks
- Only `push` events are scanned; PR-time findings rely on branch policy.
- Python path uses `build-mode: none`, so analysis quality depends on extractor capability without build context.
- `--enable-experimental` may increase alert volume from non-stable code paths.

## Study Notes
- Good split between compiled/manual and interpreted/none build modes.
- Security query packs are broader than default and likely noisier but higher coverage.
