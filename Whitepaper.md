# How to use AI in intelligence work

*Bearing · 2.0.0-draft.1 · 21 December 2026 · Center for Cyber Intelligence*

Two news stories say a supplier may have suffered a cyberattack. An artificial intelligence (AI) tool groups them and offers a short summary. Your director wants to brief the leadership team in ten minutes. How many sources support the claim?

**Start by finding out who observed what.** Both stories might repeat the same statement about a service delay. A copy of that statement can establish what the supplier said. It may tell you very little about the cause. A good brief preserves that distinction even when time is short.

Bearing helps teams make these calls throughout the intelligence cycle. This paper explains the approach and follows a fictional case from the initial question through release and follow-up. The [AI Use Policy](policy/AI-Use-Policy.md) sets the rules. The seven controls explain how to apply them. An organization adopts the policy through a signed local decision and separately approves each use. This working draft grants no permission to use a system or share data.

## What AI changes about the work

Intelligence helps someone decide what to do under uncertainty. A useful assessment answers the person's question, explains the evidence and says what could change the answer. AI can help an analyst sift through material, identify differences between versions and consider other explanations. It can also change what the analyst sees before anyone writes a word.

Consider three different uses of AI.

| What the tool does | What could go wrong | How an analyst can tell |
| --- | --- | --- |
| Ranks reports for morning review | It puts a short correction below dozens of copies of the original story. | Compare the selection with the source list, inspect excluded items and check the publisher for updates. |
| Translates a supplier statement | It turns “we cannot rule out access” into “we confirmed access.” | Have a qualified reader compare the decisive passage with the original. Hold the claim if nobody can verify it. |
| Drafts an assessment from the selected reports | It treats repetition as independent confirmation or fills an evidence gap with a plausible explanation. | Trace each important claim to its origin and test a competing explanation against the same evidence. |

These risks can arise in a chat tool, a feature built into office software, a system that sorts records, or an agent that uses other tools to complete steps. An AI feature that quietly filters the inbox can affect a judgment as much as one that drafts the conclusion. Reviewing only the final prose misses the first risk.

The same questions matter across cyber intelligence, from an incident briefing to a supplier assessment. Local authorities determine the work a team may undertake. An intelligence assessment can inform a decision to suspend a service or change a contract. Those actions remain with the people authorized to take them.

## Who makes each decision

Separate three decisions. A team needs permission to **use the system for the task**. A person with release authority then decides whether **this version may go to these recipients**. The decision owner decides **what action to take**. Each decision addresses different evidence.

| Role | Decision or responsibility | A question the person should be able to answer |
| --- | --- | --- |
| Policy owner | Approves, renews, suspends or reinstates a defined use. | What evidence supports this use, and when does approval end? |
| System owner | Configures access, tests behavior, monitors use, protects logs and can stop processing. | Where can the information go, and how do I stop the system if it crosses a boundary? |
| Analyst | Checks the sources and the work that influenced the result. Owns the judgment and its limits. | What did I verify, what do I infer and what could change my mind? |
| Independent reviewer | A qualified second person examines the evidence, reasoning and alternatives for Consequential work. | What is the strongest challenge to the assessment, and how was it resolved? |
| Release authority | Authorizes an exact product version for an identified audience. | Are the evidence, review, handling and disclosure requirements satisfied for this audience? |
| Decision owner | Uses intelligence alongside other considerations and owns any action. | What can I decide now, and what would I need to know before going further? |

Security, privacy, records, legal and subject specialists help with questions within their authority. For example, an analyst may have access to a support ticket while the organization has no permission to send it to the AI provider. The analyst can ask the appropriate contact to resolve the use restriction without including the ticket in the request.

