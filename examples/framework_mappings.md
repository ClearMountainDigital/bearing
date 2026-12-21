# How the Bearing controls use public guidance

Center for Cyber Intelligence · Bearing 2.0.0-draft.1 · 21 December 2026

Use this guide to explain a control or examine a sample of work. The [AI Use Policy](../policy/AI-Use-Policy.md) sets the proposed rules for Bearing. [Appendix D](../appendices/appendix_d_resources.md) identifies each publication, the edition examined and limits on its use. The comparisons below establish neither equivalence nor compliance.

## How to read a comparison

1. Find the decision in the first column and open the linked Bearing control.
2. Read the cited passage with its scope. The middle column describes the public source. The last column shows how an adopting organization would apply Bearing.
3. Examine the [implementation records](../policy/Implementation-Records.md) for the task and version in question. Use the [assessment checklist](../appendices/appendix_b_assessment_checklist.md) to record what the evidence supports. A citation alone cannot demonstrate that a control operated.

## Before using a system

| Decision and Bearing control | What the public source addresses | What to check under Bearing |
| --- | --- | --- |
| [CTI-AI-1](../CTI-AI-1.md) · Who may use the system and for what purpose? | [NIST AI RMF 1.0](../appendices/appendix_d_resources.md#ai-risk-management), GOVERN 2.1–2.2 and MAP 2.1, covers roles, training and the particular tasks and methods used. [NIST SP 800-53](../appendices/appendix_d_resources.md#access-and-audit-records), AC-6, limits access to what a task needs. | Compare the approved use record with the active configuration. A tool approved to read and group reports must have no permission to publish them. Check the named users, training, permitted data and expiration date. |
| [CTI-AI-2](../CTI-AI-2.md) · Who could be harmed? | NIST AI RMF 1.0, MAP 5.1 and MEASURE 2.10–2.11, addresses the likelihood and size of impacts, privacy, fairness and bias. [ICD 203](../appendices/appendix_d_resources.md#analytic-standards) §D.5 addresses the relevance and accuracy of personal information. | Check why the task needs each personal detail. Remove unnecessary identifiers. If a name match could lead to someone being labeled a threat, require Consequential review and hold unsupported identification. |
| [CTI-AI-4](../CTI-AI-4.md) · Is this use fit for the task? | NIST AI RMF 1.0, MEASURE 2.3 and MANAGE 1.1, connects realistic performance checks to the decision to proceed. | Compare the evaluation record with the proposed language, data, tools and user population. An English summarization trial leaves translation performance untested. Keep translation outside the approval until separately evaluated and approved. |
| [CTI-AI-6](../CTI-AI-6.md) · Would the team catch a serious failure? | NIST AI RMF 1.0, MEASURE 2.1, 2.4 and MANAGE 2.4, covers test records, monitoring and stopping a system. The [NIST Generative AI Profile](../appendices/appendix_d_resources.md#ai-risk-management), MS-2.5-003, suggests checking generated citations in testing and monitoring. | Inspect the test inputs, expected result, actual result and decision. Include a fictional case where a real citation contradicts the generated summary. Check that staff can stop the affected workflow and that restart requires retesting and written approval. |

## While producing and releasing intelligence

| Decision and Bearing control | What the public source addresses | What to check under Bearing |
| --- | --- | --- |
| [CTI-AI-5](../CTI-AI-5.md) · Where did the claim originate? | [ICD 206 and ICS 206-01](../appendices/appendix_d_resources.md#source-traceability), §§D and F of the directive and §D.1–3 of the standard, address sourcing, retrieval and the relationship between a source and the service that delivered it. NIST SP 800-53, AU-9, protects audit information. | Follow one claim to the exact evidence version and passage. Group copies of the same original together. Check that only authorized staff can access or alter the audit trail. A protected record can still contain a false claim. |
| [CTI-AI-3](../CTI-AI-3.md) · Can a person defend the judgment? | [ICD 203](../appendices/appendix_d_resources.md#analytic-standards) §D.6.e(1)–(7) addresses source quality, uncertainty, assumptions, alternatives, implications, reasoning and changes in judgment. [ICD 505](../appendices/appendix_d_resources.md#ai-accountability-and-notice) §D.6 addresses human responsibility and the ability to reject AI findings. | Ask the analyst to explain contrary evidence and what would change the judgment. For Consequential work, inspect the independent review and confirm someone other than the author authorized the exact version and audience. |
| [CTI-AI-7](../CTI-AI-7.md) · What did recipients learn about the AI contribution or a later error? | ICD 505 §D.6.b addresses notice to recipients. NIST AI RMF 1.0, MANAGE 4.3, covers communicating and tracking errors and recovery. | Compare the delivered copy with the review record. Check for a safe notice when AI produced content or substantially shaped selection, meaning or judgment. If a correction was needed, trace affected versions, downstream products and recipients. |

## Worked comparison

A fictional analyst asks an approved system to group public reports for an internal brief. The system returns three articles as separate confirmations. Each quotes the same bulletin. A fourth report disputes the bulletin's date.

1. **Check the evidence.** Under CTI-AI-5, record the bulletin as the common origin. Trace the disputed date to the fourth report. Keep the publication date separate from the event date.
2. **Limit the judgment.** Under CTI-AI-3, a Standard brief can describe what the bulletin reported and explain the unresolved date. Withhold an unsupported conclusion about who was responsible. Making the team's own attribution would require independent underlying support and Consequential review.
3. **Tell the recipient.** Under CTI-AI-7, if AI grouping substantially shaped the selection, a suitable notice could read “AI grouped reports for review. An analyst traced three accounts to one bulletin. The event date remains disputed.” Record the release authority's decision for this version and audience.

The Bearing review categories, independent review triggers, approval period and review schedule are local policy choices. The cited publications do not establish that combination of rules. Check current requirements with the responsible authority before adopting them.
