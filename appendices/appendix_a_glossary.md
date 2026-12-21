# Appendix A · Glossary

*Bearing · 2.0.0-draft.1 · 21 December 2026 · Center for Cyber Intelligence*

These terms explain how the Center for Cyber Intelligence uses words in **Bearing**. The [AI Use Policy](../policy/AI-Use-Policy.md) sets the rules. The [white paper](../Whitepaper.md) follows a fictional example from a question to a briefing.

[Questions and products](#questions-and-products) · [Evidence](#evidence) · [Judgments](#judgments) · [AI systems](#ai-systems) · [Handling information](#handling-information) · [Responsibilities](#responsibilities) · [Review and release](#review-and-release) · [Oversight](#oversight)

## Questions and products

| Term | Meaning here |
| --- | --- |
| Intelligence | An assessment that helps someone answer a question or make a decision. It explains what is known, what the analyst concludes and what remains uncertain. |
| Cyber threat intelligence (CTI) | Intelligence about threats to systems, information, people or operations, including how those threats might develop and why they matter to the organization. |
| Intelligence requirement | A question the team is asked to answer for a decision. It guides what to collect and analyze. |
| Priority intelligence requirement (PIR) | An intelligence requirement a decision owner has designated as a priority. It may be a continuing question or have a deadline. |
| Collection | Obtaining material from authorized sources for an intelligence requirement. Access, permitted use and onward sharing are separate questions. |
| Intelligence cycle | Planning and direction, collection, processing and exploitation, analysis and production, and dissemination and integration. Evaluation and feedback run throughout. |
| Processing and exploitation | Making collected material usable for analysis. Examples include transcribing a recording, extracting dates and comparing versions. |
| Open-source intelligence (OSINT) | Intelligence developed from publicly available information. Public access alone says little about accuracy, permission to reuse the material or the sensitivity of combining it with other information. |
| Indicator of compromise (IOC) | An observable detail that may be associated with a security incident. Its significance depends on the circumstances and the evidence linking it to the incident. |
| Tactics, techniques and procedures (TTPs) | The goals, methods and specific ways an actor carries out an activity. Different actors may use similar methods. |
| Intelligence product | Information or an assessment prepared for a recipient. A spoken briefing, a dashboard entry, a table and a written report can each carry a judgment. |
| Running estimate | An assessment maintained over time. Each important change links back to the evidence and reasoning that prompted it. |

## Evidence

| Term | Meaning here |
| --- | --- |
| Source | The person, document, record or other origin of information. The publisher may be reporting someone else's observation. |
| Source family | Accounts that depend on the same underlying observation or claim. One article may repeat a claim from another publication and also contain an independent interview. Group the evidence for each claim separately. |
| Independent corroboration | Additional evidence for the same point that comes from a separate origin. Two summaries of the same interview still depend on one interview. |
| Evidence record | An account of one version of an item, including its origin, location, relevant passages, times, limits on use and connections to other sources. |
| Provenance | The history of an item from its origin through collection, editing, translation or other changes. It helps another person find the version that supports a claim. |
| Observation | Something a person witnessed or an instrument recorded. A log may record a failed upload without establishing why it failed. |
| Claim | Something a source asserts. A verified quotation establishes what the source said. The underlying assertion may still be wrong. |
| Lead | Information worth checking. An AI suggestion can point to a source or question. The analyst checks the original material before relying on the claim. |
| Verification | Comparing a claim, quotation, number or other relied-on detail with the underlying material and establishing how much that material can support. |
| Information cutoff | The date, time and time zone through which the analyst considered information. It can differ from the time of the event, publication, collection, access and release. It does not imply every available item was reviewed. |
| Coverage gap | A relevant source, time period, language or group of records the team could not examine. A gap limits what can be concluded from a search. |

**When an AI response is the subject of study**, an authorized record of the response can establish what the system returned in those circumstances. It cannot establish that the events described in the response happened. See [CTI-AI-5](../CTI-AI-5.md).

## Judgments

| Term | Meaning here |
| --- | --- |
| Assumption | Something treated as true for the purpose of reasoning, even though it is uncertain. Explain how the conclusion would change if it were wrong. |
| Hypothesis | A possible explanation to test against evidence. A competing hypothesis offers another explanation for the same observations. |
| Judgment | An analyst's conclusion in answer to a question. Its basis includes evidence, reasoning, assumptions, contrary information and uncertainty. |
| Likelihood | How probable the analyst considers an event or development, within a stated period where relevant. |
| Analytic confidence | How strong the analyst considers the evidence and reasoning behind a judgment, and why. An AI system's score has a separate meaning determined by the task it performs. |
| Bias | A pattern that favors one answer, source or group unfairly. It can enter through collection choices, missing data, the model, an analyst's assumptions or how a question is framed. |
| Source attribution | Naming who made a statement or supplied information, subject to source protection. “The supplier reported a delay” attributes a claim to its source. |
| Actor attribution | A judgment about who was responsible for an activity. Accurately reporting another party's allegation and endorsing it as the team's conclusion are different acts. |
| Strategic warning | An assessment that alerts decision owners to a developing threat with potentially significant consequences for the organization's objectives. |

**Likelihood and confidence answer different questions.** In a fictional assessment, a team might judge further delays likely this week because a backlog is growing. It might have low confidence in that estimate because only one region provided records.

## AI systems

| Term | Meaning here |
| --- | --- |
| Artificial intelligence (AI) | Software that uses a model to perform tasks such as classifying, ranking, predicting, finding or generating material. It can operate inside another application. |
| Model | The part of an AI system that uses patterns learned from data to produce a result. The surrounding software affects what it sees and what can happen next. |
| Generative AI (GenAI) | AI that creates content such as text, images, audio or code. A fluent answer can contain invented details. |
| Large language model (LLM) | A model trained on large amounts of language data that can generate or work with text. |
| Classifier | A model that assigns a category, such as “relevant” or “unrelated.” An incorrect label can hide an important item from review. |
| Ranking | Sorting items by a score or estimated relevance. An item placed far down the list may receive little attention. |
| Retrieval | Finding material in a collection to show a user or supply to a model. A retrieved passage still needs to be checked in its original context. |
| Agent | Software that uses AI to choose or perform steps using available tools. Its actual permissions determine what it can read or change. |
| Configuration | The combination of model, settings, instructions, connected tools, data access and permissions used for a task. |
| Prompt | The instructions or question supplied to a model. An application may also send files, past messages and retrieved text beyond what the user typed. |
| Prompt injection | Instructions in material presented to an AI system that could cause it to depart from the authorized task. Treat instructions inside reporting as text to examine. |
| Fabrication or hallucination | An invented detail, quotation, citation or other unsupported statement presented as factual. Verify the underlying record even when a citation looks complete. |
| Training and fine-tuning | Training uses examples to shape model behavior. Fine-tuning adjusts a previously trained model with additional examples. Permission to read a document does not establish permission to train on it. |
| Drift | A change over time in the information, conditions or behavior of a system that can affect results. A model may miss new terms even if its software version stays the same. |

## Handling information

| Term | Meaning here |
| --- | --- |
| Data minimization | Using only what the authorized task needs. A summary may need a count and a date while individual names can stay in the source system. |
| Personal information | Information that identifies a person or can reasonably be linked to one, including details that identify someone only when combined. Apply the definitions that govern the work. |
| Handling restriction | A limit on who may access material, how it can be processed, where it can go or how long it can be kept. Restrictions can carry into summaries and combinations of sources. |
| Read-only access | Permission to inspect specified material without changing it. Reading can still expose information to another service. |
| Isolation | Keeping unverified material apart from trusted reference collections, training data and actions. The material cannot direct the system or grant it access elsewhere. |
| Record of fact | An entry people rely on as the official account of an event or status. A proposed change belongs in a separate draft until an authorized person checks it. |
| Metadata | Details about an activity, such as the user, time, task, system version and record reference. These details can themselves reveal sensitive information. |
| Retention schedule | The organization's instruction for how long to keep each kind of record and how to dispose of it. |
| Preservation hold | A direction to preserve particular records and suspend their normal disposal until the authorized person lifts the hold. |

## Responsibilities

| Role | Responsibility |
| --- | --- |
| Policy owner | Decides whether a specific use may begin, continue, resume or end under the adopted policy. |
| System owner | Maintains the approved settings and permissions, handles monitoring and records, tests changes and can stop affected processing. |
| Analyst | Verifies the information relied on, makes the judgment and explains its basis and limits. |
| Independent reviewer | A qualified person other than the author who checks the evidence, reasoning and alternative explanations and records any unresolved concern. |
| Release authority | A person designated to approve a particular version for a specified audience. For Consequential work the author cannot serve in this role. |
| Decision owner | The person authorized to decide what action to take in light of the intelligence. |

For overlap between roles and specialist support, see [CTI-AI-1](../CTI-AI-1.md) and [CTI-AI-3](../CTI-AI-3.md).

## Review and release

The [policy's review categories](../policy/AI-Use-Policy.md#1-scope-and-decisions) determine which category applies. Use the highest applicable category, even if the AI contribution was small.

| Term | Meaning here |
| --- | --- |
| Editorial | Mechanical spelling, layout or formatting work that preserves meaning, selection and emphasis, provided no Consequential condition applies. |
| Standard | Ordinary assistance beyond mechanical edits, such as translation, grouping, ranking, summarizing or drafting, when no Consequential condition applies. |
| Consequential | AI-assisted work involving the team's own assignment of responsibility, identifying a person as a threat, strategic warning, serious effects on rights, safety, finances or operations, or a public intelligence assessment. |
| Product review record | The protected account of what AI did, the checks performed, concerns resolved, people responsible, release decision and distribution of the product. |
| AI notice | A statement for recipients explaining AI's contribution and relevant human checks or limitations. It can be needed even after a person rewrites the text. |
| Completion | Finishing a particular version of a product. A completed version may still be awaiting approval or delivery. |
| Release authorization | A person's permission for an exact version to go to an identified audience. |
| Issuance | Actual delivery or distribution of a particular version, recorded separately from completion and approval. |
| Correction | A change that fixes an error in an earlier version. A later development can warrant an update even when earlier reporting was accurate. |
| Withdrawal | Telling recipients to stop relying on an issued product or a defined part of it. Trace affected copies and later products that used the withdrawn material. |

## Oversight

| Term | Meaning here |
| --- | --- |
| Adoption | The organization's signed decision to apply a particular policy. Individual uses still require approval. |
| Approved use | Permission for a defined task, configuration, information, access, recipients, safeguards and period. |
| Control | A safeguard with steps a team can follow and evidence someone can check. Bearing uses seven controls, identified as CTI-AI-1 through CTI-AI-7. |
| Evaluation | Checking the full workflow against expected results, including what people do when the system makes a mistake. |
| Baseline | A point of comparison, such as the results and time required for the same task performed manually. |
| Material change | A change significant enough to affect the basis of an approval or assessment. A new data connection can change an approved use. New evidence can change a judgment. |
| Residual risk | The risk that remains after safeguards are in place. An approval records who accepted it and under which conditions. |
| Suspension and reinstatement | A pause in permission to use a workflow and the policy owner's written decision allowing it to resume after the cause has been addressed and checked. |

Use the [assessment checklist](appendix_b_assessment_checklist.md) to check safeguards and the [implementation records](../policy/Implementation-Records.md) to document decisions. An assessment result by itself cannot approve a use.