The policy defines [three review categories](policy/AI-Use-Policy.md#1-scope-and-decisions). Editorial covers mechanical changes, Standard covers ordinary assistance, and Consequential covers work such as public assessments and judgments that could seriously affect people or operations. The category determines when one person can fill more than one role. Running a second model or asking the same tool to check itself cannot provide independent human review.

## The intelligence lifecycle

The five stages below describe how a question becomes an assessment. Each row shows a point where a person can detect an error before it spreads. The control links identify particularly relevant procedures. All seven controls apply to the approved work.

| Stage | Suitable help within an approved use | Human check and resulting record | Procedures |
| --- | --- | --- | --- |
| **Planning and direction** | Organize questions already supplied by a decision owner. | Confirm the decision, audience, deadline and allowed sources. Record the question and any limits. Only an authorized person can assign new collection. | [CTI-AI-1](CTI-AI-1.md) and [CTI-AI-2](CTI-AI-2.md) |
| **Collection** | Retrieve material from a defined set of sources with read-only access. | Check permission, coverage, omissions and origin. Record the source version and when it was consulted. | [CTI-AI-2](CTI-AI-2.md) and [CTI-AI-5](CTI-AI-5.md) |
| **Processing and exploitation** | Extract dates, organize documents or flag likely duplicates in a separate draft. | Compare results with originals. Keep corrections, qualifications and links between copies. Record which items share an origin. | [CTI-AI-4](CTI-AI-4.md) and [CTI-AI-5](CTI-AI-5.md) |
| **Analysis and production** | Suggest explanations to test or prepare a draft for review. | Check the facts relied on, contrary evidence and assumptions. Explain the judgment, confidence, remaining gaps and information cutoff. | [CTI-AI-3](CTI-AI-3.md) and [CTI-AI-6](CTI-AI-6.md) |
| **Dissemination and integration** | Prepare a draft briefing in an approved format. | Check the wording, audience, restrictions and AI notice. Record authorization of the exact version and track actual delivery separately. | [CTI-AI-3](CTI-AI-3.md) and [CTI-AI-7](CTI-AI-7.md) |

**Evaluation and feedback run through every stage.** A gap in collection can send the analyst back to the original question. An error in a translated passage may change the judgment and every brief that uses it. Feedback from the decision owner can reveal that the report arrived too late or answered a different question.

**Knowledge management keeps the stages connected.** Keep the original reporting, the analyst's interpretation and the issued version distinguishable. A later analyst should be able to trace a conclusion back to the evidence available at the time, see where it was used and locate any correction. Use approved records and protected references. Copying every input into a second log can create a new disclosure risk.

## Worked example — What can we say about a supplier delay?

This teaching example is fictional. All names, records, statements and times are invented. All times are in Coordinated Universal Time (UTC) on 8 June 2026.

### Establish the question and boundaries

The service desk lead asks, “What can I tell our internal support team at the morning meeting about the cause and extent of the delay at Harbor Thread?” The lead needs an accurate internal update. Staff have heard rumors of a cyberattack.

The analyst anticipates a Standard review and checks that the task, audience and account match a current approval for grouping and summarizing public supplier bulletins and trade reports in a named system. The system can read only the selected material and put results in a private draft. Unverified reporting stays in an isolated area. Text inside a report cannot give the system instructions, access to other sources or permission to send a message.

The approval excludes internal support records. The analyst can check an authorized internal service log separately and write the final note in the protected reporting system. Sending that note back to the AI tool for polishing would expose information outside the approval.

### Reconstruct the reporting

The analyst sets an information cutoff of 08:30 UTC and opens each original item. The letters below are references to the versions reviewed.

| Item and time | What the analyst finds | What the item can support |
| --- | --- | --- |
| A · 08:00 | Harbor Thread says some document uploads are delayed and the cause is under investigation. | The supplier acknowledged a delay. The statement gives no cause. |
| B · 08:09 | A trade bulletin cites A and speculates about an intrusion. It gives no further evidence. | The bulletin raised a possibility. Its account of the delay comes from A. |
| C · 08:16 | A newsletter says an intrusion is confirmed. Its only reference is B. | The claim grew stronger in retelling. The cited material does not support that change. |
| D · 08:22 | An internal service log shows a test upload completed at 08:22 after 12 minutes. It usually takes under a minute. | A separate observation supports a delay for one test. The test cannot establish a cause or the number of customers affected. |

The tool puts B and C together. It leaves A, which uses different wording, in a separate group. Following the citations reveals that **A, B and C form one source family for the delay**. D adds an independent observation of delay. No item independently establishes an intrusion. The analyst corrects the grouping, records the error and suggests a fictional example of the missed link for future tests.

### Decide what the evidence supports

A routine processing problem and a cyber incident could both produce slow uploads. The reports contain no evidence that distinguishes those explanations. The analyst has high confidence that at least one upload was delayed because the original test record directly documents it and the supplier separately acknowledged delays. The evidence is too limited to estimate the likelihood of an intrusion.

This distinction matters. **Confidence** describes the strength of the evidence and reasoning behind a judgment. **Likelihood** describes how probable an event is. A tool's score for similarity between two documents answers a different question from either of these.

### Review and issue the note

This is **Standard** work. AI helped organize and summarize reporting for a routine internal update. The analyst verifies the passages, checks what the grouping missed and records the sources, limits and review. The analyst completes version 1 at 08:34 UTC. The designated release authority approves that version for the internal support team at 08:36 UTC. The team receives it by internal email at 08:40 UTC. These are separate events in the [product review record](policy/Implementation-Records.md#product-review-record).

> **Harbor Thread upload delays · Internal support team**
>
> As of 08:30 UTC on 8 June 2026, Harbor Thread reported delays for some uploads. Our test completed at 08:22 after 12 minutes. We have high confidence that this upload was delayed because the log shows it usually takes under a minute. We cannot establish how widely the delay extends.
>
> The supplier is investigating the cause. Two stories suggesting an intrusion trace back to the same supplier bulletin, which gives no cause. We cannot confirm or rule out an intrusion. We will check the supplier's bulletin again and update the team by 09:30 UTC.
>
> **How we used AI.** AI grouped and summarized public reports. An analyst checked the originals, corrected the grouping and assessed the internal test separately.

The source references remain available to authorized reviewers. The notice explains the tool's role without disclosing private records or shifting verification to the reader.

### Recognize when the decision changes

| New request | How the team handles it |
| --- | --- |
| “Please fix the spacing.” | A purely mechanical task can be **Editorial** when no higher category applies. This note still carries its Standard review history and notice. The tool approved for public reports cannot receive internal text. Fix the spacing manually, compare versions and renew approval before reissuing. |
| “Can we publish our assessment?” | A public intelligence assessment is **Consequential**. Check authority for the new audience and protect the internal evidence. A qualified second person examines the evidence and alternatives. A release authority other than the author approves any version that goes out. |
| “Should we suspend a major supplier contract?” | The potential financial and disruptive consequences call for **Consequential** review. The current evidence cannot support a finding of supplier wrongdoing. An authorized procurement official owns the contract decision. |
| “Can we name the group responsible before the meeting?” | The evidence does not establish an intrusion, let alone an actor. Hold the attribution. Even a full **Consequential** review cannot supply missing independent evidence. A separate verified update on the delay can still meet the original need. |

Changing the intended use can change both the approval needed and the review category. Apply the highest category that fits. A deadline can justify answering a narrower question.

### Follow up and correct the record

At 09:15 UTC the supplier issues a new bulletin reporting a processing backlog. The analyst checks the new version, attributes that explanation to the supplier and delivers the approved update by 09:30 UTC. The earlier note accurately described what was known at its cutoff. The update can explain what changed.

Now consider a different outcome. Suppose the analyst discovers the test log came from a different service. The earlier note was wrong about local impact. The analyst alerts the release authority, who promptly warns recipients to disregard that claim. Trace the error to any summaries that reused it and issue a reviewed correction. Keep the original version and link the [correction record](policy/Implementation-Records.md#correction-record) to it. Check that everyone who received the claim also received the correction.

> **Correction to version 1, issued at 08:40 UTC.** Please disregard our statement that an internal test confirmed a Harbor Thread delay. The test measured a different service. Harbor Thread reported delays, but we have no verified evidence of an impact on our own uploads. Please update any briefing that used our test result.

If the released error could cause harm, or information may have been exposed, stop the affected work and report it immediately through the designated channels. Protect evidence, assess the scope and follow the [incident and correction rules](policy/AI-Use-Policy.md#5-records-and-corrections). A paused workflow needs successful retesting and written authorization before restart.

## How to introduce the framework

Start with a task narrow enough to examine from beginning to end. For example, compare how an analyst working manually and an analyst using AI identify corrections in a set of fictional public bulletins. Include a correction published under a different headline and two stories based on the same original. A useful trial shows which errors a person can detect and how much review time remains.

1. **Set local authority.** Use the [adoption record](policy/Implementation-Records.md#adoption-record) to document scope, responsible people, reporting channels and governing rules. Identify who can stop work, who can authorize a restart and who covers absences.
2. **Describe the proposed use.** Map what enters the system, what it can retrieve, what it may change, where drafts and logs go and who can see them. Include automatic features and connected services. Obtain authorization for the test itself before using AI.
3. **Test the complete process.** Agree in advance on acceptable outcomes and failures that would stop the work. Use the [evaluation record](policy/Implementation-Records.md#evaluation-record) to compare results with known answers and a manual review. Include a case where the correct answer is “unknown.” Test whether a person can stop delivery and reach recipients with a correction.
4. **Decide whether to proceed.** Resolve gaps using the [assessment checklist](appendices/appendix_b_assessment_checklist.md). The policy owner documents the exact permitted use and its limits in the [approved use record](policy/Implementation-Records.md#approved-use-record). Train the people involved before they use the system. If approval or required review is missing, keep the affected work on hold.
5. **Review actual outcomes.** At the quarterly review, examine samples of accepted, rejected and omitted material. Ask decision owners what they could decide and which uncertainties mattered. Reassess and obtain renewed approval before using a materially changed system or workflow. Follow the [oversight rules](policy/AI-Use-Policy.md#6-oversight-and-adoption) for training, renewal and suspension.

### Match the workload to the team

**One analyst or a small team.** Start with a single task, a limited set of sources and a protected register. A designated analyst may authorize release of a Standard product where local rules allow. Arrange access to a qualified second person before offering Consequential work. If that person is unavailable, hold the Consequential claim. A second person can also serve as release authority when designated and independent of the author.

**A team with rotating shifts.** At handover, identify which source versions were checked, what remains unresolved, which version was authorized and who received it. Have the incoming analyst locate the original evidence and demonstrate how to reach recipients before inheriting an open correction.

**Several teams sharing a platform.** The system owner can maintain common test results and notify each team of changes. A team working with restricted records has different handling needs from one reviewing public material. Each use needs its own decision about allowed data, access, reviewers and recipients. Check that a shared search function cannot mix material across those boundaries.

### Decide whether AI improved the work

Compare similar assignments with and without AI, including the time spent checking and correcting the result. Record how many items were examined and why the sample was chosen. Keep serious failures visible even when most items were handled well.

| Question for the review | Evidence to examine | Possible decision |
| --- | --- | --- |
| Did the team catch important changes? | Corrections found and missed among all known corrections in the sample, including items the tool excluded. | Change how reports are selected and repeat the test. |
| Could reviewers defend the assessment? | Claims traced to originals, copies mistaken for independent sources and unresolved contrary evidence. | Narrow the permitted use to organizing material while analysts handle interpretation. |
| Did the assessment help in time? | Time to a verified answer, the decision deadline and feedback from the recipient. | Retain a useful step or return to manual work if review costs outweigh the benefit. |
| Could the team contain an error? | Results of a correction exercise, affected versions located and recipients reached. | Fix missing records or contact paths before relying on the workflow. |

These measures support a decision about a specific use. They cannot establish that a tool is safe for every mission. A serious failure calls for an immediate response even if the next scheduled review is months away.

## Further reading

The [glossary](appendices/appendix_a_glossary.md) explains the working terms. The [practice scenarios](appendices/appendix_c_prompts_and_validation.md) support team exercises. The [reference guide](appendices/appendix_d_resources.md) and [framework comparisons](examples/framework_mappings.md) explain the external material behind the approach and its limits.

Feedback can improve the framework without exposing real cases. A fictional example that shows a confusing rule, the decision it affected and a proposed clarification is useful. Follow the [contribution guidance](CONTRIBUTE.md) and obtain clearance before sharing any local material outside the organization.
