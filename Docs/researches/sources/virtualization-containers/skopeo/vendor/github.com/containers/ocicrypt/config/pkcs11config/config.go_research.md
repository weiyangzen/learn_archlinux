# Research: sources/virtualization-containers/skopeo/vendor/github.com/containers/ocicrypt/config/pkcs11config/config.go

Source group: `group-037258-2c1cb7cd7b8d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/containers/ocicrypt/config/pkcs11config/config.go`

### Purpose
Provides PKCS#11 configuration loading for ocicrypt integration in vendored Skopeo code. It resolves config from env/user/system locations, parses YAML into `pkcs11.Pkcs11Config`, and exposes a user-facing getter.

### Important symbols and configuration
- `type OcicryptConfig`
  - YAML wrapper with `Pkcs11Config pkcs11.Pkcs11Config \`yaml:"pkcs11"\``.
- `const CONFIGFILE = "ocicrypt.conf"`
- `const ENVVARNAME = "OCICRYPT_CONFIG"`
- `parseConfigFile(filename string) (*OcicryptConfig, error)`
  - Missing file is treated as non-error (`nil, nil`).
- `getConfiguration()`
  - Lookup order:
    1. `OCICRYPT_CONFIG == "internal"` -> internal allow-all defaults
    2. `OCICRYPT_CONFIG` as explicit file path
    3. `${XDG_CONFIG_HOME}/ocicrypt.conf`
    4. `${HOME}/.config/ocicrypt.conf`
    5. `etc/ocicrypt.conf` (see risk note)
- `getDefaultCryptoConfigOpts()`
  - Builds YAML from `pkcs11.GetDefaultModuleDirectoriesYaml("")`, sets both:
    - `module-directories`
    - `allowed-module-paths`
  - Parses via `pkcs11.ParsePkcs11ConfigFile`.
- `GetUserPkcs11Config()`
  - Prints experimental warning and returns parsed config or error.

### Dependencies
- Standard lib: `os`, `path`, `fmt`, `errors`.
- External:
  - `github.com/containers/ocicrypt/crypto/pkcs11` (default dirs + PKCS#11 config parse/type).
  - `gopkg.in/yaml.v3` (YAML unmarshal).

### Integration role
Acts as the boundary between runtime environment/config files and cryptographic PKCS#11 policy used by ocicrypt operations. Upstream callers receive `*pkcs11.Pkcs11Config` without handling file search/parsing themselves.

### Risks / notable issues
- System fallback path likely incorrect: code uses `path.Join("etc", CONFIGFILE)` (relative) while comment says `/etc/...` (absolute). Can silently miss intended system config.
- `GetUserPkcs11Config` writes directly to stdout (`fmt.Print`), which can be noisy in library/CLI integration and hard to suppress.
- Returns error when no config found instead of silently using defaults; behavior depends on caller expectations.
- “internal” mode sets broad allow-all style defaults for discovered module dirs; security posture depends on trust in those directories.

### Study notes
- Confirm whether higher-level code expects hard failure on missing config or has fallback behavior.
- Check upstream/adjacent files for how `Pkcs11Config` fields are enforced (especially allowed module path checks).
- Validate whether relative `etc/ocicrypt.conf` is intentional for containerized/workdir-based deployment or a bug/regression.

