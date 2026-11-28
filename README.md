# SafeStack Project Public Keys

This repository maintains the root-signed Ed25519 public key registry for all repositories, projects, and release signers across the SafeStack ecosystem.

Private keys are stored offline and are never committed here.

---

## Canonical Authority & Governance

- **Root Canon:** [`safestack-canon`](https://github.com/kibernetinio-saugumo-sprendimai/safestack-canon) v1.0.0
- **Technical Canon:** [`safestack-technical-canon`](https://github.com/kibernetinio-saugumo-sprendimai/safestack-technical-canon) v1.0.0
- **Registry ID:** `3ce517eafe34ae00d0554e5a52a6c2ca`
- **Registry Schema:** `safestack.project-key-registry.v1`
- **Root Public Key (active from 2026-11-28):** `zkNqBEFDIvOx8iHRa8KxvzZnT7gNfHoiKeO7Rh3BS8s=` (SHA-256: `8c5bcec0457e900b101c1307ccc1121682d304adb02687512eed10b2feea61ee`)
- **Previous Root Public Key (REVOKED 2026-11-28):** `z8oMmyDuGRm4eqNiML6Av2B16GCNMcDOrpZJwaJGsgY=` (SHA-256: `939059e546cdcffd70773e110a7d29708a492878de0a1c6988f8162684066a86`)
- **Validation Status:** Enforced across all SafeStack nodes

> **Key Rotation Notice (2026-11-28):** The previous root key and all project keys `project-001` through `project-019` have been revoked and replaced by the new offline root key and active project keys `project-020` through `project-037`.

---

## Verification

The repository includes a self-contained, standalone verifier:

```bash
# Verify the root Ed25519 signature on the registry:
python3 key_registry.py verify --registry public-project-keys.json

# List all registered projects and fingerprints:
python3 key_registry.py list --registry public-project-keys.json

# Run automated integrity test:
python3 -m unittest test_registry.py
```

Release hash-manifest signing keys are documented separately in
[RELEASE_SIGNING_KEYS.md](RELEASE_SIGNING_KEYS.md). Those keys do not replace
the root signature on `public-project-keys.json`.

---

## Active Projects (2026-11-28 Rotation)

- `project-020` — `safestack-audit_system` — `kibernetinio-saugumo-sprendimai/safestack-audit_system` — `active` — fingerprint `ead49a594e21c334ee39f77a04dd021f2a0120a1431cb8a9f5a881d9ae2d0674`
- `project-021` — `.github` — `kibernetinio-saugumo-sprendimai/.github` — `active` — fingerprint `7a952b953acf31286091710a196a2c71b0702b58108f700c907ba7d44d465310`
- `project-022` — `AI-Tyreju-Komanda` — `kibernetinio-saugumo-sprendimai/AI-Tyreju-Komanda` — `active` — fingerprint `43a455fe5c4c574c517a9831253446409c7aea035db929346e5f1476e092146d`
- `project-023` — `freedom.manifesto.github.io` — `kibernetinio-saugumo-sprendimai/freedom.manifesto.github.io` — `active` — fingerprint `ad52182a98e946ec24082c1e016b06e2b6c41e8c8303a1278d41d9339f357033`
- `project-024` — `node-os` — `kibernetinio-saugumo-sprendimai/node-os` — `active` — fingerprint `02c972092b05f5b2078e33c5d85fca8aa1a5f5880cfbd56d64939f8f7bfd1520`
- `project-025` — `safestack-control-architecture` — `kibernetinio-saugumo-sprendimai/safestack-control-architecture` — `active` — fingerprint `b8c579e4bf78903135d1ce1e1907882c120e8563d36a7803761bbcdfcacab7f0`
- `project-026` — `safestack-OSINT` — `kibernetinio-saugumo-sprendimai/safestack-OSINT` — `active` — fingerprint `b0b5b3941e6f54ff530b5ae24c0ce4551c59c2aa26293ed58b9844ffc68bd27e`
- `project-027` — `safestack-Pi-5-VPN` — `kibernetinio-saugumo-sprendimai/safestack-Pi-5-VPN` — `active` — fingerprint `2f7cb03afa66df53afd574d2aa4ea1f298f5e8d715f4e850c1eabec4f6ce208f`
- `project-028` — `safestack-porfolio.github.io` — `kibernetinio-saugumo-sprendimai/safestack-porfolio.github.io` — `active` — fingerprint `ffe43780b3f5b1b36a8a5aa51f94e558113a7d48198dffcfce3b70d26def8026`
- `project-029` — `Safestack-Sentinel` — `kibernetinio-saugumo-sprendimai/Safestack-Sentinel` — `active` — fingerprint `acd8d1440f9f5b025a271290d08de8b76080b5b055db39185154029fcfe3f49c`
- `project-030` — `Safestack-suite` — `kibernetinio-saugumo-sprendimai/Safestack-suite` — `active` — fingerprint `0f20d790f5165234de5ac08977156e50fdd7c71825310e9996419a744d300fc5`
- `project-031` — `safestack-technical-canon` — `kibernetinio-saugumo-sprendimai/safestack-technical-canon` — `active` — fingerprint `d7b8a1b22b12140ba4b1307886027dab458c43f55c5bf92b920e69a70f681fc9`
- `project-032` — `safestack-validation-registry` — `kibernetinio-saugumo-sprendimai/safestack-validation-registry` — `active` — fingerprint `73e867114925187ecece3db6f7929e7c9a144c303fe9c3c1084be650a3ab5a21`
- `project-033` — `Safestack-Zero-Trust` — `kibernetinio-saugumo-sprendimai/Safestack-Zero-Trust` — `active` — fingerprint `627fa114c383361466331c6758881c0070ca64d3ee8837b923850d2b5f098a4f`
- `project-034` — `SafeStack-Zero-Trust-Platform` — `kibernetinio-saugumo-sprendimai/SafeStack-Zero-Trust-Platform` — `active` — fingerprint `5bb19c9efe6ef0bb7fbeb2f26aa98be0c37917a29102ba16af48d0ce9259a277`
- `project-035` — `safestack_registry` — `kibernetinio-saugumo-sprendimai/safestack_registry` — `active` — fingerprint `32106a54ef3bc654cef55455d4dae782c0f36a62e9caf836730e5dc5d1e409af`
- `project-036` — `telegram-ai-bot` — `kibernetinio-saugumo-sprendimai/telegram-ai-bot` — `active` — fingerprint `d7c440a5af1f6d61bf90f844eebef7bca1205251dc188fc8b9cb6772e1044afa`
- `project-037` — `Verification-artifacts` — `kibernetinio-saugumo-sprendimai/Verification-artifacts` — `active` — fingerprint `9ccc7f1f0d3c56fc737e1b87032fcf1151188229353cf88fff9b880ba532c85e`

## Revoked Projects

- `project-001` — `safestack-audit_system` — `kibernetinio-saugumo-sprendimai/safestack-audit_system` — `revoked` — fingerprint `b3b96eddf09a6315e369a1116860a60bb630d0a2fb1e8e3f855279dab90657d6`
- `project-002` — `.github` — `kibernetinio-saugumo-sprendimai/.github` — `revoked` — fingerprint `7356cddcfd1b95bcc8f6c047bac5a39540ab935e7ae729a93f5f07a688d9e9c9`
- `project-003` — `AI-Tyreju-Komanda` — `kibernetinio-saugumo-sprendimai/AI-Tyreju-Komanda` — `revoked` — fingerprint `976bbfa2154c9490e3355fa65c72ee66da3280df5a263d44559176856be5a73b`
- `project-004` — `freedom.manifesto.github.io` — `kibernetinio-saugumo-sprendimai/freedom.manifesto.github.io` — `revoked` — fingerprint `b35ba443839b05bf2467f9bc5faa84212000e9c6d4d6884224422ba38ce62dce`
- `project-005` — `node-os` — `kibernetinio-saugumo-sprendimai/node-os` — `revoked` — fingerprint `a89d861185c7603c0c01722150ee5ea6d61c5da94cabe99973baa41ab9a9c288`
- `project-006` — `safestack-control-architecture` — `kibernetinio-saugumo-sprendimai/safestack-control-architecture` — `revoked` — fingerprint `e91f92abe2e4ca9d4b65dd6c49e8230ff2d7266c0a6990d91e104628a89b6766`
- `project-007` — `safestack-OSINT` — `kibernetinio-saugumo-sprendimai/safestack-OSINT` — `revoked` — fingerprint `14b9409112c71047bfd52113fad265cf424cf6a99370d6cc874d7b238a5761e5`
- `project-008` — `safestack-Pi-5-VPN` — `kibernetinio-saugumo-sprendimai/safestack-Pi-5-VPN` — `revoked` — fingerprint `e795c0710150a79ca77ab281311c22fc5721c77fb26004663fa9a20ecb5cbde8`
- `project-009` — `safestack-porfolio.github.io` — `kibernetinio-saugumo-sprendimai/safestack-porfolio.github.io` — `revoked` — fingerprint `b2c9c2f917547b6ccd2fe75368fd1ffbff7cb8a5192a654ca264dd79ab7b9d48`
- `project-010` — `Safestack-Sentinel` — `kibernetinio-saugumo-sprendimai/Safestack-Sentinel` — `revoked` — fingerprint `e30339fea80a23031a9d4aa4524eced9294b8e81e120a425d1a7cc085cb43b0d`
- `project-011` — `Safestack-suite` — `kibernetinio-saugumo-sprendimai/Safestack-suite` — `revoked` — fingerprint `bc30f37a293c706be362e054c95079311664a52b4dc7c796f69fd8c410b62ea4`
- `project-012` — `safestack-technical-canon` — `kibernetinio-saugumo-sprendimai/safestack-technical-canon` — `revoked` — fingerprint `13034f6afa3a1f1d8db6d0cb9c5c83210d8f01a90036308dd8db5813e5e827e4`
- `project-013` — `safestack-validation-registry` — `kibernetinio-saugumo-sprendimai/safestack-validation-registry` — `revoked` — fingerprint `a3c6dd7cbcca31eb861a8de8dbe13f33fe21e59335c1f31388dbffb44ea1b141`
- `project-014` — `Safestack-Zero-Trust` — `kibernetinio-saugumo-sprendimai/Safestack-Zero-Trust` — `revoked` — fingerprint `8c7f6e91f092a482d3b250e97b8d5ea4302bc771b101346f8ba2d4ee460c7259`
- `project-015` — `SafeStack-Zero-Trust-Platform` — `kibernetinio-saugumo-sprendimai/SafeStack-Zero-Trust-Platform` — `revoked` — fingerprint `4e98805683fb2ee67bd33b84936d87dea526a9282efe88f7b82155e8aaea2d93`
- `project-016` — `safestack_registry` — `kibernetinio-saugumo-sprendimai/safestack_registry` — `revoked` — fingerprint `3db30310d17c06c6aba6e917c4c18356f2cd9af78922329578e66061249c1703`
- `project-017` — `telegram-ai-bot` — `kibernetinio-saugumo-sprendimai/telegram-ai-bot` — `revoked` — fingerprint `4b9047c2e2b13e78d758620557840e66a9cb4cc7def430fb79346f4742dc46d5`
- `project-018` — `Verification-artifacts` — `kibernetinio-saugumo-sprendimai/Verification-artifacts` — `revoked` — fingerprint `cf748daff8695375496791d67ca963e0add179e5065cbc50295fcce1b51bd6e4`
- `project-019` — `safestack-porfolio.github.io` — `kibernetinio-saugumo-sprendimai/safestack-porfolio.github.io` — `revoked` — fingerprint `9a80b6217b91a757254bb9b7e10559758c1e7f13b74b477c941efea9502f6ea2`

The registry is not trusted until its root signature verifies.
