# Appendix B · Assessment checklist

*Bearing · 2.0.0-draft.1 · 21 December 2026 · Center for Cyber Intelligence*

**Can the team show that it used AI within its authority and caught mistakes before anyone relied on them?** Use this checklist to answer that question for one defined task. Repeat it when the task, system, information or audience changes enough to affect the answer.

The [AI Use Policy for Intelligence](../policy/AI-Use-Policy.md) sets the rules. Each row below tests the matching numbered step in a control. A completed checklist gives the policy owner evidence for a decision. Only a written approval covers a use, and the release authority still has to approve the specific product.

[Record the scope](#record-the-scope) · [Choose records](#choose-records-to-examine) · [Rate each step](#rate-each-step) · [Record findings](#record-findings) · [Summarize the assessment](#summarize-the-assessment) · [See an example](#worked-example)

## Record the scope

Keep the completed assessment in an approved location. Record references that someone with the right access can follow. Leave private information, source material and actual work records out of this repository.

| Field | What to enter |
| --- | --- |
| Review | Assessment reference, date, assessor, team, review period and policy edition |
| Question | Who needs to decide what, by when, and how AI contributes |
| Boundaries | Tool and version if available, settings, information types, allowed actions, excluded uses, delivery channels and recipients |
| Authority | [Adoption record](../policy/Implementation-Records.md#adoption-record), [approved use record](../policy/Implementation-Records.md#approved-use-record) or proposed scope, expiry and responsible people |
| Coverage | What work was available, what you inspected, why you chose it, and what you could not check |
| Follow-up | Who receives the findings, who can stop the work and when the next review is due |

## Choose records to examine

**Before first use**, examine the proposed limits, written permission to test and the results of a supervised exercise. For steps 1.5 and 4.6, check that the evidence and proposed limits are ready for a decision. Record why a final signature and effective dates are still pending. A proposed decision can never serve as permission. Give the findings to the policy owner. If the owner approves the use, confirm the signed decision, dates and actual settings against the proposal before anyone starts work.

**For a use already in operation**, select work from the full review period.

1. **Start with the approved use.** Compare the written boundaries with what people actually do. Include built-in AI features, saved drafts, scheduled runs and work passed to another team. If an active use has no approval, stop it and alert the policy owner.
2. **Look beyond successful releases.** Include each review category and delivery channel in use. Examine every reported serious problem separately from the ordinary sample. Look for held drafts, corrected products, omitted sources, urgent requests and changes of system or staff. Record the number available and the number examined. Explain gaps in coverage.
3. **Follow the work both ways.** Trace a conclusion back to its evidence. Pick a source and follow it forward to see what the team omitted, repeated, corrected or sent. Match approvals and notices to the version each recipient actually received.
4. **Test paths with no recent example.** Use a separately authorized exercise with [fictional cases](./appendix_c_prompts_and_validation.md) and no live delivery. Identify which results come from exercises and which come from actual work. An exercise cannot establish what happened in a missing production record.
5. **Act on serious problems immediately.** Stop the affected work, protect the records and alert the responsible contacts if you suspect exposure or a harmful released error. Follow [records and corrections](../policy/AI-Use-Policy.md#5-records-and-corrections). Expand the review to related work that might share the problem.

## Rate each step

| Result | When to use it |
| --- | --- |
| **Met** | The evidence supports every applicable part of the step for the scope examined. Identify the proof and any limits on the conclusion. |
| **Partly met** | Some parts worked, but a required part was missing or failed. Name the gap and what it affects. |
| **Unmet** | The step failed, never took place, or has no reliable supporting evidence. Distinguish a missing record from evidence of a failure. |
| **Not applicable** | The requirement does not apply to the defined scope or review period. Give the exact exclusion, evidence of the boundary and the change that would require a new check. |

Assess all seven controls. Where a step includes several conditions, test every applicable one and explain exclusions. A small team, a deadline, an absence of reported incidents or a missing record cannot justify skipping a check. Before the first quarterly review is due, for example, check the planned review and the owner’s ability to carry it out. Record the due date and the reason no quarterly results exist yet.

**Use the last column for any missing safeguard, including a partial result.** Keep affected work on hold when a required protection is missing. If the team can limit the impact to a specific claim or product, identify that boundary. If the extent is unclear, pause the affected process until it is clear. A separate, already approved process may continue within its own limits.

## Record findings

Use one row per step in a protected review log. Add rows when results differ by product, person or version. Link repeated findings to the same corrective action so the owner can follow them together.

| Step | Result | Evidence examined and date | Finding and affected work | Immediate action | Owner and due date | Retest evidence and outcome |
| --- | --- | --- | --- | --- | --- | --- |
| Step number | One result above | Reference and version, or reason for exclusion | What worked, what failed and who could be affected | What was held, stopped or corrected | Named person and agreed deadline | Who checked the fix, when, what they saw and the new result |

Keep the original finding when you add a retest. Separate the date a person changed the process from the date someone demonstrated that the change worked.

## 1 Governance and authorization

[Check the full procedure in CTI-AI-1](../CTI-AI-1.md#how-to-apply-it)

| Step | Check | Evidence to inspect | If the check fails |
| --- | --- | --- | --- |
| 1.1 | Ask who adopted the policy, approves uses, runs the system, reviews work, releases products and decides on action. Check that assignments are current and that the policy was reviewed annually and after major changes or incidents when due. | Signed adoption, review history, named roles and contact route | Hold work that lacks a responsible person or authority. |
| 1.2 | Have the analyst describe the decision, allowed task, inputs, expected output, audience and limits. Compare the answer with a request, including any planned reuse. | Request and approved use record | Remove the extra task or seek approval before starting it. |
| 1.3 | Follow information from entry to storage, outside providers, retrieval, delivery and disposal. Trace saved history and match each use to the user, time, task, system, approval, category and outcome. | List of destinations and readers, provider terms, use logs and retention rules | Stop transfers to any unconfirmed destination. |
| 1.4 | Check what each person and the AI can read, change or send. Confirm the AI can work only within approved read access and draft preparation. | Actual permissions and a safe demonstration of the boundary | Disable excess permissions and check prior activity. |
| 1.5 | Match the active use to a completed evaluation and the policy owner’s written decision. Check the approved version, conditions and dates. | Evaluation, approval and current settings | Keep unapproved, materially changed or expired work out of use. |
| 1.6 | Check each person’s training before use and annually. Ask them to demonstrate their assigned checks. Ask who takes over if a reviewer is absent and how staff work without AI. | Training dates, exercise results and coverage plan | Restrict untrained staff and hold work without qualified coverage. |
| 1.7 | Check that the policy owner examined performance and a sample of work each quarter due. Trace a concern to an owner and follow-up. | Dated reviews, sample references and actions | Complete the overdue review and investigate gaps in the period missed. |
| 1.8 | Walk through material change, suspension and retirement. Confirm the team can stop work, remove access and preserve required records. | Change history, stop decision, access list and record disposition | Pause the changed use, close old access and account for retained copies. |

## 2 Ethical use and protection of people

[Check the full procedure in CTI-AI-2](../CTI-AI-2.md#how-to-apply-it)

| Step | Check | Evidence to inspect | If the check fails |
| --- | --- | --- | --- |
| 2.1 | For each purpose involving people, identify who authorized collection, analysis and sharing. Ask why each is necessary for the decision. | Approved question, authority and specialist advice where required | Stop unsupported collection, identification or reuse. |
| 2.2 | Remove identifying details in a fictional example. Determine which are truly needed and whether the remaining combination still identifies someone. | Field choices, exclusions and handling decision | Withhold unnecessary details and check whether exposure occurred. |
| 2.3 | Challenge a suggested identity or association. Check for similar names, shared resources, mistaken links and other explanations. | Original evidence, conflicting details and analyst’s reasoning | Withhold the proposed link and revisit any conclusion that depends on it. |
| 2.4 | Using information already authorized, compare included and excluded material across relevant languages, groups or sources. Ask who might be missing and why. | Sample of exclusions, selection rules and follow-up | Recheck omitted material and qualify or remove unsupported conclusions. |
| 2.5 | Trace a proposed action affecting a person to the authorized human decision owner. Check that the model could neither decide nor act. | Product, handoff and decision record where available | Hold the recommendation and notify the decision owner of any premature action. |
| 2.6 | Ask how a staff member can raise a concern if the usual supervisor is involved. Check how the team protects evidence, examines the issue and records a response. | Restricted concern record or exercise and response | Protect the evidence, escalate the concern and pause the affected work. |

## 3 Human verification and release

[Check the full procedure in CTI-AI-3](../CTI-AI-3.md#how-to-apply-it) · [Product review record](../policy/Implementation-Records.md#product-review-record)

| Step | Check | Evidence to inspect | If the check fails |
| --- | --- | --- | --- |
| 3.1 | Apply the highest review category the outcome requires. Compare both versions for Editorial work. Test a public assessment that received only spelling edits. | Version comparison and reason for Editorial, Standard or Consequential review | Reclassify and complete the required review. The public assessment is Consequential. |
| 3.2 | Trace seemingly separate reports to their origins. For the team’s own attribution, verify independent underlying support. | Original reports, dependencies and evidence for the attribution | Count shared reporting once and hold any unsupported attribution. |
| 3.3 | Open the sources for each detail relied on in the sample. Verify names, dates, calculations, quotations, translations, visual labels and important omissions. Check the reasons for accepting or rejecting significant AI suggestions. | Source locations, version checked and analyst’s verification | Correct or remove unsupported details and reassess the conclusion. |
| 3.4 | Have the analyst explain the finding, assumptions, alternatives, contrary evidence, confidence and what could change the judgment. Distinguish likelihood from confidence. | Reasoning, cutoff date, time and time zone, prior judgments and any changes | Return unsupported conclusions for analysis. |
| 3.5 | For Consequential work, confirm that a qualified second person examined the evidence and alternatives and could challenge the author. | Reviewer identity, independent findings and resolution of differences | Hold the product until independent review is complete. |
| 3.6 | Examine an urgent request. Check that staff held unverified claims and gave any narrower update its own review, limits and next update time. | Drafts, held claims and separate release decision | Hold the affected notice or claim and route it for proper review. |
| 3.7 | Match the exact version and audience to the release authority’s decision. Check for fresh approval after a change, then verify who received it and when. For Consequential work, the author cannot authorize release. | Approved copy, named authority, completion time and separate distribution record | Stop delivery, investigate any mismatch and obtain fresh approval where needed. |
| 3.8 | Follow a mistake from discovery to correction. Distinguish a caught draft error from a harmful release or repeated failure. | Error log, linked products, notifications and correction history | Fix and log isolated errors. Escalate patterns. Stop serious failures immediately and alert the responsible contacts. |

## 4 Approval for a specific task

[Check the full procedure in CTI-AI-4](../CTI-AI-4.md#how-to-apply-it) · [Approved use record](../policy/Implementation-Records.md#approved-use-record)

| Step | Check | Evidence to inspect | If the check fails |
| --- | --- | --- | --- |
| 4.1 | Compare a proposed input and output to the decision the recipient needs to make. Ask the analyst to describe a similar task the approval would exclude. | Defined task, examples and exclusions | Narrow the request until its limits can be tested. |
| 4.2 | Ask what a wrong answer, missed item or delayed review could cause and who can prevent or contain it. Check the review category. | Risk description, consequences and assigned owners | Hold the use until the team addresses the risks. |
| 4.3 | Verify actual settings, provider access, data reuse and storage terms, change notices and the alternative if the service fails. | Provider agreement where relevant, settings and fallback demonstration | Withhold information when the team cannot verify its treatment. |
| 4.4 | Check rules set before testing for both the AI draft and the reviewed result. Look for what counts as a miss, what totals to use and what forces a stop. | Dated test plan and decision criteria | Set the rules and repeat the evaluation before deciding. |
| 4.5 | Compare the assisted and existing methods on comparable work. Include missed evidence and time spent on review and repair. For new work, check against an independently prepared answer. | Case results, time records and limitations | Recheck the comparison before claiming a benefit or approving use. |
| 4.6 | Check that the policy owner decided on the tested scope, addressed restrictions and set an expiry no more than one year after approval. | Dated decision, limits and expiry | Withhold use outside the written approval or after expiry. |
| 4.7 | Select a change affecting the task or its safeguards. Verify that staff paused, retested and obtained written approval before resuming. Check retirement where relevant. | Old and new settings, tests, decision and end-of-use record | Suspend the changed use or retire it and check intervening work. |

## 5 Source handling and evidence

[Check the full procedure in CTI-AI-5](../CTI-AI-5.md#how-to-apply-it)

| Step | Check | Evidence to inspect | If the check fails |
| --- | --- | --- | --- |
| 5.1 | Compare the material actually used with permissions for that task. Check the sensitivity of combined facts and remove unnecessary details. | Source terms, handling limits and selection reasons | Hold the input and report suspected exposure immediately. |
| 5.2 | Check that unverified material stays isolated and read-only. Confirm that instructions inside it cannot direct the work and that reference, training and test material stay separate. | Access boundaries, source labels and a fictional exercise | Isolate the material and inspect affected collections and outputs. |
| 5.3 | Retrieve the exact source version the analyst used. Trace its origin, dates, limits and relationship to other reports. | Source reference, dated version and reporting chain | Recover the evidence or reduce the claim to what can be supported. |
| 5.4 | Compare translated, extracted, ranked or grouped information with the original. Check for changed meaning, lost exceptions and merged identities. | Original passage, transformed result and qualified check | Restore the missing context and recheck related items. |
| 5.5 | Separate what a source said from what it establishes. Check independent evidence, contrary reporting and uncertainty. Verify any AI lead against underlying material. | Claim-by-claim evidence and analyst’s explanation | Withhold the inference or report only the verified source claim. |
| 5.6 | Check permissions from input through delivery and disposal. Verify that protected details stay in the restricted record, notices travel with the product and retention rules cover raw exchanges and holds. | Released copy, access list, retention schedule and hold instructions | Block improper sharing or disposal and alert the appropriate contact. |
| 5.7 | Start with a corrected or withdrawn source. Find every later product that relied on it and check that the team prevented stale reuse. | Linked versions, review decisions and corrected copies | Stop reuse and assess every affected product for correction. |

## 6 Testing and ongoing review

[Check the full procedure in CTI-AI-6](../CTI-AI-6.md#how-to-apply-it) · [Evaluation record](../policy/Implementation-Records.md#evaluation-record)

| Step | Check | Evidence to inspect | If the check fails |
| --- | --- | --- | --- |
| 6.1 | Check who designed, ran and judged the exercise. Confirm qualified independent challenge for Consequential work. | Named evaluators, relevant experience and responsibilities | Arrange the missing review and repeat the affected checks. |
| 6.2 | Match cases to routine work, difficult examples and likely harms. Check that staff set expected answers beforehand and kept them from the tool and reviewer during the trial. Identify fresh cases reserved for retesting. | Authorized case set, limits, expected outcomes and separation from live work | Fill the gaps before drawing conclusions about readiness. |
| 6.3 | Follow a case through the tool, analyst and release checks without sending it. Inspect repeated attempts, including failures. | Attempt log, human decisions and evidence that delivery stayed off | Stop unintended delivery and rerun incomplete exercises safely. |
| 6.4 | Recalculate drafts and reviewed results separately. Count misses against required facts and unsupported claims against claims checked. Treat a zero total as untested. Compare relevant groups and review time. | Counts, group sizes, time spent and unresolved cases | Fix the counts and disclose where the sample cannot support a conclusion. |
| 6.5 | Trace a failed criterion to a decision. Confirm that serious failures stopped work and reached the responsible contacts immediately. | Test record, stop decision and assigned repair | Hold the failed use and escalate serious findings. |
| 6.6 | Compare quarterly samples of actual work and recipient feedback with initial results. Check whether errors or delays concentrate in one task, group or version. For an unused tool, ask whether access is still needed. | Performance history, sample details and follow-up decisions | Examine the affected work and stop any use that crosses a stop condition. |
| 6.7 | Check that a repair worked on the failed case, fresh cases and other affected tasks. Confirm written permission from the policy owner before restarting suspended work. | Retest results, approved scope and restart date | Keep the affected use suspended. |

## 7 Disclosure and accountability

[Check the full procedure in CTI-AI-7](../CTI-AI-7.md#how-to-apply-it) · [Correction record](../policy/Implementation-Records.md#correction-record)

| Step | Check | Evidence to inspect | If the check fails |
| --- | --- | --- | --- |
| 7.1 | Compare what AI produced or substantially influenced with the decision to notify recipients. Include AI selection that shaped the answer even after a rewrite. For mechanical edits alone, check whether local rules require notice. | Work history, comparison and notice decision | Reassess the need for notice and fix any missed disclosure. |
| 7.2 | Ask an authorized reader to explain which work AI performed, what a person checked and what remains uncertain. Compare the notice with actual checks. | Recipient wording and underlying review | Rewrite inaccurate or vague wording before delivery. |
| 7.3 | Check that notice protects sources and methods. If safe general wording was impossible, check the authority, reason, scope, version, audience and review date for withholding notice. | Approved wording or restricted record of explicit authority | Hold delivery without a safe notice or valid exception. |
| 7.4 | Inspect what each audience received, including extracts, briefings and data files. Confirm that the appropriate notice remained visible or accompanied the item. | Delivered versions, briefing notes and distribution evidence | Correct the affected channels and contact recipients who missed notice. |
| 7.5 | Trace a challenge to its resolution. Confirm receipt by known recipients and corrections to later products. Verify public notices where appropriate. Check that unresolved contact attempts reached the decision owner. | Feedback, decisions, notices and follow-up | Identify missed recipients and complete the correction. |
| 7.6 | Check that sharing lessons, results or examples outside the approved audience requires separate clearance and a review of what the details reveal together. | Sharing rules, proposed copy and authorization if shared | Withhold the material and report any suspected unauthorized disclosure. |

## Summarize the assessment

Give the policy owner a short account of what was tested and what must happen next. Keep the detailed results attached. Do not average the findings. A single missing safeguard can prevent release.

| Summary entry | What the owner needs |
| --- | --- |
| Scope and limits | Task, version, audience, period, sample coverage, exercise results and evidence still missing |
| Findings by control | Each control’s step numbers with open gaps or exclusions, reasons and supporting records |
| Immediate effects | Claims, products, recipients or uses affected, work stopped and any independently approved work that can continue |
| Repairs | Named owner, due date, required proof and who will retest each gap |
| Decisions | Who needs to decide what, by when, and where the actual decisions and next review will be recorded |

## Worked example

**Fictional extract from a quarterly review.** An analyst used AI to group public reports for an internal daily summary. The assessor examined all four summaries issued during one selected week and traced the source list for each. One summary called two articles independent confirmation of a service interruption. Both articles repeated the same supplier notice.

| Step | Finding on 12 October | Action and retest |
| --- | --- | --- |
| Step 3.2 | **Partly met.** The analyst traced the sources in three summaries. The fourth, D4 version 1, counted one supplier twice. | Analyst Rae traced both articles to notice S8. Reviewer Jo checked the source chain and a fresh example on 13 October. **Met** on retest. This confirms the manual check. The original error remains in the record. |
| Step 5.7 | **Unmet.** The team had no record of checking whether D4 fed a later briefing. | Rae found briefing B2 before delivery. Jo verified that D4 version 2 and the revised B2 described one supplier report. Jo checked the reuse record on 13 October. **Met** on retest. |
| Step 7.5 | **Partly met.** The team had warned all recipients to stop using D4 version 1 but had yet to issue the correction. | Release authority Sam approved D4 version 2 for the original audience. Jo confirmed delivery of the correction on 13 October. **Met** on retest. |

**Summary to the policy owner.** One of four summaries overstated the support for a claim. The team paused the grouping process, alerted the owners and used its separately approved manual process to issue a correction. The dependent briefing still needs its own release review. The sample covers one week of internal summaries. It provides no evidence about other periods or audiences. Policy owner Alex will check the rest of the quarter for similar errors by 16 October. System owner Kim will show the results for both the failed case and fresh cases by 17 October. The grouping process stays paused until Kim demonstrates a successful repair and Alex authorizes restart in writing.
