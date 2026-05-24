# Research: sources/security/openssl/demos/bio/client-conf.c

Source group: `group-026945-7b8842b1bfe5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/openssl/demos/bio/Makefile`
- **Purpose:** Local Unix-like build/run helper for BIO demo binaries.
- **Important symbols/config:** `TESTS` target list; `CFLAGS=-I../../include -g -Wall`; `LDFLAGS=-L../..`; `LDLIBS=-lssl -lcrypto`; `test` target is intentionally skipped.
- **Dependencies:** OpenSSL headers/libs from repository build output (`../../include`, `../..`), C compiler.
- **Integration role:** Parallel to OpenSSL’s main build metadata; useful for ad-hoc demo compilation outside full build system.
- **Risks:** Assumes local shared libs are loadable at runtime (`LD_LIBRARY_PATH` note); can accidentally link against system OpenSSL if paths/env are wrong.
- **Study notes:** Compare with `build.info` to see canonical project build wiring vs developer convenience build.

## `sources/security/openssl/demos/bio/README.txt`
- **Purpose:** Short orientation for BIO socket demos and SSL_CONF usage examples.
- **Important symbols/config:** Names `client-conf`, `server-conf`, `client-arg`, `client-conf` (likely duplicate mention; should include `server-arg`).
- **Dependencies:** Conceptual dependency on SSL_CONF API docs and the demo configs.
- **Integration role:** Entry-point doc for this demo folder.
- **Risks:** Minimal guidance; typo/duplication may confuse coverage of examples.
- **Study notes:** Treat as high-level intent only; behavior details are in source files and cnf files.

## `sources/security/openssl/demos/bio/accept.cnf`
- **Purpose:** File-driven TLS server configuration consumed by `server-conf`.
- **Important symbols/config:** `Port=4433`, `Curves`, `SignatureAlgorithms`, `Certificate`, `PrivateKey`, `ChainCAFile`, `VerifyCAFile`, `VerifyMode=Request`, `ClientCAFile`, `config_diagnostics=1`.
- **Dependencies:** SSL_CONF file-mode parser; cert/key assets (`server.pem`, `root.pem`).
- **Integration role:** Demonstrates declarative server policy + optional client cert request.
- **Risks:** Demo trust/cert files are test material; insecure for production. `config_diagnostics=1` can hard-fail on config issues (good for testing).
- **Study notes:** Good example of mapping SSL/TLS options into config rather than CLI flags.

## `sources/security/openssl/demos/bio/build.info`
- **Purpose:** OpenSSL-native build metadata for no-install demo programs.
- **Important symbols/config:** `PROGRAMS{noinst}=...`; per-program `INCLUDE`, `SOURCE`, `DEPEND=../../libcrypto ../../libssl`.
- **Dependencies:** OpenSSL unified build system conventions (`build.info` grammar).
- **Integration role:** Canonical build integration used by project build orchestration.
- **Risks:** Drift risk if kept inconsistent with `Makefile`/`descrip.mms`.
- **Study notes:** Useful reference for how OpenSSL declares small demo executables.

## `sources/security/openssl/demos/bio/client-arg.c`
- **Purpose:** TLS client using BIO connect + SSL_CONF command-line parsing.
- **Important symbols/config:** `SSL_CONF_cmd_argv`, app-specific `-connect`, `SSL_CONF_CTX_finish`, `BIO_new_ssl_connect`, `BIO_set_conn_hostname`.
- **Dependencies:** `libssl`, `libcrypto`, SSL_CONF subsystem.
- **Integration role:** Shows hybrid parsing: standard SSL options via SSL_CONF, app options manually.
- **Risks:** Comment acknowledges weak default trust posture if verify settings not tightened; sends plain HTTP request, minimal error recovery.
- **Study notes:** Good pattern for extensible CLI TLS clients without hardcoding every TLS option.

## `sources/security/openssl/demos/bio/client-conf.c`
- **Purpose:** TLS client configured from `connect.cnf` using OpenSSL CONF + SSL_CONF.
- **Important symbols/config:** `NCONF_load`, `NCONF_get_section("default")`, `SSL_CONF_cmd`, fallback handling for app option `Connect`.
- **Dependencies:** OpenSSL CONF API + SSL_CONF + BIO SSL connect.
- **Integration role:** Demonstrates file-based client TLS policy and endpoint selection.
- **Risks:** Unknown directives cause failure; similar trust caveat as `client-arg.c` unless verify paths/modes are explicitly set.
- **Study notes:** Shows separation between SSL_CONF-recognized keys and application-defined keys.

