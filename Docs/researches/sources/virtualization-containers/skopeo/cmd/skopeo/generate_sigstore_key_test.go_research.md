# Research: sources/virtualization-containers/skopeo/cmd/skopeo/generate_sigstore_key_test.go

Source group: `group-037204-2fa31c147216`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/skopeo/cmd/skopeo/completions.go`
- **Purpose:** Implements shell completion for image-name arguments, especially transport prefixes (`docker:`, `oci:`, etc.).
- **Important symbols/config:** `autocompleteImageNames`, `supportedTransportSuggestions`; transport-specific behavior via `ShellCompDirective*` flags.
- **Dependencies:** `cobra` completion API, `transports.ListNames()`, transport packages (`docker`, `directory`, `oci`, `sif`, archives).
- **Integration role:** Shared as `ValidArgsFunction` by multiple commands (`copy`, `delete`, `inspect`), improving CLI ergonomics.
- **Risks/study notes:** Known bash completion limitations for directory filtering and `oci-archive` path suffixes; intentionally hides `tarball:` from CLI suggestions though transport exists in library.

### FILE: `sources/virtualization-containers/skopeo/cmd/skopeo/copy.go`
- **Purpose:** Defines `skopeo copy` command and full copy execution path between arbitrary transports.
- **Important symbols/config:** `copyOptions`, `parseMultiArch`, `--all`, `--multi-arch`, encryption/decryption flags, `--image-parallel-copies`, `--digestfile`.
- **Dependencies:** `alltransports.ParseImageName`, `copy.Image`, retry wrapper, policy context, encryption config helpers (`ocicrypt`), docker reference parsing for `--additional-tag`.
- **Integration role:** Central data-movement command; reuses shared/global option constructors and `sharedCopyOptions.copyOptions()`.
- **Risks/study notes:** Validation matrix is large (`--all` vs `--multi-arch`, encryption flags exclusivity); `parseMultiArch` accepts only `OS/Arch` (no variant), and `index-only` maps to `CopySpecificImages` sentinel behavior.

### FILE: `sources/virtualization-containers/skopeo/cmd/skopeo/copy_test.go`
- **Purpose:** Unit coverage for copy argument validation and multi-arch parser.
- **Important symbols/config:** `TestCopy`, `TestParseMultiArch`.
- **Dependencies:** shared test harness `runSkopeo`, testify assertions, `copy.ImageListSelection` enums.
- **Integration role:** Guards CLI contract and parser edge cases independently of integration/system tests.
- **Risks/study notes:** Feature coverage is intentionally thin (`FIXME`), so many runtime behaviors rely on integration/system suites.

### FILE: `sources/virtualization-containers/skopeo/cmd/skopeo/delete.go`
- **Purpose:** Implements `skopeo delete IMAGE-NAME`.
- **Important symbols/config:** `deleteOptions`, single-arg validation, `ref.DeleteImage`.
- **Dependencies:** transport parsing (`alltransports.ParseImageName`), per-image system context, retry wrapper.
- **Integration role:** Thin command wrapper around transport `DeleteImage`, sharing common auth/TLS/retry plumbing.
- **Risks/study notes:** Error text says “Invalid source name” even for deletion target; usage error style differs from other commands (`errors.New` vs typed usage error).

### FILE: `sources/virtualization-containers/skopeo/cmd/skopeo/generate_sigstore_key.go`
- **Purpose:** Generates sigstore keypair files for signing workflows.
- **Important symbols/config:** `generateSigstoreKeyOptions`, `ensurePathDoesNotExist`, passphrase file vs interactive prompt, writes `.private`/`.pub`.
- **Dependencies:** `sigstore.GenerateKeyPair`, passphrase loader (`cli.ReadPassphraseFile`), local prompt helper.
- **Integration role:** Produces credentials consumed by sigstore signing options elsewhere.
- **Risks/study notes:** Refuses overwrite pre-flight on both outputs; error string for public-key write incorrectly says “private key” (message typo).

### FILE: `sources/virtualization-containers/skopeo/cmd/skopeo/generate_sigstore_key_test.go`
- **Purpose:** Validates argument handling and filesystem safety/error paths for key generation.
- **Important symbols/config:** checks overwrite refusal, inaccessible destination simulation via symlink/non-directory, passphrase read failure, success smoke test.
- **Dependencies:** temp dirs/files, `runSkopeo`, testify.
- **Integration role:** Focuses on command wrapper behavior; cryptographic usability is delegated to lower-level tests.
- **Risks/study notes:** Interactive prompt path and write-failure-after-start paths are explicitly untested.

### FILE: `sources/virtualization-containers/skopeo/cmd/skopeo/inspect.go`
- **Purpose:** Implements `skopeo inspect` for manifests/config/parsed image metadata.
- **Important symbols/config:** flags `--raw`, `--config`, `--format`, `--no-tags`, `--manifest-digest`; helpers `writeOutput`, `manifestDigestFromManifest`, `algorithmValue`.
- **Dependencies:** image parsing APIs (`image.UnparsedInstance`, `FromUnparsedImage`, `Inspect`, `OCIConfig`), docker tag listing, retry, report templating/json.
- **Integration role:** Read-only introspection command that supports raw bytes, typed config, or structured output.
- **Risks/study notes:** Tag listing may fail on registries with denied/unsupported endpoints and is partially tolerated; digest algorithm availability checked at runtime; mutually-exclusive flag combinations enforced.

### FILE: `sources/virtualization-containers/skopeo/cmd/skopeo/layers.go`
- **Purpose:** Deprecated `layers` command that exports selected/all blobs plus manifest into local `dir:` image layout.
- **Important symbols/config:** hidden command, warning to stderr, blob digest normalization (`sha256:` prefix), verifier checks, temporary destination dir.
- **Dependencies:** image source APIs, blob info cache, `directory` transport destination, retry.
- **Integration role:** Legacy functionality superseded by `copy`; still usable for targeted blob retrieval.
- **Risks/study notes:** Creates temp dir under CWD and does not remove it; multiple deferred blob closes inside loop can retain resources until function exit.

### FILE: `sources/virtualization-containers/skopeo/cmd/skopeo/list_tags.go`
- **Purpose:** Implements `skopeo list-tags` for supported transports.
- **Important symbols/config:** `transportHandlers` dispatch map, `parseDockerRepositoryReference` (enforces tagless/digestless input), `tagListOutput`.
- **Dependencies:** docker registry tag API, docker archive reader/listing, transport detection via `alltransports`.
- **Integration role:** Specialized listing command with transport-specific parsers/handlers rather than generic image parser.
- **Risks/study notes:** Docker parser intentionally diverges from normal parse flow to reject tag/digest; only `docker` and `docker-archive` supported.

### FILE: `sources/virtualization-containers/skopeo/cmd/skopeo/list_tags_test.go`
- **Purpose:** Tests parser acceptance/rejection rules and basic command arg validation.
- **Important symbols/config:** `TestDockerRepositoryReferenceParser`, parser drift comparison against `alltransports`, `TestListTags`.
- **Dependencies:** testify, shared CLI harness.
- **Integration role:** Protects strict repository-only semantics and guards against accidental parser behavior drift.
- **Risks/study notes:** No deep functional tests for remote/archive listing behavior (`FIXME`).

### FILE: `sources/virtualization-containers/skopeo/cmd/skopeo/login.go`
- **Purpose:** Implements `skopeo login`.
- **Important symbols/config:** `loginOptions`, registry auth flags via common auth package, optional `--tls-verify`, `AcceptRepositories=true`.
- **Dependencies:** `go.podman.io/common/pkg/auth`, global system context creation.
- **Integration role:** Credential management entrypoint that writes/updates auth config.
- **Risks/study notes:** Behavior largely delegated to shared auth library; command mainly wires context/stdin/stdout and TLS option mapping.

### FILE: `sources/virtualization-containers/skopeo/cmd/skopeo/login_test.go`
- **Purpose:** Smoke-tests one login error path.
- **Important symbols/config:** conflict between `--authfile` and `--compat-auth-file`.
- **Dependencies:** temp file paths, `runSkopeo`.
- **Integration role:** Confirms local CLI wiring catches conflicting flag combo.
- **Risks/study notes:** No live-registry login coverage by design.

### FILE: `sources/virtualization-containers/skopeo/cmd/skopeo/logout.go`
- **Purpose:** Implements `skopeo logout`.
- **Important symbols/config:** `logoutOptions`, auth logout flags, `AcceptRepositories=true`, optional TLS verify mapping.
- **Dependencies:** shared auth package and global context.
- **Integration role:** Symmetric credential cleanup command to `login`.
- **Risks/study notes:** No timeout context usage here (unlike login); behavior mostly delegated to auth package.

### FILE: `sources/virtualization-containers/skopeo/cmd/skopeo/logout_test.go`
- **Purpose:** Smoke-tests logout conflict handling for auth file flags.
- **Important symbols/config:** creates both auth files then asserts conflicting options error.
- **Dependencies:** filesystem temp setup, `runSkopeo`, testify.
- **Integration role:** Verifies command-level option validation path.
- **Risks/study notes:** No integration with actual registry sessions.

### FILE: `sources/virtualization-containers/skopeo/cmd/skopeo/main.go`
- **Purpose:** Root CLI assembly, global flags, pre-run validation, process entrypoint.
- **Important symbols/config:** `globalOptions`, `createApp`, `before`, `getPolicyContext`, `newSystemContext`, hidden/deprecated global `--tls-verify`.
- **Dependencies:** cobra, logrus, policy/signature libs, TLS details loader, reexec init.
- **Integration role:** Central composition point adding all subcommands and constructing shared runtime context.
- **Risks/study notes:** Global deprecated TLS flag still supported and warns; `--insecure-policy` and `--require-signed` are mutually exclusive; exit code 2 reserved for image-not-found heuristic.

### FILE: `sources/virtualization-containers/skopeo/cmd/skopeo/main_test.go`
- **Purpose:** Test harness and global context construction validation.
- **Important symbols/config:** `runSkopeo`, `TestGlobalOptionsNewSystemContext`.
- **Dependencies:** testify, TLS config expectations from fixture.
- **Integration role:** Foundational helper used by many command tests; validates propagation of global flags into `types.SystemContext`.
- **Risks/study notes:** Asserts explicit TLS curve settings from test fixture, so fixture changes can break tests.

### FILE: `sources/virtualization-containers/skopeo/cmd/skopeo/manifest.go`
- **Purpose:** Implements `manifest-digest` utility command for local manifest files.
- **Important symbols/config:** one-arg usage check, `manifest.Digest` over raw file bytes.
- **Dependencies:** filesystem read, image manifest digest helper.
- **Integration role:** Simple local utility, independent from remote transport logic.
- **Risks/study notes:** Uses `%v` formatting (not wrapped `%w`), so error unwrapping is weaker.

### FILE: `sources/virtualization-containers/skopeo/cmd/skopeo/manifest_test.go`
- **Purpose:** Tests manifest-digest usage errors, read errors, invalid manifest handling, and success output.
- **Important symbols/config:** references fixture digest constant from signing tests.
- **Dependencies:** shared harness/assert helper.
- **Integration role:** Ensures deterministic output contract (`digest + "\n"`).
- **Risks/study notes:** Coverage is good for command scope; no extra algorithm variants.

### FILE: `sources/virtualization-containers/skopeo/cmd/skopeo/proxy.go`
- **Purpose:** Non-Windows hidden experimental image proxy command.
- **Important symbols/config:** `experimental-image-proxy`, `--sockfd`, `jsonproxy.NewManager` with injected system/policy context providers.
- **Dependencies:** `go.podman.io/common/pkg/json-proxy`.
- **Integration role:** Bridges skopeo runtime config into reusable proxy server manager.
- **Risks/study notes:** Experimental/hidden status indicates API stability risk; uses `context.Background()` instead of timeout context.

### FILE: `sources/virtualization-containers/skopeo/cmd/skopeo/proxy_windows.go`
- **Purpose:** Windows stub for proxy command.
- **Important symbols/config:** hidden command returns unsupported error.
- **Dependencies:** cobra only.
- **Integration role:** Build-tag-specific compatibility shim.
- **Risks/study notes:** No functional behavior on Windows by design.

### FILE: `sources/virtualization-containers/skopeo/cmd/skopeo/signing.go`
- **Purpose:** Implements local-file signing/verification utilities and hidden untrusted signature dump.
- **Important symbols/config:** `standalone-sign`, `standalone-verify`, `--public-key-file`, `"any"` fingerprint handling, `untrusted-signature-dump-without-verification`.
- **Dependencies:** signature/GPG mechanisms, passphrase file loader, filesystem I/O, JSON formatting for untrusted dump.
- **Integration role:** Offline signature workflows complement transport-level copy/sign operations.
- **Risks/study notes:** Strong warning around untrusted dump misuse; verify path supports ephemeral keyring from provided public key file.

### FILE: `sources/virtualization-containers/skopeo/cmd/skopeo/signing_test.go`
- **Purpose:** Comprehensive tests for signing commands and shared `assertTestFailed` helper.
- **Important symbols/config:** fixture constants (digest/fingerprint), success and many failure paths, `any` fingerprint with public key file, untrusted dump parsing checks.
- **Dependencies:** fixture GPG home/files, signature library, testify.
- **Integration role:** Core assurance for local signature command correctness and UX errors.
- **Risks/study notes:** Depends on signing support availability and test environment (`GNUPGHOME`); some tests skip when signing unavailable.

### FILE: `sources/virtualization-containers/skopeo/cmd/skopeo/sync.go`
- **Purpose:** Implements `skopeo sync` for bulk copy from `docker|dir|yaml` to `docker|dir`.
- **Important symbols/config:** `syncOptions`; YAML model (`sourceConfig`, `registrySyncConfig`, `tlsVerifyConfig`); filter pipelines (`images-by-tag-regex`, `images-by-semver`); `--scoped`, `--dry-run`, `--keep-going`, `--append-suffix`, `--digestfile`.
- **Dependencies:** copy pipeline, docker tag listing, directory traversal, semver and regex filters, retry, policy context.
- **Integration role:** Orchestrates source discovery + per-image copy loops, including per-registry auth/TLS overrides.
- **Risks/study notes:** Complex branching increases edge-case risk (transport rules, path derivation, YAML precedence); `imagesToCopyFromRepo` uses `context.Background()` instead of command timeout; keep-going mode aggregates errors and returns final synthetic failure.

### FILE: `sources/virtualization-containers/skopeo/cmd/skopeo/sync_test.go`
- **Purpose:** Validates YAML TLS unmarshal behavior, command arg validation, and CLI-vs-YAML TLS precedence.
- **Important symbols/config:** compile-time interface check for `yaml.Unmarshaler`; `TestSyncTLSPrecedence`.
- **Dependencies:** fake option builders, YAML decoding, testify.
- **Integration role:** Protects subtle precedence contract for TLS settings across config layers.
- **Risks/study notes:** Broader sync behavior is largely untested at unit level (`FIXME`).

### FILE: `sources/virtualization-containers/skopeo/cmd/skopeo/unshare.go`
- **Purpose:** Non-Linux stub for namespace/capability reexec check.
- **Important symbols/config:** `reexecIfNecessaryForImages` no-op.
- **Dependencies:** none.
- **Integration role:** Keeps cross-platform build with Linux-only logic isolated.
- **Risks/study notes:** On non-Linux, container-storage capability handling is intentionally absent.

### FILE: `sources/virtualization-containers/skopeo/cmd/skopeo/unshare_linux.go`
- **Purpose:** Linux capability check and optional user-namespace reexec for `containers-storage` transport operations.
- **Important symbols/config:** `neededCapabilities`, `maybeReexec`, `reexecIfNecessaryForImages`.
- **Dependencies:** capability library, `alltransports.TransportFromImageName`, storage `unshare` helper.
- **Integration role:** Pre-flight safety shim called by commands that may hit storage transport.
- **Risks/study notes:** Transport-name string is hardcoded (`"containers-storage"`); only triggers when relevant image names include that transport.

### FILE: `sources/virtualization-containers/skopeo/cmd/skopeo/utils.go`
- **Purpose:** Shared command infrastructure for flags, context builders, copy options, usage template, error helpers, and parsing utilities.
- **Important symbols/config:** `commandAction`, `noteCloseFailure`, image/global flag builders, `imageOptions.newSystemContext`, `imageDestOptions.newSystemContext`, `sharedCopyOptions.copyOptions`, `parseManifestFormat`, `promptForPassphrase`.
- **Dependencies:** cobra/pflag, containers/image types/copy/signing/compression modules, sigstore/sequoia helpers, terminal package.
- **Integration role:** Core plumbing used across nearly all commands; centralizes auth/TLS precedence and signing option semantics.
- **Risks/study notes:** High coupling file; small changes can affect many commands. Deprecated TLS pathways remain for compatibility. Copy-signing setup has nuanced passphrase behavior and mutual-exclusion rules.

### FILE: `sources/virtualization-containers/skopeo/cmd/skopeo/utils_nosequoia_test.go`
- **Purpose:** Build-tag constant for non-sequoia builds.
- **Important symbols/config:** `buildWithSequoia = false`.
- **Dependencies:** build tags.
- **Integration role:** Enables conditional assertions in shared tests.
- **Risks/study notes:** Minimal; only compile-time behavior toggle.

### FILE: `sources/virtualization-containers/skopeo/cmd/skopeo/utils_sequoia_test.go`
- **Purpose:** Build-tag constant for sequoia-enabled builds.
- **Important symbols/config:** `buildWithSequoia = true`.
- **Dependencies:** build tags.
- **Integration role:** Complements non-sequoia variant for test branching.
- **Risks/study notes:** Minimal; compile-time toggle only.

### FILE: `sources/virtualization-containers/skopeo/cmd/skopeo/utils_test.go`
- **Purpose:** Extensive unit tests for shared utility behaviors and flag/context precedence.
- **Important symbols/config:** helpers `fakeGlobalOptions`, `fakeImageOptions`, `fakeImageDestOptions`, `fakeSharedCopyOptions`; tests for TLS precedence matrix, authfile override, creds validation, manifest format parsing, copy options.
- **Dependencies:** cobra/pflag parsing, testify, copy/types/manifest packages, local fixtures.
- **Integration role:** Regression safety net for command-wide option semantics, especially complex flag interactions.
- **Risks/study notes:** Large combinatorial TLS test is valuable but brittle if semantics intentionally shift; sigstore/sequoia paths are only partially covered and partially build-dependent.

