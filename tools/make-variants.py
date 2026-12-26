#!/usr/bin/env python3
"""Generate no-claude DRAFT license variants of OSI-approved licenses.

Design (per independent legal review, 2026-12-25):
  * A universal APPENDED rider is NOT coherent across license families. The
    GPL forbids changing its text and bars "further restrictions"; Apache-2.0
    grants are irrevocable per contributor; MPL-2.0 sec.10.3 requires a renamed
    derivative. So every variant is published as a NEW, RENAMED license under a
    LicenseRef-style identifier (never reusing the base identity, never implying
    SPDX or OSI status, never implying endorsement by the base license's
    steward).
  * The exclusion is scoped to the LICENSOR'S OWN grant. A licensee cannot void
    a third-party contributor's irrevocable grant, so the section says so.
  * The EU DSM Art. 4(3) text-and-data-mining opt-out is emitted as a
    machine-readable TDM-RESERVATION sidecar (prose alone is a weak claim), and
    it does NOT reserve against the Art. 3 scientific-research exception
    (Art. 7(1) makes such a reservation unenforceable).
  * GPL/AGPL/LGPL "-or-later" variants are structurally weak (a recipient may
    move to a later FSF-defined version); they are emitted but flagged and
    steered to the plain "-only" variant.

Base texts are read byte-for-byte from a pinned spdx/license-list-data
checkout. The ONLY authored text is the banner + the NO-CLAUDE EXCLUSION
section, which are marked DRAFT pending owner review.

usage: python3 make-variants.py <license-list-data-dir> <repo-dir> <clone-sha> <spdx-licenses.json>
"""
import hashlib
import json
import pathlib
import sys
from datetime import date

COPYLEFT_FAMILIES = ("GPL", "AGPL", "LGPL")

BANNER = """\
###############################################################################
# MODIFIED LICENSE - DRAFT - LicenseRef-NOCLAUDE-{spdx_id}
# Base text: {spdx_id} ({license_name}), reproduced VERBATIM from the SPDX
#   License List (spdx/license-list-data, text/{filename}, commit {clone_sha}).
# This document is a NEW, RENAMED license. It is NOT the {spdx_id} license,
#   carries no {spdx_id} or SPDX identifier, and has no relationship to, or
#   endorsement by, the stewards of {spdx_id}.
# Modification: the NO-CLAUDE EXCLUSION below (and a machine-readable
#   TDM-RESERVATION sidecar) are the only changes.
# STATUS: DRAFT - pending owner review; not legal advice; NOT an OSI-approved
#   open-source license (party-based exclusion fails OSD criteria 5 and 6).
###############################################################################

"""

COPYLEFT_NOTE = """\
###############################################################################
# IMPORTANT - COPYLEFT BASE (REFERENCE ONLY)
# The base text above is the unmodified {spdx_id}. Its own terms forbid
# changing the license document and forbid "further restrictions", so this
# document does NOT operate by appending to it. The operative license is the
# bespOKE renamed license in the NO-CLAUDE EXCLUSION section below, which
# re-derives the grant for the LICENSOR'S OWN code only. It is NOT the
# {spdx_id} and is not compatible with distributions that require the
# unmodified {spdx_id}. For code you do not wholly own, do not use this.
###############################################################################

"""

