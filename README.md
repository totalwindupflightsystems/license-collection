# License Collection — No-Claude Variants

**141 draft no-claude license variants**, one for every non-deprecated
OSI-approved license (SPDX v3.29.0 inventory; base texts pinned from
`spdx/license-list-data` @ `8ef412df`, retrieved 2026-12-25). Every file is a
**DRAFT pending owner review — not legal advice, and none is an OSI-approved
open-source license.**

## What these are

Each variant in [`variants/`](variants/) re-publishes one OSI license with a
**NO-CLAUDE exclusion**: Anthropic, PBC, its affiliates/successors/assigns,
agents, and Claude systems (ClaudeBot, Claude-User, Claude-SearchBot,
Claude-Agent and successors) receive **no license grant**, with an express
EU DSM Art. 4(3) text-and-data-mining reservation. The exclusion follows the
concept of The Shop's MITNC-1.0/MITNC-1.1 (hosted verbatim in
[`licenses/`](licenses/)); all variant wording here is original.

Three honest labels, per the license law:

1. **Renamed licenses, not riders.** Every variant is a *new, renamed* license
   (`LicenseRef-NOCLAUDE-<ID>`), never the base license with a sticker on it.
   A party exclusion fails OSI Open Source Definition criteria **5 and 6** —
   these are **source-available**, not open source, by definition.
2. **Only your own grant is excluded.** Section 2 of each variant limits the
   *licensor's* grant. No licensee can void a third-party contributor's
   irrevocable grant (Apache-2.0 §2; GPL contributor grants) — these licenses
   only work as intended on code you own or control.
3. **The TDM opt-out is machine-readable.** Each variant has a sidecar in
   [`variants/tdm-reservation/`](variants/tdm-reservation/) (TDMRep-style
   `tdm-reservation: 1`). Prose alone is a weak "appropriate manner" claim
   under Art. 4(3); serve the sidecar with the work. It deliberately does
   **not** reserve against Art. 3 scientific-research TDM (Art. 7(1) makes
   that reservation unenforceable).

## Family treatment (from independent legal review, 2026-12-25)

- **Permissive (MIT, BSD, ISC, Apache-2.0, MPL, …):** base text reproduced
  verbatim for provenance; the renamed NO-CLAUDE license section is the
  operative grant. Apache-2.0's irrevocable per-contributor grants cannot be
  undone — use on wholly-owned code.
- **Copyleft (GPL/AGPL/LGPL, 12 variants):** their texts forbid changing the
  license and forbid "further restrictions", so appending is voidable by any
  recipient. These are **bespoke renamed licenses** that re-derive the grant;
  marked *reference-only* against the GPL base. Not GPL; not compatible with
  distributions requiring unmodified GPL.
- **"-or-later" (6 variants):** structurally weak — recipients may move to a
  later steward-defined version. Emitted with a warning; prefer the `-only`
  variant.

## Index

- [`variants/MANIFEST.tsv`](variants/MANIFEST.tsv) — full inventory: SPDX ID,
  family, kind, base + variant SHA-256, byte counts, sidecar path.
- [`licenses/MITNC-1.0`](licenses/MITNC-1.0), [`licenses/MITNC-1.1`](licenses/MITNC-1.1)
  — The Shop's texts, verbatim, © The Shop (hash-verified against their pinned
  upstream commits).
- [`licenses/MIT`](licenses/MIT), [`licenses/Apache-2.0`](licenses/Apache-2.0)
  — unmodified reference copies.

## Reference text hashes

```
0949c23956044756098dd944286457dcaceb2d894a81a5b9e5705468c3a9b35b  licenses/MITNC-1.1
2090f6c6012b88de074e5c60de0a0fcd54bccae4b6250be747ebe0e90c9dfb71  licenses/MITNC-1.0
45651d6af45c674b39de8fb59513cf032c85ed1512ee57f523cc5b950f805066  licenses/MIT
cfc7749b96f63bd31c3c42b5c471bf756814053e847c10f3eb003417bc523d30  licenses/Apache-2.0
```

## Regenerating

```
python3 tools/make-variants.py <license-list-data-dir> . <clone-sha> <spdx-licenses.json>
```

Generator: [`tools/make-variants.py`](tools/make-variants.py). SPDX inputs:
[spdx.org/licenses/licenses.json](https://spdx.org/licenses/licenses.json)
(v3.29.0) + [spdx/license-list-data](https://github.com/spdx/license-list-data)
@ `8ef412df51e71cd92dafdf837676973375627222`. All 141 OSI-active base texts
are byte-identical between SPDX v3.29.0 and that main-branch pin (verified).

## This repository's license

MIT — see [LICENSE](LICENSE) (`Copyright (c) 2026 Bane`). The texts in
`licenses/` and `variants/` remain under their own terms and attributions. The
Shop authored the MITNC texts. Consult a lawyer before relying on any license
or changing an existing project's license, especially where other contributors
or third-party code are involved.
