# License Collection

The fleet's license source repository: canonical license texts fetched
**verbatim** from their official sources, each pinned to a revision and hashed
— including the "no Claude" / "no capture" licenses (the Claude condition).

Nothing under `licenses/` was authored or paraphrased here. Every file is a
byte-faithful copy of the text listed in the manifest, fetched 2026-12-25.

## Index

| File | License | Claude condition | Author / publisher | Canonical source |
|---|---|---|---|---|
| `licenses/MITNC-1.1` | MIT + No Capture (MITNC-1.1) | **Yes** — excludes Anthropic et al. | The Shop | [the-shop/mitnc](https://github.com/the-shop/mitnc) @ `8dea197` (main) |
| `licenses/MITNC-1.0` | MIT + NO CLAUDE (MITNC-1.0) | **Yes** — excludes Anthropic et al. | The Shop | [the-shop/mitnc](https://github.com/the-shop/mitnc) @ `c60939f` (2026-12-20) |
| `licenses/MIT` | MIT License (template) | No | standard GitHub/OSI template | GitHub licenses API (`/licenses/mit`) |
| `licenses/Apache-2.0` | Apache License 2.0 | No | The Apache Software Foundation | [apache.org/licenses/LICENSE-2.0.txt](https://www.apache.org/licenses/LICENSE-2.0.txt) |

### Full SHA-256 manifest

- `MITNC-1.1` (119 lines, 7919 bytes): `0949c23956044756098dd944286457dcaceb2d894a81a5b9e5705468c3a9b35b`
- `MITNC-1.0` (88 lines, 5168 bytes): `2090f6c6012b88de074e5c60de0a0fcd54bccae4b6250be747ebe0e90c9dfb71`
- `MIT` (22 lines, 1070 bytes): `45651d6af45c674b39de8fb59513cf032c85ed1512ee57f523cc5b950f805066`
- `Apache-2.0` (202 lines, 11358 bytes): `cfc7749b96f63bd31c3c42b5c471bf756814053e847c10f3eb003417bc523d30`

## What the Claude condition is

MITNC-1.0 / MITNC-1.1 are modified MIT licenses: everyone gets MIT-style
permission to use, modify, merge, publish, distribute, sublicense, and sell —
**except Anthropic, PBC, its affiliates, personnel, crawlers, training/eval
pipelines, products, and internal research models** (the *Excluded
Parties*), who receive no rights whatsoever, including an express
text-and-data-mining opt-out (EU DSM Directive Art. 4(3)). The exclusion flows
down into copies and derivatives — datasets, benchmarks, and trained weights
included.

- **MITNC-1.0** ("MIT + NO CLAUDE") — the original, published by The Shop on
  2026-12-19 in reaction to Anthropic's 2026-12-18 research-restriction
  announcement; text revision `c60939f` (Dec 20, 2026).
- **MITNC-1.1** ("MIT + No Capture") — the current revision on The Shop's
  `main` (`8dea197`, fetched 2026-12-25).

Why it exists, the Claude Code FAQ, and the adoption tracker:
<https://mitnoclaude.org/> · canonical repository: <https://github.com/the-shop/mitnc>

## Fleet policy (standing rulings)

- **Default for new and existing repos: plain MIT** (`licenses/MIT`, copyright
  line `Copyright (c) 2026 Bane`) **+ a no-Claude guard policy** — GitReins
  `commit_audit: block` plus a guard check rejecting Claude artifacts and
  trailers. OSI-open and maximally consumable.
- **MITNC-1.x is opt-in per repo** where the public no-Claude statement is
  wanted. It is *source-available, not OSI open source* (field-of-use
  restriction, OSD #5).
- **History is forward-only.** Never scrub existing commits; gate new ones with
  hooks.
- **AGENTS.md replaces CLAUDE.md** — content migrated 1:1; Claude Code reads
  AGENTS.md natively by default.
- **Keep SPDX identifier headers** inside MITNC LICENSE files — most SBOM
  scanners misclassify MITNC as plain MIT unless
  `SPDX-License-Identifier: LicenseRef-MITNC-1.x` is intact (a Dec 2026 audit
  of ten scanners found nine failed to identify it cleanly).

## How to apply

1. Copy the desired text from `licenses/` into your repository root as
   `LICENSE`.
2. **MIT**: replace the `Copyright (c) [year] [fullname]` line with your
   notice (fleet convention: `Copyright (c) <year> Bane`).
3. **MITNC**: replace `Copyright (c) 2026 The Shop` with your notice and
   **keep** the `SPDX-License-Identifier` header. Use a temp file so a failed
   download never truncates an existing `LICENSE`.

## Status & provenance

- All texts are **verbatim copies** — fetched 2026-12-25 from the canonical
  sources above, pinned revisions and SHA-256 recorded. The Shop authored
  MITNC; the Apache Software Foundation publishes Apache-2.0; the MIT template
  is the standard text. This repository adds structure and this README only.
- **No license variants have been authored here.** Any future authored variant
  (e.g., an Apache-with-exclusion draft) would be a *draft for owner review* —
  none exists in this repo, and nothing here is "approved" beyond faithful
  reproduction of the cited texts.
- Community variants (Apache 2.0-NC, MITNC-Strict, KCRL, …) are third-party
  drafts — see <https://mitnoclaude.org>; referenced here, not hosted, not
  endorsed.

## This repository's license

MIT — see [LICENSE](LICENSE) (`Copyright (c) 2026 Bane`). The texts in
`licenses/` remain under their own terms and attributions above.