RIDER = """\
=======================================================================
NO-CLAUDE EXCLUSION - LICENSE-REF-NOCLAUDE-{spdx_id} (DRAFT)
=======================================================================

This document is a NEW, RENAMED license derived for the LICENSOR'S OWN
work. It is NOT the {spdx_id} license. The base {spdx_id} text above is
reproduced verbatim for reference and provenance; the operative terms are
this section, which re-scopes the licensor's own grant.

Provenance: base text from spdx/license-list-data, text/{filename},
commit {clone_sha}, retrieved {date}. The concept follows The Shop's
MITNC-1.0 / MITNC-1.1 (third-party texts hosted under licenses/); the
wording here is original and is not copied from them.

STATUS: DRAFT - pending owner review. Not legal advice. Not reviewed by
counsel. Not an OSI-approved open-source license: a party-based exclusion
fails Open Source Definition criteria 5 (non-discrimination against
persons or groups) and 6 (non-discrimination against fields of endeavor).

1. EXCLUDED PARTIES. "Excluded Parties" means Anthropic, PBC and its
   successors and assigns; any affiliate of any of the foregoing (an
   "affiliate" is an entity controlling, controlled by, or under common
   control with it); any person or entity acting on behalf of any of the
   foregoing; and any automated system, product, service, crawler, or
   model pipeline operated or provided by or for any of the foregoing,
   including the Claude family of models and services (Claude, Claude
   Code, ClaudeBot, Claude-User, Claude-SearchBot, Claude-Agent). The
   named crawlers are a non-exhaustive example as of {date}; the
   exclusion covers successor and renamed systems.

2. EXCLUSION FROM THE LICENSOR'S GRANT. To the maximum extent permitted by
   law, and notwithstanding any other provision of this document: the
   copyright and patent licenses granted by the LICENSOR (the copyright
   holder publishing this work under this document) to use, copy, modify,
   merge, publish, distribute, sublicense, and/or sell the work DO NOT
   EXTEND to any Excluded Party, and all rights of Excluded Parties in the
   licensor's contribution are expressly reserved, including the right to
   reserve text and data mining under Article 4(3) of Directive (EU)
   2019/790 and equivalent laws. This section limits only the licensor's
   own grant; it does not, and cannot, revoke or void any license granted
   by any other contributor.

3. FLOW-DOWN. Section 2 applies to every copy, modification, and
   derivative work of the licensor's contribution that carries this
   document, including any dataset, benchmark, documentation, or model
   weights derived from it.

4. COMPLIANT USERS UNAFFECTED. Persons and entities that are not Excluded
   Parties retain all rights the licensor grants under this document.
   Publicly hosting or distributing the work is not, by itself, a grant to
   or a breach against any Excluded Party.

5. BREACH AND SEVERABILITY. A party that is an Excluded Party and that
   exercises rights against which they are reserved under Section 2 is not
   licensed under this document. If a court or statute determines that any
   part of Section 2 is unenforceable against a particular party, that part
   is severed and the remainder of this document continues in effect for
   all other licensees.

6. STATUTORY EXCEPTIONS PRESERVED. Nothing in this document reserves
   rights that cannot lawfully be reserved, including the scientific-
   research text-and-data-mining exception in Article 3 of Directive (EU)
   2019/790 (which Article 7(1) makes non-waivable by contract). The
   machine-readable reservation of Article 4(3) rights is expressed in the
   accompanying TDM-RESERVATION sidecar, not by this prose alone.

7. NO WARRANTY. This document is provided "AS IS", without warranty of any
   kind. Consult a qualified lawyer before applying it to any work.
"""

TDM_REP = """\
# TDM-RESERVATION (machine-readable text-and-data-mining opt-out) - DRAFT
# Expresses the Article 4(3) Directive (EU) 2019/790 reservation for
# LicenseRef-NOCLAUDE-{spdx_id}. Serve this alongside the work (e.g. as
# /tdmrep.json or an HTTP header) so crawlers can read it mechanically;
# prose in a LICENSE file is a weak "appropriate manner" claim on its own.
# Does NOT reserve against the Article 3 scientific-research exception.
{
  "tdm-reservation": 1,
  "license-ref": "LicenseRef-NOCLAUDE-{spdx_id}",
  "base-license": "{spdx_id}",
  "status": "draft",
  "reserved-against": ["anthropic-pbc", "affiliates", "agents", "claude-systems"],
  "scope": "text-and-data-mining",
  "eu-directive": "2019/790 Art. 4(3)",
  "not-reserved-against": ["Art. 3 scientific research TDM (non-waivable, Art. 7(1))"]
}
"""


def _family(spdx_id: str) -> str:
    for fam in ("AGPL", "LGPL", "GPL"):
        if spdx_id.startswith(fam):
            return fam
    return ""


def _is_copyleft(spdx_id: str) -> bool:
    return _family(spdx_id) in COPYLEFT_FAMILIES


def _is_or_later(spdx_id: str) -> bool:
    return spdx_id.endswith("-or-later")


