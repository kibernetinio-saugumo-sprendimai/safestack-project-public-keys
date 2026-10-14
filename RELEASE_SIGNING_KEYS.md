# SafeStack release-signing keys

This file lists public SSH Ed25519 keys used to sign release hash manifests.
They are separate from the root-signed project identity registry in
`public-project-keys.json`.

## SafeStack Pi 5 VPN release key — active from 2026-10-14

- **Fingerprint:** `SHA256:4M3iJl8DNaGgqnDrKPaElv1/Fmsx1G2JRLEaaWgWkHg`
- **Algorithm:** SSH Ed25519
- **Purpose:** `safestack-Pi-5-VPN/release/safestack-pi5.sha256`
- **Public key:** [`release-signing/safestack-pi5-vpn-2026-10-14.pub`](release-signing/safestack-pi5-vpn-2026-10-14.pub)
- **Repository:** `kibernetinio-saugumo-sprendimai/safestack-Pi-5-VPN`
- **First signed commit:** [`82f0897400f9612753c35c201c45f226d29793ed`](https://github.com/kibernetinio-saugumo-sprendimai/safestack-Pi-5-VPN/commit/82f0897400f9612753c35c201c45f226d29793ed)

## Previous shared Pi 5 release key — historical / Freedom

- **Fingerprint:** `SHA256:6bUvQeyGzXxDIUMnUyIoJPRbEeX3khAhRmYycwmgJq4`
- **Algorithm:** SSH Ed25519
- **Purpose:** `safestack-Pi-5-VPN/release/safestack-pi5.sha256` and `safestack-PI5-VPN-Freedom/release/safestack-pi5.sha256`
- **Public key:** [`release-signing/safestack-pi5-2026.pub`](release-signing/safestack-pi5-2026.pub)
- **Repositories:**
  - `kibernetinio-saugumo-sprendimai/safestack-Pi-5-VPN`
  - `kibernetinio-saugumo-sprendimai/safestack-PI5-VPN-Freedom`

This key remains published to verify historical `safestack-Pi-5-VPN`
artifacts and current `safestack-PI5-VPN-Freedom` artifacts. It was superseded
for new `safestack-Pi-5-VPN` releases on 2026-10-14.

Matching private keys are stored outside this repository and are never committed here.
Verify a release with the public key and the repository's `VERIFY.md` procedure.
