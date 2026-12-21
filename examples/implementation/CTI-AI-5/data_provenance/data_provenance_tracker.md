# Trace a claim from the original notice to its correction

A reader asks, “Where did we get the word *West*?” The answer should lead to the exact text available when the report went out, even after the supplier changes its page. The same record should show which recipients need an update.

All names, documents and events in this exercise are fictional. The team works under [approval U-07](../../CTI-AI-1/policy_templates/acceptable_use_policy.md#the-approved-use). Times are in Coordinated Universal Time (UTC) on 5 February 2027.

## The three documents

These are the complete passages used in the exercise. The letters are short references to copies held in the fictional office's protected case file B-12. The number identifies the version. A later copy of the same page gets a new number.

**A-1 · Kestrel Post public service bulletin 41 · first paragraph**

> Since 07:50 UTC, weekly digest emails for West subscribers may arrive late. Sign-in remains available.

**B-1 · Dispatch Notes public newsletter · item 3**

> According to Kestrel Post bulletin 41, weekly digest emails may be delayed in the West region.

**C-1 · Internal service desk delivery check · entry 19**

> The East office test mailbox received its scheduled weekly digest at 08:10 UTC, the expected delivery time.

### What the analyst kept

Jo Ellis obtained the texts from the approved sources. The office permits protected copies for review. Where copying is restricted, record a permitted reference that lets an authorized reviewer retrieve the exact material. If that cannot be done, hold any claim that depends on it until the reviewer can check it.

| Record | Published or recorded | Collected and read by Jo | Origin and limitations | How it was used |
| --- | --- | --- | --- | --- |
| A-1 | 08:04 | 08:05 | Supplier describes its own service. It gives no delivery counts, cause or end time. | Public text sent for isolated comparison. It supports reporting the warning. |
| B-1 | 08:08 | 08:09 | Newsletter explicitly cites A-1. It supplies no separate measurement. | Public text sent for isolated comparison. It helps identify repeated reporting. |
| C-1 | 08:10 | 08:11 | Desk observed one mailbox in another office. Coverage is limited to one message. | Jo checked it manually inside the office. U-07 excludes this record from AI. |

Keep **event time** separate from **publication time**. The supplier reported a possible problem beginning at 07:50 and published the notice at 08:04. The analyst read it at 08:05. None of those times establishes when a particular customer received a message.

## What the evidence supports

A source family consists of accounts that depend on the same underlying information. For the West claim, A-1 and B-1 belong to one family. C-1 is independently observed but answers a different question. An independent observation can still be irrelevant to a particular conclusion.

| Proposed wording | Check against the records | Analyst's decision |
| --- | --- | --- |
| “The supplier warned of possible late delivery in West.” | A-1 says “may arrive late.” It describes only weekly digests. | Keep the attribution and possibility. Add the email type. |
| “Two independent sources confirmed delays.” | B-1 repeats A-1. Neither gives measured delays. | Remove both the count of independent confirmations and the claim that a delay occurred. |
| “The service is down.” | A-1 reports sign-in available and addresses one email type. | Remove. The material does not establish an outage. |
| “Delivery is normal elsewhere.” | C-1 covers one East mailbox. | Do not generalize. The test does not resolve conditions in West or other offices. |
| “A deliberate act caused it.” | No record addresses cause. A routine delivery problem could also explain the warning. | Omit any cause or attribution. A plausible alternative still needs evidence. |

Jo recorded the information cutoff as 08:15. That is the boundary of the reporting considered for this version. The analyst could have high confidence about the wording of A-1 because the original was available. Actual delivery in West remained unknown. The word “may” belongs to the supplier. Jo made no probability estimate.

### How to retrace the AI contribution

1. In case B-12, open use entry L-28 at 08:12. It identifies Jo, U-07, model Elm 3.1, settings S-04, comparison instructions version 2 and input versions A-1 and B-1. The task was to compare the two accounts.
2. Read Jo's verification note at 08:16. The draft comparison overstated independence and certainty. Jo checked the wording of both sources, rejected the outage description and checked C-1 separately. The error was caught before release and logged for the owner to review for recurrence.
3. Follow the reference to [product P-18, version 1](../../CTI-AI-3/review_workflows/human_oversight_workflow.md#the-issued-update). Review the issue history to identify the audience, approved text and AI notice. Records schedule R-04 retains the decision trail without raw AI conversations.
4. Work backward once. Starting from “West” in the issued note, another authorized analyst should be able to find A-1, paragraph one. Starting from A-1, that analyst should also find the note and any later copy that reused the claim.

## Correcting the record

At 08:42 the supplier replaces its original bulletin with **A-2**, which Jo retrieves at 08:43. The first paragraph now reads as follows.

> Correction to bulletin 41. Our earlier notice named the wrong region. Since 07:50 UTC, weekly digest emails for North subscribers may arrive late. Sign-in remains available.

This changes which desk staff should pay attention. B-1 remains a copy of the earlier claim. C-1 still says nothing about North. The wording issued at 08:20 accurately described the source available then. New reporting makes it unsafe to keep relying on that wording.

### Worked correction record

| Time | What happened in record K-04 |
| --- | --- |
| 08:43 | Jo saved A-2 as a new version, linked it to A-1 and immediately alerted Ren and the service desk lead through the protected correction channel. The desk paused reuse of P-18 version 1. |
| 08:44 | Ren marked version 1 as superseded for readers while preserving the original for review. Dev found a quotation in handover H-6 and checked whether it had been forwarded. Ren warned the original distribution group to stop relying on the region in version 1. |
| 08:45 | Jo compared both versions of bulletin 41. The affected region changed. The reported start time and uncertainty stayed the same. Jo recorded a new information cutoff of 08:45 and retained the original cutoff with version 1. |
| 08:46 | Jo completed P-18 version 2 manually, carried forward the AI disclosure and referenced K-04. Ren reviewed the corrected text for the same internal audience under Standard review and authorized version 2 at 08:47. |
| 08:48 | Ren issued the correction to the original desk group through the same channel before the promised 09:00 update, linked both versions and asked the handover owner to replace the old wording. |
| 08:52 | Dev confirmed the group received version 2, H-6 contained the correction and there were no additional recipients or actions. Ren recorded the confirmation and closed K-04. |

### What the desk receives

> **Correction to P-18, version 1.** Kestrel Post corrected bulletin 41 at 08:42 UTC on 5 February. The supplier warns that weekly digest emails for **North** subscribers may arrive late. Please replace the earlier reference to West in shift notes. We have no independent confirmation of late delivery. Information cutoff is 08:45 UTC on 5 February 2027.
>
> AI helped compare the earlier public accounts. An analyst checked the original and corrected bulletins and wrote this update.

If a recipient cannot be reached, keep the item open, assign follow-up and alert the release authority and decision owner to anyone who might still rely on the old report. If anyone acted on it, have the responsible decision owner assess the effects and decide whether to reverse or change the action.

Here the supplier corrected its own reporting. If an AI or review failure caused a harmful release, immediately alert the policy owner, system owner and release authority, stop the affected workflow, preserve evidence and trace other products that may share the error. Alert security and privacy contacts immediately if information may have been exposed. Before restarting, test the remedy and obtain the policy owner's written approval. Follow [records and corrections](../../../../policy/AI-Use-Policy.md#5-records-and-corrections), [CTI-AI-5](../../../../CTI-AI-5.md) and the [correction record](../../../../policy/Implementation-Records.md#correction-record).