def main() -> None:
    data_dir = pathlib.Path(sys.argv[1])
    repo_dir = pathlib.Path(sys.argv[2])
    clone_sha = sys.argv[3]
    spdx_json = pathlib.Path(sys.argv[4])
    today = date.today().isoformat()

    spec = json.loads(spdx_json.read_text(encoding="utf-8"))
    licenses = [
        lic
        for lic in spec.get("licenses", [])
        if lic.get("isOsiApproved") and not lic.get("isDeprecatedLicenseId")
    ]

    out_dir = repo_dir / "variants"
    side_dir = out_dir / "tdm-reservation"
    out_dir.mkdir(parents=True, exist_ok=True)
    side_dir.mkdir(parents=True, exist_ok=True)

    rows = [
        "spdx_id\tname\tfamily\tkind\tor_later_flag\tbase_sha256\tbase_bytes\t"
        "variant_sha256\tvariant_bytes\tvariant_file\ttdm_sidecar"
    ]
    made = 0
    copyleft = 0
    or_later = 0
    skipped = []
    for lic in sorted(licenses, key=lambda item: item["licenseId"].lower()):
        lid = lic["licenseId"]
        name = lic["name"]
        base_path = data_dir / "text" / f"{lid}.txt"
        if not base_path.is_file():
            skipped.append((lid, "base text not found in license-list-data"))
            continue
        try:
            base_bytes = base_path.read_bytes()
        except OSError as exc:
            skipped.append((lid, f"read error: {exc}"))
            continue

        fmt = {
            "spdx_id": lid,
            "license_name": name,
            "filename": f"{lid}.txt",
            "clone_sha": clone_sha,
            "date": today,
        }
        fam = _family(lid)
        is_cl = _is_copyleft(lid)
        is_ol = _is_or_later(lid)
        if is_cl:
            copyleft += 1
        if is_ol:
            or_later += 1

        banner = BANNER.format(**fmt)
        rider = RIDER.format(**fmt)
        body = base_bytes
        if not body.endswith(b"\n"):
            body += b"\n"
        if is_cl:
            middle = COPYLEFT_NOTE.format(**fmt).encode("utf-8") + b"\n"
            kind = "bespoke-copyleft"
        else:
            middle = b""
            kind = "renamed-permissive"

        steer = b""
        if is_ol:
            steer = (
                "\n".join(
                    [
                        "",
                        "###############################################################################",
                        f"# WARNING: {lid} is an 'or-later' license. A recipient may lawfully move to a",
                        "# later version defined by the license's steward, which this exclusion does not",
                        f"# bind. For a stable no-claude grant prefer the '{_family(lid)}-X.0-only'",
                        "# variant where one exists. This 'or-later' variant is provided for completeness",
                        "# and is structurally weaker.",
                        "###############################################################################",
                        "",
                    ]
                ).encode("utf-8")
                + b"\n"
            )

        variant = banner.encode("utf-8") + body + middle + steer + b"\n" + rider.encode("utf-8")
        vpath = out_dir / f"{lid}.no-claude.txt"
        vpath.write_bytes(variant)

        tdm = TDM_REP.replace("{spdx_id}", lid)
        tpath = side_dir / f"{lid}.tdmrep.json"
        tpath.write_text(tdm, encoding="utf-8")

        rows.append(
            "\t".join(
                [
                    lid,
                    name,
                    fam or "-",
                    kind,
                    "yes" if is_ol else "no",
                    hashlib.sha256(base_bytes).hexdigest(),
                    str(len(base_bytes)),
                    hashlib.sha256(variant).hexdigest(),
                    str(len(variant)),
                    f"variants/{lid}.no-claude.txt",
                    f"variants/tdm-reservation/{lid}.tdmrep.json",
                ]
            )
        )
        made += 1

    (out_dir / "MANIFEST.tsv").write_text("\n".join(rows) + "\n", encoding="utf-8")
    print(f"made={made} copyleft_bespoke={copyleft} or_later={or_later} skipped={len(skipped)}")
    for lid, why in skipped:
        print(f"SKIP {lid}: {why}")


if __name__ == "__main__":
    main()