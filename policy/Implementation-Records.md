# Records for an AI-assisted intelligence workflow

These five forms put the [AI Use Policy for Intelligence](AI-Use-Policy.md) into practice. Keep completed records in the protected system your organization designates. Never place real sources, names, approvals, conversations or incident details in a public issue, pull request or example.

A team can use existing forms when they capture the same decisions. Assign each record a short reference. Use that reference to connect the records below. Record dates, times and time zones. Keep the prior version when a decision changes. Leave a required decision open when evidence is missing and hold the work it affects.

| When | Record | Who decides |
| --- | --- | --- |
| The organization chooses its rules | [Adoption](#adoption-record) | Authorized official |
| A team asks to perform a task | [Approved use](#approved-use-record) | Policy owner, after evaluation |
| A team tries or changes a system | [Evaluation](#evaluation-record) | System owner documents results. Policy owner decides what they permit. |
| An analyst uses AI or sends work | [Product review](#product-review-record) | Analyst, required reviewers and release authority |
| A problem emerges | [Correction](#correction-record) | Release authority corrects the product. Policy owner decides on restart. |

Use the [fictional example](../examples/implementation/README.md) to see how the records fit together. Empty fields below are intentional. The notes in the middle column explain what the responsible person must supply.

---

## Adoption record

The adopting official establishes who has authority before the first operational approval. Reference restricted directories by location. A publicly shared summary must leave private contact details out.

| Field | What to enter | Local entry |
| --- | --- | --- |
| Decision | Record number, organization, covered units, policy edition, local instructions, effective date and replacement history | |
| Governing rules | Applicable rules, contracts, source restrictions and exact editions. Who resolved conflicts, when and how? | |
| Responsible people | Policy owner, system owner, analysts, release authorities, decision owners, authorized substitutes and limits on combining duties | |
| Independent review | Qualifications, roster, availability, route for disagreement and who must wait if no reviewer is available | |
| Safeguards | Security, privacy, legal and records contacts, reporting channel, alternate channel, required reporting times and a way to raise concerns outside the reporting line | |
| Records | Approved locations, who may view and change them, schedules for each record, preservation holds, disposal and provider copies | |
| Readiness | Training evidence, next annual training dates, access removal and backup manual process | |
| Oversight | Next quarterly review, next annual policy review, event triggers, who verifies corrective actions | |
| Authority | Adopting official, decision, signature or equivalent approval, time and location of the current signed copy | |

**Before moving on**, ask a person covering the next shift to find the current policy, stop a questionable use and reach a duty contact. Fix any gap. Adoption alone approves no tool.

---

## Approved use record

Open a request before testing. Get written permission from the policy owner for a limited exercise, naming trained staff, the test setup, permitted material, restrictions and expiry. Simulate delivery. Complete the decision only after the [evaluation](#evaluation-record) and [control assessment](../appendices/appendix_b_assessment_checklist.md). Keep a readable list of current approvals where staff can check it before starting.

| Field | What to enter | Local entry |
| --- | --- | --- |
| Request | Reference, adoption record, owner, decision to support, deadline, question, what AI will do and where it stops | |
| Boundaries | Permitted and excluded tasks, example of each, review categories, user roles, current training and authorized audience | |
| Exact setup | Account, service, feature, model and version where visible, settings, instruction version, connected sources, permissions and date verified | |
| Inputs and outputs | Allowed information and languages, restrictions on personal or partner material, protected details to remove, destination of drafts and final channel | |
| Information flow | Where data goes, who may see copies, location, service terms, provider access and reuse, retention, deletion, backup and cross-border decisions | |
| Failure and fallback | Likely errors, impact on people, how staff detect omissions, hard stops, who can stop the task and authorized alternative | |
| Evidence | Test authority, evaluation reference, assessment results, specialist findings, open limitations, remaining risks and reasons to accept or decline them | |
| Decision | Approve, decline or hold. Identify scope, conditions, policy owner, signature, effective time, expiry within one year and next quarterly review | |
| Later events | Changes, renewal, suspension, reinstatement or closure with reasons, decision maker, time and record of access changes | |

**Boundary check.** A team approved to compare two public notices receives a restricted attachment. Record the attachment as excluded. Keep it outside the AI task. A new request needs its own evaluation and written decision.

---

## Evaluation record

The people preparing expected answers should check them against the source material before looking at any AI result. Include cases where the right answer is to withhold a claim or stop work. Test the entire process, including what a busy reviewer sees.

| Field | What to enter | Local entry |
| --- | --- | --- |
| Scope | Request reference, reason for testing, who authorized the test, who ran it, independent participants, dates and proposed setup | |
| Comparison | Current manual result or independently checked answer, time required, normal workload and difficult cases represented | |
| Pass conditions | Unit of measurement, minimum acceptable results, how missing material is counted, errors that block use regardless of averages | |
| Selection | Origin and permission for test material, language and coverage, why cases fit the work, limits on what the trial can establish | |
| Results | Per-case log below, missed items, unsupported claims, review errors, actual time, differences between reviewers and unresolved risks | |
| Recovery | Evidence staff stopped affected processing, protected records, found downstream copies, reached simulated recipients and continued manually | |
| Conclusion | Recommended scope or hold, rationale, failed checks, fixes, owners, retest evidence and reference to the policy owner's decision | |

Repeat the next row for each case. Preserve the first failure alongside a later retest. Keep raw test exchanges only under the authorized records rules.

| Case and source | Expected before test | AI result | Human decision | Pass or fail and reason | Fix and retest |
| --- | --- | --- | --- | --- | --- |
|  |  |  |  |  |  |

**Example of a calculation.** A fictional trial includes 12 notices that require attention. AI finds 10 and misses 2. The analyst finds one of the missed notices during review. Report both results. The tool missed 2 of 12 and the finished process missed 1 of 12. If that last notice was a correction the plan required the team to catch, the test fails. [Practice cases](../appendices/appendix_c_prompts_and_validation.md) show other ways to test the process.

---

## Product review record

Keep a minimum log for every use, including discarded suggestions. A linked work record can cover repeated steps when each use remains traceable. For Editorial work, compare versions and record the result. Record and discard any unintended change. If it affected the work, use the higher review. Existing release requirements still apply.

| Time and user | Approved use and system | Work reference and task | Review category and reason | Check, result and destination |
| --- | --- | --- | --- | --- |
|  |  |  |  |  |

### For Standard and Consequential work

Record preparation separately from distribution. A held draft has a reason and no issuance time. An unreleased internal working draft can stay in the approved drafting area. Sharing a draft for someone to rely on requires the applicable release checks.

| Field | What to enter | Local entry |
| --- | --- | --- |
| Product | Product reference, version, question, recipient, decision, information cutoff with time zone, analyst, use log and approval | |
| AI contribution | Tasks performed, information selected or omitted, what was retained or rejected, changes and explanation | |
| Evidence | One row per claim below. Preserve source versions, restrictions, origin and what each can and cannot support. | |
| Judgment | Key assumptions, alternative explanation, contrary information, confidence and reasons, likelihood and period if relevant, gaps and change from previous assessment | |
| Verification | Analyst, checks performed, calculated values, visual comparisons, language or other specialist review, date and result | |
| Independent review | For Consequential work, qualified person other than the author, evidence examined, challenge, own conclusion, disagreement, how it was resolved and time. Otherwise record why independence was unnecessary. | |
| Notice | Exact recipient wording, location or oral delivery. If omitted, record why no trigger applied or identify the person permitting withholding, explicit authority, scope, reason and review date. | |
| Release | Approved, returned or held. Record decision maker, exact version, completion and approval times, audience, channel and conditions. Renew approval after changes to the version, audience or channel. | |
| Issuance | Who actually delivered what, to whom, how and when, including later redistribution and a route for corrections | |
| Follow-up | Decision owner, next information needed, review date, dependent products, recipient feedback and any correction reference | |

### Evidence for each claim

| Claim and type | Source and version | Passage, time and retrieval reference | Original observer and related copies | Limits, handling and verification decision |
| --- | --- | --- | --- | --- |
|  |  |  |  |  |

**Release check.** Can the analyst defend the main point with the tool closed? Can another authorized person find the evidence version, identify who signed off and reach known recipients or publish a correction where the original appeared? Resolve any gap before release. A completed report with no distribution is still unissued.

---

## Correction record

Use the [response rules](AI-Use-Policy.md#5-records-and-corrections) first. Never wait to finish a form before stopping an exposure or warning recipients. For an isolated error caught in an unreleased draft, record the correction and recheck in the product review. Escalate a pattern or serious failure even if no one received a report.

| Field | What to enter | Local entry |
| --- | --- | --- |
| Discovery | Event reference, discoverer, time, affected system and approval, first known issue, possible exposure and what is still unknown | |
| Immediate response | Work stopped, time, by whom, protected evidence location, notifications, acknowledgments and any applicable deadline | |
| Reach | Exact versions, affected claims, saved copies, oral briefings, reports based on them, people who received them and decisions that may need review | |
| Action | Hold, correction or withdrawal, replacement version, changed implications, responsible analyst and new review and release approvals | |
| Delivery | Recipient log below, dated public correction and proof of visibility if applicable, missing confirmations, escalation to decision owners and scheduled follow-up | |
| Cause | What failed, whether the source changed or AI introduced an error, protective steps that worked or failed and how recurrence will be detected | |
| Closure | Remaining uncertainty, task owner, deadlines, verification of fixes, retest reference, written restart decision if suspended and closure time | |

| Audience or receiving system | Original version and time | Warning or replacement sent | Receipt and downstream correction confirmed | Remaining action and owner |
| --- | --- | --- | --- | --- |
|  |  |  |  |  |

**Example recipient message.** “Please stop using the West region reference in the 08:20 UTC desk note of 5 February. The supplier corrected the affected region to North at 08:42 UTC. The notice still describes a possible delay. Replace the quotation in your handover and confirm receipt.”

Check whether the corrected source changes earlier judgments. A supplier updating a notice and a tool inventing a passage call for different remedies. Preserve both the original record and the explanation for the change.