## `sources/security/openssl/demos/bio/cmod.cnf`
- **Purpose:** Config-module style setup for `server-cmod` via `CONF_modules_load_file`.
- **Important symbols/config:** module mapping `testapp = test_sect`; `ssl_conf = ssl_sect`; named profile `server = server_sect`; RSA/ECDSA cert bindings.
- **Dependencies:** OpenSSL config modules framework; files `server.pem`, `server-ec.pem`.
- **Integration role:** Demonstrates `SSL_CTX_config(ctx, "server")` profile application from module-driven config tree.
- **Risks:** Uses test certs and constrained demo crypto policy; not production baseline.
- **Study notes:** Useful to learn OpenSSL’s indirection model for reusable SSL profiles.

## `sources/security/openssl/demos/bio/connect.cnf`
- **Purpose:** Client config consumed by `client-conf`.
- **Important symbols/config:** `Connect=localhost:4433`, optional protocol controls, `Curves`, `SignatureAlgorithms`, `config_diagnostics`.
- **Dependencies:** CONF file parser + SSL_CONF file mode.
- **Integration role:** File-based equivalent to some CLI SSL options for client demo.
- **Risks:** No CA/verify directives here; trust behavior depends on defaults/other code.
- **Study notes:** Minimal example showing TLS tuning + endpoint in one file.

## `sources/security/openssl/demos/bio/descrip.mms`
- **Purpose:** OpenVMS MMS build description for demo executables.
- **Important symbols/config:** `SHARED=TRUE` toggle, `OPT` logical name, object-to-exe rule using options file, explicit source/object mappings.
- **Dependencies:** OpenVMS toolchain, logical names (`OPENSSL`, `OSSL$LIB*`), `shared.opt`/`static.opt`.
- **Integration role:** Platform-specific build path parallel to Unix Makefile/build.info.
- **Risks:** Environment assumptions are strict; missing logical definitions breaks build.
- **Study notes:** Shows legacy platform support strategy in OpenSSL demos.

## `sources/security/openssl/demos/bio/intca.pem`
- **Purpose:** Test intermediate CA certificate (PEM).
- **Important symbols/config:** X.509 cert blob only (no private key).
- **Dependencies:** Used as chain material in demo trust/cert chains.
- **Integration role:** Supports server cert chain composition and CA hierarchy examples.
- **Risks:** Test-only CA; should never be trusted in real environments.
- **Study notes:** Cross-check appears embedded in `server.pem` chain section.

## `sources/security/openssl/demos/bio/root.pem`
- **Purpose:** Test root CA certificate (PEM).
- **Important symbols/config:** Self-signed root cert content.
- **Dependencies:** Loaded by demos for trust (`VerifyCAFile`, `ChainCAFile`, client CA hints).
- **Integration role:** Anchor for local demo verification flows.
- **Risks:** Publicly bundled test root must not enter production trust stores.
- **Study notes:** Enables reproducible local TLS verification without system CAs.

## `sources/security/openssl/demos/bio/saccept.c`
- **Purpose:** Minimal blocking TLS accept/read server using BIO accept + SSL BIO.
- **Important symbols/config:** `CERT_FILE="server.pem"`, `BIO_new_accept`, `BIO_set_accept_bios`, loop with `BIO_pop` on EOF, SIGINT handling via `sigaction`.
- **Dependencies:** OpenSSL SSL/BIO APIs, test cert+key in `server.pem`.
- **Integration role:** Baseline server demo without SSL_CONF abstraction.
- **Risks:** Reads and prints only; no protocol response; basic error handling; test key material.
- **Study notes:** Clear demonstration of BIO accept lifecycle and connection reuse loop.

## `sources/security/openssl/demos/bio/sconnect.c`
- **Purpose:** Minimal TLS client over non-blocking BIO stack with retry loop.
- **Important symbols/config:** defaults `HOSTPORT`, `CAFILE`; `SSL_CTX_set_verify(SSL_VERIFY_PEER)`; `SSL_CTX_load_verify_locations`; `SSL_set1_dnsname` for hostname verification intent; `BIO_should_retry`.
- **Dependencies:** OpenSSL SSL/BIO + system sleep APIs.
- **Integration role:** Demonstrates explicit trust config and non-blocking read/write retries.
- **Risks:** Naive sleep-based retry loop (inefficient); sends fixed HTTP request; relies on provided CA file.
- **Study notes:** Valuable as compact sample of hostname + chain verification wiring.

