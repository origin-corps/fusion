# Publication

This page is the documentation-set index for the project's
publishable artefacts. It deliberately contains no publication
build material:

- no PDF-build logs (`.log`, `.aux`, `.out`, `.toc` sidecars),
- no TeX sources (`.tex` trees),
- no generated proof renders or other build by-products.

That exclusion is an operator ruling for this documentation
programme: build material is removed from the documentation sets.
Reference drafts of the publication work live in the operator's
local snapshot outside the repository (the `_archive/_draft/`
tree: drafts, master plan, research index, operation-clean
documents, telemetry, and review tracking). This page is the
complete publication content of the documentation sets, by design.

## Artefact catalogue (statuses re-verified live before quoting)

| Artefact class | Intended form | Documentation stance |
|---|---|---|
| Long-form report | PDF with a DOCX twin from the same content blocks | A recorded programme goal in the plan record (research item R-17; exact-target decision D-31). Page counts are quoted only from a live check run for the occasion (`pdfinfo`-family tooling), never carried over from prose. Snapshot-era records already show target-versus-actual drift (266 versus 512 in older prose), which is exactly why counts need runs, not memory |
| Whitepaper | Designed cover plus body | Generator presence is a code fact; content completeness is a plan fact. Cite the plan record for state; no build pipeline is documented here |
| Theorem note | Short proof document | The theorems themselves are documented as mathematics in `../research-and-theorems/README.md`; typesetting artefacts are not |
| Submission package | Source plus bibliography as a submission artefact | Lives with the publication programme in the plan record (R-17 register home in the snapshot index), not in this documentation set |

## Why exclusion is the correct documentation posture

1. **Regenerable is not a record.** Logs, TeX trees, and proof
   renders are outputs of a build run. Describing them in
   documentation guarantees instant staleness: the next build
   changes them, the prose does not change with them.
2. **Claims need verifiers.** Exact-count publication claims
   historically carried exact-verifier requirements. Until a
   verification run exists with command and output, the honest
   sentence is the programme goal — targeted, recorded, owned —
   never a completion claim.
3. **Reference is not republication.** The snapshot archive holds
   older publishable drafts (architecture, whitepaper, theorem,
   proof-expansion, strategy, and programme documents, plus
   internal, module, and research subtrees). Under the
   copy-once archive rule they are reference-only: mined for
   facts, re-verified against live code, never silently promoted
   into living documentation.

## If publication work resumes

It re-enters through the plan record first: a task entry in the
grind tree, acceptance checks named in advance, artefacts produced
under the publication programme rather than under `docs/`, and a
verification run (exact page-count and content checks) whose
command and output can be quoted. Only then does it earn a summary
row on this page. Build logs and TeX sources stay out of the
documentation sets permanently, including after any resumption.

## What a reader should do instead

- For theorem content: `../research-and-theorems/README.md`.
- For programme state and targets: the plan record (presence
  re-checked per checkout; snapshot mirror
  `_archive/_draft/`), summarized in
  `../telemetry-and-planning/README.md`.
- For the historical artefact inventory: the superproject root
  `README.md` publication section, read as its dated refresh
  with counts re-verified before any number is reused.

## Detailed annex: artefact-by-artefact handling

| Artefact class | Where state lives | What this set asserts |
|---|---|---|
| Long-form report (PDF/DOCX programme) | Plan record (R-17, D-31 family) | Goal and handling rules only |
| Whitepaper | Plan record | Stance only; no build pipeline documented |
| Theorem note | Mathematics pages in this set | Theorems documented; typesetting excluded |
| Submission package | Plan record (R-17) | Register home only; not a docs deliverable |

## Exclusion list, exhaustive for this set

1. PDF-build logs of every flavor (compiler logs, backend logs).
2. TeX source trees, chapter files, style files, and macro files.
3. Sidecar files (`.aux`, `.out`, `.toc`, and their siblings).
4. Generated proof renders and page images.
5. Build-driver scripts whose only purpose is producing the
   excluded material, when described inside documentation sets.
6. Page images, contact sheets, and render galleries derived
   from builds.

Items 1–6 may exist in the operator snapshot as reference drafts.
Their existence there is not a documentation-set claim and does
not make them citable as current artefacts.

## Verification protocol for any future page-count claim

1. Name the exact artefact file produced by the named build.
2. Run the counting tool for that format in the same change.
3. Record command and observed output in the pull request.
4. State target versus observed as two separate numbers.
5. If they differ, report the shortfall honestly; a target met
   on paper only is a failed claim, not a softened paraphrase.
6. Update this page's catalogue row in the same change.

## Relationship to the exact-target ruling (D-31)

The snapshot decision heading records exact documentation targets
including a 512-page pair. Exactness is the point: an approximate
target cannot be verified. This set honors that ruling by
refusing to quote counts without runs, which is the documentation
side of the same discipline.

## Cross-reference closure

Research register (R-17): `../research-and-theorems/README.md`.
Theorems: `../research-and-theorems/README.md`. Decisions digest
(D-31): `../decisions-and-rules/README.md`. Telemetry presence
caveat: `../telemetry-and-planning/README.md`.

## Detailed annex 2: exclusion compliance checklist

- [ ] No `.log`, `.aux`, `.out`, or `.toc` content described.
- [ ] No TeX source, chapter file, or macro file described.
- [ ] No generated render or page image referenced as evidence.
- [ ] Page counts, if ever quoted, carry run provenance.
- [ ] Programme goals labeled goals, never completions.
- [ ] Snapshot drafts cited as snapshot provenance only.

## Cross-reference closure (annex 2)

Research: `../research-and-theorems/README.md`. Decisions:
`../decisions-and-rules/README.md`. Telemetry presence rules:
`../telemetry-and-planning/README.md`. Reference:
`../reference/README.md`.
