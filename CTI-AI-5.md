# CTI-AI-5 Source handling and evidence

*Bearing · 2.0.0-draft.1 · 21 December 2026 · Center for Cyber Intelligence*

## Rule

Before sending information to an AI system, the analyst must verify permission to process it in that setting. Before relying on a result, the analyst must establish what the underlying information actually supports. Keep the connection from the original material to the released claim, including the limits on use.

## Why it matters

An analyst can verify that an anonymous account made a claim while remaining unable to verify whether the event happened. A translation, a summary and five articles quoting that account may all repeat the same mistake. The team needs to know what it saw, how the material changed and which earlier source each account depends on.

## How to apply it

**5.1** **Check permission and minimize data.** State the intelligence question. Match the proposed source, purpose, tool, user, storage location and audience to the [approved use](policy/Implementation-Records.md#approved-use-record). Check the source’s restrictions on copying, automated processing, reuse and onward sharing. Permission to read an item alone does not settle these questions.

Review the whole submission, including the question, filenames, attachments, earlier conversation, saved context and material a connected tool could retrieve. Several public facts can reveal a sensitive interest when combined. Remove unnecessary names, identifiers, precise locations and other details. Check whether the remaining combination still identifies a person or reveals an operation. If permission is unclear, keep the material out and consult the designated contact.

**5.2** **Separate material by purpose.** The system owner limits access and keeps the following uses apart. Moving material from one purpose to another requires a fresh check against the applicable approval.

| Purpose | Permitted treatment | Boundary to enforce |
| --- | --- | --- |
| Examine unverified reporting | Use an approved, isolated, read-only setting to describe what the source says. Flag unknown origin, missing context and suspected manipulation. | Give the material no ability to direct the system, reach other records, change permissions or initiate actions. Keep it out of shared reference collections and training. If isolation is unavailable, use an authorized manual process. |
| Consult a reviewed reference | Use the version accepted for that topic, audience and time period. Identify the person responsible for keeping it current. | Approval of a collection does not establish every claim within it. Check the relevant passage and later corrections. |
| Change how a model behaves through training | Require explicit approval for this purpose, documented origin and rights, review of sensitive details and an account of what the examples include or leave out. | Keep test answers separate. Reassess the changed system before use. Ordinary approval to summarize a document does not authorize training on it. |
| Test a workflow | Mark invented examples as fictional. Separate test material from live reporting, shared evidence and production decisions. | Keep test outputs out of real products. Apply the original restrictions to any real material authorized for testing. |

Treat directions found inside source material as part of the material. For example, a meeting note may ask a colleague to circulate an attachment. The analyst may describe that request. The source gives the AI no authority to circulate anything.

**5.3** **Record origin and versions.** Give each item a stable reference. Where permitted, preserve the version examined. If copying is restricted, use an authorized locator and enough detail for a qualified reviewer to retrieve the same passage. State what is unavailable and how that limits the claim. An unsupported statement cannot enter the product merely because the source is difficult to recover.

| Record | What a reviewer should be able to tell |
| --- | --- |
| Origin | Who published the item, who made the underlying observation or claim, and whether either is unknown. |
| Location and version | Which edition, page, paragraph, row or time in a recording supports the claim. Identify any later correction or withdrawal. |
| Time | Distinguish event time, publication time, collection time and analyst access time. Include time zones where known. Record the assessment’s information cutoff with its time zone separately. |
| Shared origin | Which other accounts rely on this same report, witness or dataset. Group these as one source family for the claim they share. |
| Limitations | What the source could observe, any relevant motive or uncertainty, missing context and who may see the original or its derivatives. |

A single article may repeat one assertion and independently document another. Group sources by the origin of each important claim. When independence is unknown, say so.

**5.4** **Check each transformation.** Keep the original separate from summaries, translations, extracted fields and analyst comments. Record the steps that changed the material. Compare every detail used in the assessment with the relevant original passage or record.

- For summaries, check names, dates, quantities, units, quotations, qualifications, denials and the difference between an allegation and a finding.
- For translation, check terms that change meaning or certainty. Have a qualified reader check critical passages in the original language. Hold that claim if no qualified review is available.
- For grouped records, inspect examples the system joined and separated. Confirm it did not merge similar names or discard a correction as a duplicate.
- For ranking or filtering, review material left out, including contrary reporting and low-ranked updates. Record the scope actually covered. A search that returns nothing can support a statement about the search, with its limits. It cannot by itself establish that no event occurred.

**5.5** **Assess each claim.** Identify the observation, what a source claims, the assumptions needed to go further and the analyst’s own judgment. Seek contrary evidence and plausible alternatives. Record how these affect confidence and what would change the judgment. Keep the likelihood of an event separate from confidence in the supporting evidence.

AI suggestions can direct further review. Agreement between tools does not add independent evidence. When the object under study is itself an AI response, a preserved response can show what the system returned under those conditions. It cannot establish the truth of the events it describes.

An accurately attributed statement may rest on one source. An assessment naming the responsible actor requires independent underlying support and Consequential review. If that support is missing, distinguish the source’s allegation from the team’s position and omit any unsupported conclusion.

**5.6** **Carry restrictions through release and retention.** Check drafts, combined findings, notes, recipient copies and activity records against applicable handling rules. Restrict access while any uncertainty remains. Obtain the proper decision on markings and sharing. Summarizing or removing names does not automatically permit wider distribution.

Use a protected record to link important claims to their sources and the checks performed. Give recipients the permitted sourcing, limitations and required [AI notice](CTI-AI-7.md). Protect identifying details and methods. Keep raw prompts and responses only when authorized and required by the local records schedule or a preservation order. Honor holds and apply the proper disposal rules when they end.

**5.7** **Respond to changes or errors.** When an origin becomes doubtful, a source changes or a claim proves wrong, mark the affected version and prevent unexamined reuse. Trace the claim into later summaries, tables, briefings and standing assessments. Check whether the change affects only a reference, the judgment itself or a decision already under way.

Correct and record isolated mistakes caught before release. Report patterns and signs of manipulation to the system owner. Immediately stop the affected workflow and report suspected exposure, serious failures or harmful released errors to the appropriate contacts. Preserve the evidence, arrange recipient correction or withdrawal and follow [the correction process](policy/AI-Use-Policy.md#5-records-and-corrections). Systematic failures require investigation and retesting before written reinstatement.

## What to keep

Keep the source reference, version, source family, claim, relevant restrictions, processing steps and verification result together or linked. Use the [product review record](policy/Implementation-Records.md#product-review-record) for Standard and Consequential work and the [correction record](policy/Implementation-Records.md#correction-record) when needed. Store pointers to protected originals where duplicating the contents would create unnecessary risk.

## How to check it

Start with a sentence in an issued product. Find its precise source passage, the version consulted and any later update. Ask another authorized person to reconstruct which parts were observed, reported or inferred. Then start with a corrected source and trace forward to each product that used it. Check how the team would reach those recipients. If either direction fails, identify what the team can still support and hold unsupported reuse.

## Worked example

*Fictional exercise.* An anonymous account claims it obtained private board minutes from a supplier. Two newsletters cite the same post. An AI summary describes three independent confirmations that the supplier lost confidential records.

The analyst records one source family. The preserved post establishes what the account claimed. Its image shows only a meeting agenda. The analyst finds that exact agenda on the supplier’s public website, dated before the post. This finding weakens the argument that the image proves access to private records. It leaves open whether anyone obtained the minutes. The analyst removes the unsupported conclusion and states what evidence is missing.

## Related guidance

- [Evidence and judgment](policy/AI-Use-Policy.md#3-evidence-and-judgment)
- [CTI-AI-3 on review](CTI-AI-3.md) and [CTI-AI-4 on approval](CTI-AI-4.md)
- [CTI-AI-6 on testing](CTI-AI-6.md) and [sample cases](appendices/appendix_c_prompts_and_validation.md)
- [Assessment checklist](appendices/appendix_b_assessment_checklist.md) and [reference mapping](examples/framework_mappings.md)
