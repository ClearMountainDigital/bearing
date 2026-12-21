# CTI-AI-1 Governance and authorization

*Bearing · 2.0.0-draft.1 · 21 December 2026 · Center for Cyber Intelligence*

## Rule

An organization must adopt its policy in writing before relying on it. A named policy owner must then approve each proposed use of artificial intelligence (AI) within a defined scope. An approval lasts at most one year. If the team cannot match the work to a current approval, it must use a permitted manual process or wait.

This rule covers a feature built into an existing application, a model running on a local computer, a service used with public information and a system that performs several steps for an analyst. A software purchase, a successful demonstration or access to a tool does not authorize intelligence work.

## Why it matters

A service approved to group public articles might also be able to read internal case notes or send a digest. Each change alters who can see information and what could happen without a person checking it. A usable approval lets the next analyst on shift tell which work can proceed and who can stop it.

## How to apply it

**1.1** **Assign local authority.** The organization signs the [adoption record](policy/Implementation-Records.md#adoption-record). Identify the policy version, work covered, effective date, governing instructions and people responsible. Record how to reach them during the shifts when the use is allowed. Resolve conflicts with applicable authorities before work begins. Adopting the policy alone authorizes no systems. Set the next policy review date. Review the policy annually and after significant changes or incidents. Record what changed, why and who approved it.

| Role | Decision or duty | What another person should be able to find |
| --- | --- | --- |
| Policy owner | Approve, renew, suspend, reinstate or end a use. Decide whether remaining risk is acceptable within existing authority. | Signed decisions, scope, reasons, expiry and conditions |
| System owner | Configure access, keep required records, monitor performance, run tests and stop affected processing. | Current settings, test results, change history and a way to stop work |
| Analyst | Check information, own the judgment, explain uncertainty and flag problems. | Verification notes and support for the released claims |
| Independent reviewer | Examine consequential work as a qualified second person who did not author it. | Independent findings, challenges and how objections were resolved |
| Release authority | Decide whether a particular version can go to specified recipients. | Approval tied to that version and audience |
| Decision owner | Decide whether to act under separate authority. | The decision and authority for any action outside intelligence production |
| Security, privacy, records and legal contacts | Resolve questions about access, personal information, preservation, disclosure and authority within their respective duties. | Contact routes and any conditions attached to the use |

A small team may combine duties when the required independence survives. For Consequential work the author cannot be the independent reviewer or release authority. A designated independent reviewer may also authorize release. A model cannot fill any of these roles. If qualified coverage is unavailable, hold the affected work.

**1.2** **Define the task.** The analyst and system owner describe the intelligence question, the permitted starting material, the exact work AI may perform, the expected result, its audience and where it must stop. Identify the decision the work will inform, the deadline and any later work a person must do. Cover feedback and reuse, including whether previous drafts will be searched again. List prohibited extensions explicitly so staff can recognize a change in scope.

A useful description is specific enough for a substitute analyst to follow. For example, an illustrative request might read, “Group the public bulletins in the approved daily folder by subject. Place proposed groups in the duty analyst’s draft area. Preserve the original list. The analyst checks for missed items before selecting material for the internal brief.” Sending the brief and searching new collections fall outside that request.

**1.3** **Trace the information flow.** The system owner walks through a representative item from entry to disposal. Name every place that may receive a copy, including search services, file previews, connected applications, saved conversations, temporary storage, monitoring records, backups and vendor support. Identify who can see each copy, where it goes, whether anyone may reuse it, how long it stays and how restrictions follow it.

- Check whether the question, filenames or combination of public facts reveals an internal priority, customer, identity or investigation. Apply the restrictions required for the information as combined.
- Confirm that the specific environment may handle the material, its markings and any restrictions on onward sharing. A local installation does not establish permission to process sensitive or classified information.
- Resolve unclear provider access, geographic transfers, retention, training reuse and partner restrictions with the responsible contacts. Do not submit the information while a relevant condition is unknown.
- If an approved process requires less data, remove the extra fields before submission. Check what the system actually receives, including automatically attached context.

**1.4** **Set permissions.** The system owner limits the system to the approved sources, actions and destination. Allow only bounded, read-only collection and preparation of drafts within the authorization. The system may stage a proposed entry for a person to assess. It must not change a record of fact, create new tasking, contact recipients, release intelligence or initiate action. Instructions found inside retrieved material cannot change these limits.

In a separately authorized test setting, use an account with ordinary staff permissions and a harmless test item to confirm what the feature can read and where a result appears. Check that an unauthorized destination is unavailable and that a person can stop processing. A written instruction to the model is insufficient if the application still allows the prohibited action. If the boundary cannot be enforced, narrow the setup or withhold approval.

**1.5** **Evaluate and approve the use.** Follow [CTI-AI-4](CTI-AI-4.md) and [CTI-AI-6](CTI-AI-6.md). Review evidence for the actual task, system settings, information, permissions and expected conditions. Consider what happens when the system misses an item, changes its meaning or becomes unavailable. Record unresolved limitations and the manual alternative. Check all seven controls using the [assessment checklist](appendices/appendix_b_assessment_checklist.md). Resolve any failed requirement before approval.

The policy owner signs the [approved use record](policy/Implementation-Records.md#approved-use-record), giving the decision, scope, required reviews, operating conditions and an expiry within one year. Make the current record and its limits available to users before use. Keep superseded decisions identifiable. Before starting work, the analyst checks that the task, configuration, information, permissions, destination, recipients and date all fit. A mismatch means stop and refer the proposed change to the owner.

**1.6** **Train staff and plan coverage.** Before granting access and annually thereafter, ensure each person can perform the duties assigned. Have analysts locate a current approval, identify information outside it, trace a claim to its source and stop a doubtful release. Have reviewers challenge a plausible but unsupported conclusion. Have system owners show how to stop the workflow and preserve the required records. Have release authorities distinguish approval of a tool from approval of a product.

Record who completed each exercise, any gap and how it was resolved. Withhold the affected duty until the person can perform it. On transfer or departure, remove obsolete access and hand over current approvals, limitations, pending corrections and review dates to an authorized replacement. Keep a current manual procedure for periods when the service or qualified staff are unavailable.

**1.7** **Review performance quarterly.** The policy owner examines results and samples actual work with the system owner. Include routine and Consequential work where available, rejected drafts, items excluded by ranking, delays, recipient feedback and corrections. Record the period, population, selection method, sample size and missing records. Follow a selected item from authorized input to the version delivered. Look for gaps a count of completed reviews would conceal.

Compare observed errors with the limits set for that use. Report how often unsupported claims survived review, required approvals were missing or relevant material was omitted. Show the count examined alongside each count of failures. Explain any change in the mix of tasks before drawing a trend. Where there was no activity, record that fact and check whether access remains necessary. Assign corrective work to a person, set a follow-up date and verify completion. Serious failures require immediate action between reviews.

**1.8** **Manage change, suspension and retirement.** Pause the affected use when a material change could alter reliability, access, retention, audience or consequences. Examples include a different model, new data source, changed provider terms, expanded permissions, a different analytical purpose or a newly automated step. The system owner documents the change and repeats the relevant evaluations. The policy owner must approve the changed use in writing before it resumes.

For a serious failure or suspected exposure, stop the affected work immediately, alert the responsible contacts and preserve authorized records. Trace any dependent products and follow [CTI-AI-3](CTI-AI-3.md) and [CTI-AI-7](CTI-AI-7.md) for corrections. Resolve the cause, retest and obtain written reinstatement. Neither a service restart nor the passage of time restores authorization.

Before renewal, revisit the need, recent performance, unresolved issues and current conditions. If expired, suspended or retired, block further use under that approval. For retirement, remove connections and access, account for provider-held copies and apply the records schedule and any preservation holds. Keep the decision history for as long as required.

## What to keep

Keep a protected link between the signed adoption decision, the approved use, its evaluation, the people authorized to perform it and the products made under it. Record changes, training, quarterly findings, suspensions and restart decisions. Identify the authoritative copy and who can edit it. Use references to restricted records where possible.

For each use, record the user, time, task, approved system, approval reference, review category, outcome and destination. Retain raw prompts and outputs only when authorized and required by the applicable schedule or a preservation order. Suspend disposal under any applicable hold. If the service retains more information than permitted, resolve that issue before use.

## How to check it

| Ask the team to demonstrate | Evidence of a working control | If the check fails |
| --- | --- | --- |
| Find the approval behind a recent brief. | The actual configuration, inputs, audience, date and responsible people match the record. | Hold unmatched uses and examine affected products. |
| Walk through a proposed new data source. | The analyst recognizes the change and routes it for evaluation before use. | Restrict access to the existing scope and correct the approval process. |
| Explain who covers an absent reviewer. | A qualified independent person is available or the team can show how it holds the work. | Hold affected claims until the required review is available. |
| Show how a serious problem was resolved, using an exercise if necessary. | The team can stop processing, account for outputs and produce retest results and written permission to resume. | Keep the affected use paused until the gap is resolved. |

## Worked example

*Fictional exercise.* The morning team has approval to group public service bulletins in a private draft folder. The evening team wants to add a spreadsheet of customer reports. The spreadsheet contains names, locations and outage times.

The analyst finds that customer reports are absent from the approved use record and leaves the spreadsheet out. The system owner checks whether the proposed grouping would disclose which customers the team monitors. A privacy contact identifies a way to answer the question using regional counts. The team prepares a separate evaluation using invented records. Only the policy owner can authorize the revised scope after review. Until then, the original public-bulletin workflow may continue unchanged if its boundaries remain intact.

## Related guidance

- [Policy on authorization and data handling](policy/AI-Use-Policy.md#2-authorization-and-data-handling) and [oversight and adoption](policy/AI-Use-Policy.md#6-oversight-and-adoption)
- [Implementation records](policy/Implementation-Records.md) and [assessment checklist](appendices/appendix_b_assessment_checklist.md)
- [Framework mappings](examples/framework_mappings.md) and [primary references](appendices/appendix_d_resources.md)
