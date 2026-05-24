# Research: sources/gaming/gamemode/scripts/static-analyser-check.sh

Source group: `group-017850-5b363ee9306b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/gamemode/scripts/format-check.sh`

**Purpose**
- Enforces `clang-format` compliance in three contexts: local pre-commit, CI full-tree check, and local commit-range check.

**Important symbols / configuration**
- `cd "$(dirname $0)"/..`: assumes script is run from `scripts/` and project root is one level up.
- `--pre-commit` mode: runs `git-clang-format` and exits (no explicit fail logic here beyond tool exit code).
- `CI=="true"` mode:
  - Runs `clang-format -i` over `*.[ch]` excluding `subprojects`.
  - Uses `git diff` to detect formatting changes; non-empty diff fails.
- Default mode:
  - `git-clang-format HEAD^ HEAD --diff`.
  - Fails unless output is exactly `"no modified files to format"` or empty.

**Dependencies**
- `bash`, `git`, `git-clang-format`, `clang-format`, `find`.
- Assumes git repo context and valid history (`HEAD^` exists).

**Integration role**
- Local developer guardrail (hook usage documented inline).
- CI gate to keep formatting deterministic and enforce style before merge.

**Risks**
- String-matching on `git-clang-format` output is brittle across tool versions/locales.
- `HEAD^` fails on first commit or shallow/special history states.
- `clang-format -i $(find ...)` risks argument-splitting issues with unusual filenames.
- Pre-commit mode may not block if `git-clang-format` behavior differs from expectations.

**Study notes**
- Compare with project CI config to confirm when `CI=true` is set.
- Verify expected `git-clang-format` version/output in contributor docs.
- Consider safer file handling (`find ... -print0 | xargs -0`) if hardening is needed.

---

### FILE: `sources/gaming/gamemode/scripts/mkrelease.sh`

**Purpose**
- Produces a release tarball including vendored subproject source, then signs and hashes artifacts for distribution.

**Important symbols / configuration**
- `set -e`: exits on first failing command.
- `NAME="gamemode"`, `VERSION=$(git describe --tags --dirty)`: release name/version derived from git state.
- `git archive HEAD ...`: creates base source tar.
- `meson subprojects download` + `meson subprojects update --reset`: ensures subproject content present and reset.
- `tar -rf ... subprojects/inih-r54/` with `--transform`: injects subproject under `${NAME}-${VERSION}/subprojects/...`.
- Compress/sign/verify/hash:
  - `xz -9`
  - `gpg --armor --detach-sign`
  - `gpg --verify`
  - `sha256sum ... > sha256sums.txt`

**Dependencies**
- `bash`, `git`, `meson`, `tar`, `xz`, `gpg`, `sha256sum`.
- Network may be needed for `meson subprojects download` (unless cached).
- Requires local GPG key configured for signing.

**Integration role**
- Release engineering helper for “no-network-during-build” downstream packaging workflows.
- Ensures redistributable source completeness plus provenance metadata (`.asc`, checksums).

**Risks**
- `VERSION` can include `-dirty`, producing non-reproducible/non-release-like artifact names.
- Hardcoded `subprojects/inih-r54/` can break when subproject revision/path changes.
- `meson subprojects update --reset` mutates working tree state.
- No explicit verification that tar includes all required subprojects beyond `inih-r54`.
- GPG failures likely on CI/clean systems without private key.

**Study notes**
- Check whether maintainers run this only from clean tagged commits.
- Confirm subproject policy: single vendored dep vs future additions.
- Validate release checklist elsewhere (tagging, changelog, upload steps).

---

### FILE: `sources/gaming/gamemode/scripts/static-analyser-check.sh`

**Purpose**
- Runs static analysis build (`scan-build` via Ninja) and fails if analyzer reports bugs.

**Important symbols / configuration**
- `set -exo pipefail`:
  - `-e`: stop on errors.
  - `-x`: command trace.
  - `pipefail`: pipeline failure propagation.
- `cd "$(dirname $0)"/..`: moves to project root.
- `ninja scan-build -C builddir | tee builddir/meson-logs/scan-build.txt`: executes target and logs output.
- `! grep -E '[0-9]+ bugs? found.' ...`: inverted grep; match means failure.

**Dependencies**
- `bash`, `ninja`, configured `builddir` with `scan-build` target (Meson/Ninja setup), `grep`, `tee`.

**Integration role**
- CI/static-quality gate tied to build system target; preserves analyzer output artifact for debugging.

**Risks**
- Relies on exact analyzer summary text format; output changes/localization could cause false pass/fail.
- Requires pre-existing `builddir` and Meson-generated target; script does not configure build itself.
- Only checks presence of “X bug(s) found”; misses other failure indicators if summary absent.
- `-x` may produce noisy logs in CI.

**Study notes**
- Confirm how `scan-build` target is defined in Meson files.
- Check whether CI archives `builddir/meson-logs/scan-build.txt` for triage.
- Consider structured analyzer output parsing if reliability becomes an issue.

