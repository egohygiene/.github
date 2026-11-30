# Identity release evidence (read-only, 2026-11-30)

Current source: [`a2cba4d853ce93fe24a12a01cfc37cf7d741cf40`](https://github.com/egohygiene/identity/tree/a2cba4d853ce93fe24a12a01cfc37cf7d741cf40). Native API pagination returned exactly two published releases: stable [v1.0.0](https://github.com/egohygiene/identity/releases/tag/v1.0.0) and v1.0.0-rc.2. The stable annotated tag object is `9540ad6076ccc34b6dbbafc0e2fc72ee6ad4d02f`, selecting `aaad8839104704cf57bfa846539b3b875421e03d`; GitHub reports the tag unsigned.

The stable release has exactly five assets. Every asset was downloaded through the native asset API and matched its recorded size and SHA-256. SHA256SUMS covers its four payloads. The tar contains only `identity`, byte-identical to the raw binary asset. This audit did not invoke that binary.

| Asset                                  | SHA-256                                                            |
| -------------------------------------- | ------------------------------------------------------------------ |
| identity                               | `eea5397c9bc4140210edc9a56c68679c89ddc496cf37aa207078719a3e93eac3` |
| identity-1.0.0-license-inventory.json  | `c23a221150d67b6a59317486b6ed33807db0484c2944e41e1bc5bc91754880ac` |
| identity-1.0.0-linux-x86_64-gnu.tar.gz | `f8a961790b959fc683b215729c20c743399c7b1d4d8aadf8b1a30e8c3663532a` |
| identity-v1.0.0.spdx.json              | `5fa29be2ffe3eb99c5afe474a0dce1888dc17eb517ddda25cde4901b1f2dc62c` |
| SHA256SUMS                             | `a7158de11c162c6e95750173eb850fcce03f5789d20272280bad6251a0a05c04` |

A native GitHub attestation bundle exists for the archive digest. Its decoded SLSA statement binds the archive to stable source `aaad883...` and [release run 33144742720](https://github.com/egohygiene/identity/actions/runs/33144742720). All six native run jobs report success, including the three source platform gates. This is historical release execution evidence. The cryptographic attestation/signing chain was not independently verified in this audit; checksums alone establish integrity, not publisher authenticity. The license inventory has 90 entries with no missing declared license and the SBOM identifies SPDX-2.3; neither grants artwork/font permissions.

The current main is 273 commits beyond stable while Cargo and renderer still say 1.0.0. The published binary does not inherit the later v1-init, nullable-guidance, recovery or native publication capabilities. No current native-v1 Brand Kit release asset, macOS/Windows binary or new version exists. Cargo still has publish=false; no crates.io release is implied.

A fresh public HTTP read of [site.json](https://identity.egohygiene.io/site.json) selects stable v1.0.0/aaad883. Its linked manifest hash matched, and the linked 74,949-byte [legacy public ZIP](https://identity.egohygiene.io/packages/identity-brand-kit-v1.0.0.zip) matched SHA-256 `fc98043b6629fa6b87f12613eeec80e6434c0cac10f7c75c91eeb2189db9f1e4`; all 31 inventoried files matched exact bytes/sizes. This proves public package integrity at observation, not native-v1 actual self-source, creative/legal approval, a new deployment or exercised rollback.

Use the existing #70/#80/#82/#88 engineering queues and #98/#116 acceptance queues. The [owner packet](https://github.com/egohygiene/identity/blob/a2cba4d853ce93fe24a12a01cfc37cf7d741cf40/docs/work/98/OWNER_PACKET.md) and [next release matrix](https://github.com/egohygiene/identity/blob/a2cba4d853ce93fe24a12a01cfc37cf7d741cf40/docs/releases/NEXT_RELEASE_MATRIX.md) already specify the finite next actions: actual governed self-source; final-source qualification; a reviewed immutable version/commit and qualified subset of platforms/channels; real release/site/rollback and contrasting consumer upgrade/drift/restore. v1.1.0 and broader packages remain proposals. #98/#116 stay open through the release evidence that completes them; zero open issues before release would create a cycle. No new ticket is needed for those gaps.
