# From working draft to a reviewed edition

The [current draft](README.md) is ready for readers to challenge. Its exercises use invented information. The checks below describe how to decide whether to publish a reviewed edition. They do not report completed field trials or authorize anyone to use AI on operational material.

## Review plan

| Review | Who should lead it | Evidence needed to finish |
| --- | --- | --- |
| Editorial consistency | Maintainer | Check every changed rule against the policy, checklist, forms, examples and links. Save results against the exact revision. |
| Analyst trial | Analyst unfamiliar with the writing | Complete the [service desk exercise](examples/implementation/README.md) before reading the answer key. Explain what the evidence supports, what stays outside AI and which copies need a correction. |
| Independent challenge | Qualified reviewer who did not write the case | Read an [intelligence product](examples/Intelligence-Products.md) from its sources. Record a competing explanation, any missing evidence and whether the review decision was right. |
| Operational fit | Small team and shift supervisor | Walk through absent reviewers, high workload, a changed tool, a missing source and an urgent correction. Show that staff can narrow or hold a claim and continue permitted work. |
| Rights and records | People responsible for privacy, security, records, legal questions and distribution | Examine personal details, restricted reporting, provider copies, retention, disclosure and public reuse. Identify decisions that belong to the adopting organization. |
| Source review | Reviewer with access to the relevant editions | Check the [public references](appendices/appendix_d_resources.md). Record edition, passage, scope and status. Remove unsupported statements. Keep unverified external mappings out of the baseline. |
| Publication decision | Project owner | Resolve the [open questions](issues.md), review the exact proposed text and record approval, return for changes or defer. Confirm distribution rights before publishing an edition. |

### What to do with a failed trial

Record the case, expected decision, actual decision, why the difference matters and which sentence led the reader there. Correct the rule, then repeat the failed case with a fresh reader and a similar case where the opposite outcome is appropriate. Verify that the change did not create a new contradiction. Leave disagreements visible until the responsible person resolves them.

A public review record can contain the edition, review role, fictional case, conclusion and remaining limitation. Keep identifying, restricted or customer-specific detail in authorized records elsewhere.

## How earlier plans were handled

The 2025 roadmap listed possible releases and tools. This draft keeps the needs that an intelligence team can address directly.

| Earlier idea | Where it is addressed now |
| --- | --- |
| Acceptable use, model changes, vendor evaluation and training | [Policy](policy/AI-Use-Policy.md), [governance](CTI-AI-1.md), [task approval](CTI-AI-4.md) and [record forms](policy/Implementation-Records.md) |
| Additional controls for incident response, supplier risk and privacy | Incorporated into [protection of people](CTI-AI-2.md), [verification](CTI-AI-3.md), [provider checks](CTI-AI-4.md), [data handling](CTI-AI-5.md) and [correction](CTI-AI-7.md). No new control numbers are implied. |
| Validation library, scoring and audit tools | [Practice cases](appendices/appendix_c_prompts_and_validation.md), [testing procedure](CTI-AI-6.md), [evidence checklist](appendices/appendix_b_assessment_checklist.md) and [document checker](tools/check_framework.py). A good average cannot excuse a serious failure. |
| Transparency reports, ethics boards and public benchmarks | A protected way to question work, notices for recipients and separate clearance for wider publication. Local authorities choose their oversight structure. |
| Industry variants and technical integrations | Apply the common requirements to a defined task first. The project makes no claim to certify a sector, provider or integration. |

No delivery date is assigned to software integrations, accreditation, a certification program or additional standards mappings. A future proposal needs an identified user problem, evidence, a maintainer and a way to test whether the change helps.
