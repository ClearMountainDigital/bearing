# From a daily report to a monthly assessment

*Bearing · 2.0.0-draft.1 · 21 December 2026 · Center for Cyber Intelligence*

Staff reported three times as many suspicious benefits messages this week. Did more false messages reach them, or did something change the way they reported them?

This exercise follows one question through three products. It also shows how to correct a mistake without losing the history of what a team knew. A [second example](#a-port-notice-in-another-language) explores a translation that could interrupt deliveries.

**Both cases are fictional.** All organizations, people, figures, source extracts, approvals and events are invented. All dates are in 2026. All times are in Coordinated Universal Time (UTC). The examples show excerpts from protected records, never permission to use real information. Follow the [AI Use Policy](../policy/AI-Use-Policy.md) and [implementation records](../policy/Implementation-Records.md) for actual work.

## The question and the decision

The benefits office asks the intelligence team whether more messages falsely claiming to come from the office are reaching staff. The service desk needs a short answer for its morning briefing. Its immediate decision is whether to remind staff how to report concerns. The team will revisit the question each week during enrollment.

| Product | What the reader needs |
| --- | --- |
| Daily intelligence summary | What changed since the last report, what it means today and what remains unknown. |
| Running estimate | The team's current judgment, the evidence that changed it and what would cause another revision. Each version preserves the earlier reasoning. |
| Monthly intelligence summary | The pattern across the whole month, how the judgment evolved and what the pattern means for the next decision. |

The team's approved use, **U1**, allows analyst Mira to use an internal AI assistant to compare weekly totals and draft summaries in a private workspace. It covers the internal products and audiences below, including Consequential review when needed. The tool has read-only access to approved totals and can save a separate draft. It cannot read employee messages, identify reporters, change counts or distribute anything.

Mira checks the current approval and verifies the totals against the authorized records. Specialists review individual messages in a separate protected system. Their findings reach the analyst as counts and documented review decisions. The AI tool receives no names, message text or individual case files.

## Read the evidence before drawing a conclusion

The desk counts **reports**. One person can submit several. A report might concern a genuine message, a training exercise or an actual imitation. A separate review team checks a fresh random sample of 1,000 incoming messages each week, including messages nobody reported. It uses the same offices and method each week. It excludes training messages and checks claimed benefits notices against the office's sending records.

The sample gives a second way to observe the problem. A reported message might also appear in the sample. Adding the two columns would double-count some items and mix unlike measures.

### Source records

The references below identify the versions the analyst used. The protected file holds the original records and the review decisions behind each count.

| Reference and location | Source, version and time consulted | What the analyst verified | Limit |
| --- | --- | --- | --- |
| D · Weekly totals, row for each period | Service desk register, saved weekly extracts D0–D4. Mira checked the row at 07:10 the day after each week ended. | Submissions tagged as concerns about benefits messages. | The register counts reports, with no count of distinct employees or established incidents. |
| T · Exercise results, first table | Training office, version 1, 8 February at 07:20 | Twenty of the 36 reports in the first week of February related to an authorized exercise. No such exercise ran the previous week. | The other 16 still needed investigation. The exercise tells us nothing about the cause of later reports. |
| S · Weekly sample, result row and methods note | Message review team, signed extracts S0–S4. Mira checked each at 07:35 the morning after the week ended. | The reviewer confirmed how many false benefits messages appeared in each sample. Training examples were excluded. | A sample can miss a small cluster. These offices may differ from the rest of the organization. |
| M · Coverage, change log | Review team lead, version 1, 1 March at 07:45 | Offices, selection method and definition of a false message stayed the same over all five periods. | This removes one explanation for a change. Chance variation is still possible. |

Each row below became available on the following morning. An earlier brief cannot use a later row. The January week provides a comparison and stays outside February's totals.

| Period | Records | Reports to service desk | Confirmed false messages in sample | Messages examined |
| --- | --- | ---: | ---: | ---: |
| 25–31 January | D0 and S0 | 12 | 4 | 1,000 |
| 1–7 February | D1 and S1 | 36 | 4 | 1,000 |
| 8–14 February | D2 and S2 | 28 | 13 | 1,000 |
| 15–21 February | D3 and S3 | 25 | 12 | 1,000 |
| 22–28 February | D4 and S4 | 16 | 4 | 1,000 |
| **February only** | **D1–D4 and S1–S4** | **105** | **33** | **4,000** |

## Daily intelligence summary

**8 February · Information cutoff 08:00 · Standard review.** The desk needs routine internal briefing language. AI helped organize the counts. Mira compares the draft with D0, D1, S0, S1 and T. The AI draft relies only on the weekly totals and overlooks the exercise. Mira checks the separate training record, adds the result and records why the interpretation changed.

### A correction to the first issue

Version 1 went to the desk at 08:20. A sentence said “36 employees reported suspicious messages.” At 08:24 the desk lead asked whether the count represented people. Mira reopened D1. It had always counted submissions. The mistake was in the issued wording.

The release authority, Sam, warned the desk at 08:26 and stopped reuse of that sentence. Mira checked the title, text and next shift's briefing notes. The desk had copied the sentence into its handover. Sam approved a correction and version 2 for the same recipients.

> **Correction to the 08:20 desk summary.** Please replace “36 employees” with “36 reports” in the briefing and handover. We do not know how many people submitted them. The exercise accounted for 20 reports. Our assessment of the first week's evidence is unchanged. Please confirm that your copy has been updated.

The desk confirmed receipt of the revised summary and correction of the handover at 08:48. The team linked both versions and the receipt in correction record **C1**. It added a check that every count names the thing counted. The records showed no decisions based on the erroneous figure. Suspected exposure, serious failure or a harmful release would also require the [immediate stop and reporting steps](../policy/AI-Use-Policy.md#5-records-and-corrections).

### What the desk received in version 2

> **The training exercise explains most of the rise in reports**
>
> **8 February · Information through 08:00 UTC**
>
> Staff submitted 36 reports about benefits messages last week, up from 12. The training office linked 20 to its exercise. That accounts for most of the increase of 24. We have high confidence in that explanation because the office matched reports to the exercise records.
>
> We cannot yet conclude that more false messages reached staff. Reviewers found four in each weekly sample of 1,000. These samples may miss smaller changes.
>
> The desk can remind staff how to report concerns. The evidence is too limited to announce a surge in false messages. We will reassess on 15 February, after the next sample.
>
> **AI assistance.** AI compared weekly counts and drafted text. An analyst checked the figures, added the training results and corrected the wording of the report count.

The corrected issue keeps the original information cutoff. The evidence available at 08:00 had been misdescribed. The next week's evidence poses a different question.

## A change in the running estimate

On 8 February the team saved version 1 of its continuing assessment after correcting the daily summary. Its starting judgment was that the exercise explained most of the initial reporting increase. A real rise in false messages remained possible.

On 15 February, **D2 shows fewer reports while S2 shows more false messages**. These measures can move in opposite directions. The information arrived after the prior cutoff. The team creates a new version and preserves the earlier one.

### What changed for the reader

> **Benefits messages · Running estimate, version 2**
>
> **15 February · Information through 08:00 UTC**
>
> We now assess that false benefits messages probably reached staff more often in the offices sampled during 8–14 February than in the preceding week. We have moderate confidence. Reviewers found 13 false messages in 1,000, up from four in 1,000. The review included unreported mail, so changes in staff reporting alone cannot explain the result.
>
> The service desk received 28 reports, down from 36. That decline weighs against a simple account of steadily rising reports. It offers limited evidence about exposure because the earlier figure included an exercise.
>
> One unusual sample could exaggerate the change. Another elevated result from the same offices would strengthen the assessment. A return to earlier levels would weaken the case for a continuing increase. We have no evidence here about who sent the messages or whether anyone suffered a loss.
>
> **AI assistance.** AI compared the weekly figures. An analyst checked the samples and considered the conflicting movement in reports.

Mira records the next review for 22 February. S3 then shows 12 in 1,000. The team records stronger support for an increase during the middle of the month in version 3. On 1 March, S4 shows four in 1,000. Version 4 retains the judgment about the middle weeks and explains why the last sample weakens the case for a continuing increase.

## Monthly intelligence summary

After the fourth estimate is issued, the operations director asks whether the evidence warrants **pausing enrollment across the organization**. That could disrupt access to benefits. The team checks that U1 covers this purpose and audience and applies **Consequential** review. A qualified second analyst, Jo, reviews the sources independently. Jo challenges an early draft's suggestion that the pattern continued into March. The last sample ended on 28 February.

Mira reconstructs the month from D1–D4 and S1–S4, checks T and M, and compares the results with the corrected daily summary and all four versions of the running estimate. The daily and weekly products draw on the same records. Counting them as additional confirmations would overstate the evidence.

### What the director received

> **False benefits messages rose in mid-February and returned to earlier levels in the final sample**
>
> **February summary · Information through 08:30 UTC on 1 March**
>
> The evidence supports a temporary rise in the offices we reviewed. We have moderate confidence. Two successive weekly samples contained 13 and 12 false messages per 1,000, compared with four in the first week and four in the last. The review methods stayed consistent, but our samples cover only part of the organization.
>
> Reviewers found 33 false messages in 4,000 examined during February. That monthly total hides the change within the month. Separately, the service desk received 105 reports, including 20 from a training exercise. The exercise helps explain why reports peaked before the highest sample count.
>
> We lack evidence of a continuing rise across the organization or of interference with the enrollment service itself. The available findings give little support for a general pause. The director can revisit that decision if reviews in additional offices show the same pattern or evidence emerges of an effect on enrollment. The next weekly review is due 8 March.
>
> **AI assistance.** AI organized weekly counts and prepared a draft. An analyst recalculated the totals. An independent reviewer checked the contrary evidence and challenged the draft's claim about March. We removed that claim.

The director owns any decision about enrollment. Jo's review and Sam's release approval authorize no operational change.

### How the team records issuance

Mira is the author and sends each approved version. Sam is the designated release authority. Jo independently checked the revised monthly version against the underlying material at 09:05 on 1 March and recorded agreement with its narrower finding. The team records the exact audience and contact route in its protected distribution list. The time columns below are UTC on the date shown.

| Date | Product and version | Completed | Sam approved | Issued | Authorized audience and channel |
| --- | --- | --- | --- | --- | --- |
| 8 February | Daily 1, superseded by correction C1 | 08:10 | 08:15 | 08:20 | Desk leads by internal email |
| 8 February | Daily 2 and correction C1 | 08:35 | 08:38 | 08:40 | Same desk leads by internal email |
| 8 February | Running estimate 1 | 09:00 | 09:05 | 09:10 | Desk and benefits leads in the restricted workspace |
| 15 February | Running estimate 2 | 08:30 | 08:35 | 08:40 | Same leads in the restricted workspace |
| 22 February | Running estimate 3 | 08:30 | 08:35 | 08:40 | Same leads in the restricted workspace |
| 1 March | Running estimate 4 | 08:05 | 08:10 | 08:15 | Same leads in the restricted workspace |
| 1 March | February summary 1 | 09:00 | 09:10 | 09:15 | Operations director by protected email |

All four estimates used the corresponding week's records through 08:00 UTC on the date shown. The weekly audience used them for routine internal awareness under Standard review. The later request about pausing enrollment prompted a new assessment of consequences, evidence and audience before release. Each version carries its own AI notice.

## A port notice in another language

A logistics manager has to decide whether to cancel a morning delivery run. Cancellation could disrupt a large shipment. A separate approved use, **U2**, allows an AI tool to translate public Spanish notices for an internal draft. Appointment details stay in the dispatch system. This case needs both language expertise and Consequential review.

At 16:00 on 2 March, analyst Ana checks a fictional port authority's original public notice, version 1, paragraph 2. The notice states that its times are UTC. In the approved setting, the tool can read the selected text and save a private draft. It cannot act on the text.

> El 3 de marzo, de 06:00 a 10:00, no podrán entrar camiones por la puerta sur, salvo los que tengan cita confirmada. La puerta norte seguirá abierta.

The draft translation says that the south gate is closed to all trucks. A qualified Spanish reader checks the whole paragraph. The word **salvo** introduces an exception. Trucks with a confirmed appointment may still enter through the south gate. At 16:10 the dispatch lead checks the private schedule separately and confirms that the planned truck holds a 07:30 appointment at that gate.

Ana records the translation error and checks the revised brief. Independent reviewer Lee examines the source, language review and appointment record. Lee asks whether an open north gate means every truck can use it. The notice gives no such assurance. The team leaves that route undecided.

> **Delivery planning · 2 March · Information through 16:15 UTC**
>
> The port says trucks with confirmed appointments may use the south gate during the 06:00 to 10:00 restriction on 3 March. Dispatch confirmed our 07:30 appointment. We have high confidence that the published exception covers the planned delivery. It appears in the original notice and matches the booking. Actual entry still depends on conditions at the gate.
>
> The north gate will remain open. We have no confirmation it can handle this shipment. Dispatch will check for changes before departure.
>
> **AI assistance.** A draft AI translation missed an exception. A Spanish reader verified the original wording. A second reviewer checked that the exception applied to the booking.

Ana completes version 1 at 16:24. Lee records independent review at 16:28 and, as the designated release authority, approves the same version for the logistics manager at 16:30. Ana sends it by protected email at 16:32. The manager decides whether to proceed. The faulty translation stayed in the private draft. The team documents the error in the review record and checks for a pattern with the system owner. If the missed exception meets a stop condition in U2, the team pauses that use immediately and follows the incident rules even though the error was caught.

If the language check were unavailable, the team would hold the route advice. A shorter message that could still prompt cancellation would need the same level of review. A notice issued later changing the restriction would prompt a fresh assessment and an update to the manager.

---

Use the [product review record](../policy/Implementation-Records.md#product-review-record) to reconstruct any one release. Use the [correction record](../policy/Implementation-Records.md#correction-record) to trace the first daily issue. The [glossary](../appendices/appendix_a_glossary.md) explains confidence, likelihood and source independence.