## `sources/security/openssl/demos/bio/server-arg.c`
- **Purpose:** Blocking TLS server configured via SSL_CONF command-line options.
- **Important symbols/config:** `SSL_CONF_FLAG_SERVER`, `SSL_CONF_FLAG_CERTIFICATE`, app option `-port`, optional `ITERATE_CERTS` demo block.
- **Dependencies:** SSL_CONF CLI parser, BIO accept/SSL stack.
- **Integration role:** CLI-driven counterpart to file/module-driven server demos.
- **Risks:** Unknown args fail hard; demo loop prints input only; security posture depends on supplied args.
- **Study notes:** Good template for exposing OpenSSL TLS knobs to application CLI.

## `sources/security/openssl/demos/bio/server-cmod.c`
- **Purpose:** TLS server configured mainly by `SSL_CTX_config` + config modules.
- **Important symbols/config:** `CONF_modules_load_file("cmod.cnf","testapp",0)`, `SSL_CTX_config(ctx,"server")`.
- **Dependencies:** OpenSSL CONF modules, SSL_CTX config profiles, BIO accept stack.
- **Integration role:** Shows most declarative server setup among demos.
- **Risks:** Startup fully depends on config correctness; retry handling only partly robust.
- **Study notes:** Useful for understanding named SSL profiles reusable across apps.

## `sources/security/openssl/demos/bio/server-conf.c`
- **Purpose:** Blocking TLS server configured from `accept.cnf` through SSL_CONF file processing.
- **Important symbols/config:** `NCONF_load`, `SSL_CONF_FLAG_FILE`, fallback app key `Port`, `SSL_CONF_CTX_finish`.
- **Dependencies:** OpenSSL CONF + SSL_CONF + BIO accept.
- **Integration role:** Middle ground between CLI (`server-arg`) and module (`server-cmod`) config styles.
- **Risks:** Unknown keys cause errors; uses local test cert/key files from config.
- **Study notes:** Good example of iterating config section and delegating recognized keys to SSL_CONF.

## `sources/security/openssl/demos/bio/server-ec.pem`
- **Purpose:** ECDSA private key + certificate bundle for demo server.
- **Important symbols/config:** Contains both `PRIVATE KEY` and cert in one PEM.
- **Dependencies:** Referenced by `cmod.cnf` as `ECDSA.Certificate`.
- **Integration role:** Enables multi-certificate (RSA + ECDSA) server configuration demo.
- **Risks:** Private key is committed in repo (acceptable for tests only, dangerous if reused elsewhere).
- **Study notes:** Demonstrates OpenSSL’s support for algorithm-specific certificate assignments.

## `sources/security/openssl/demos/bio/server.pem`
- **Purpose:** RSA server cert chain plus RSA private key for demos.
- **Important symbols/config:** Includes leaf cert, intermediate cert, and `RSA PRIVATE KEY`.
- **Dependencies:** Used by `saccept`, `server-arg`, `server-conf`, and `cmod.cnf` (RSA path).
- **Integration role:** Single-file cert+key convenience for demo startup.
- **Risks:** Embedded private key; must remain strictly test-only. File mixes metadata lines and PEM blocks.
- **Study notes:** Handy for studying chain presentation and key/cert loading behavior.

## `sources/security/openssl/demos/bio/shared.opt`
- **Purpose:** OpenVMS linker options for shared OpenSSL libraries.
- **Important symbols/config:** `OSSL$LIBSSL_SHR/SHARE`, `OSSL$LIBCRYPTO_SHR/SHARE`.
- **Dependencies:** OpenVMS logical library names.
- **Integration role:** Selected by `descrip.mms` when `SHARED=TRUE`.
- **Risks:** Fails if logical names not defined by OpenSSL startup scripts.
- **Study notes:** Tiny but critical for VMS shared-link flow.

## `sources/security/openssl/demos/bio/static.opt`
- **Purpose:** OpenVMS linker options for static OpenSSL libraries.
- **Important symbols/config:** `OSSL$LIBSSL/LIB`, `OSSL$LIBCRYPTO/LIB`.
- **Dependencies:** OpenVMS static library logicals.
- **Integration role:** Selected by `descrip.mms` when `SHARED=FALSE`.
- **Risks:** Static linking assumptions may diverge from current platform defaults.
- **Study notes:** Complements `shared.opt` to demonstrate dual link modes on VMS.

