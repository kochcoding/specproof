# Lean requirements engineering and proof of fulfillment toward customers (methods, standards, acceptance) — research notes, as of 2026-12-04

Scope: method and artifacts only, not tool selection. Legal parts are general information from public sources and **not legal advice**. "[unverified]" marks points I could not check against a primary or full-text source.

## 1. Relevant standards and guidelines, and what to take from each

### Takeaway
No single standard is binding for a small supplier. A lean process that holds up takes a few things: the quality criteria and attribute set from ISO/IEC/IEEE 29148 / IREB, the writing rules from INCOSE GtWR or EARS, the verification methods (Inspection / Analysis / Demonstration / Test) and the verification matrix from systems engineering (15288, NASA, SEBoK), and the German Lastenheft → Pflichtenheft split (DIN 69901-5 / VDI 2519) as the contract-facing document pair. The V-Modell XT is a reference for *products and decision points* (tailorable), not something to adopt as a whole.

### Cited Findings
**ISO/IEC/IEEE 29148 (requirements engineering)**
- The current edition is ISO/IEC/IEEE 29148:2018. Previews of the table of contents show separate clauses for characteristics of individual requirements (5.2.5), characteristics of a set of requirements (5.2.6), requirement language criteria (5.2.7) and requirement attributes (5.2.8) — [iTeh sample of 29148:2018](https://cdn.standards.iteh.ai/samples/72089/62bb2ea1ef8b4f33a80d984f826267c1/ISO-IEC-IEEE-29148-2018.pdf); [VDE preview](https://www.vde-verlag.de/iec-normen/preview-pdf/info_isoiecieee29148{ed2.0}en.pdf)
- According to search snippets, ISO lists the 2018 edition as reviewed and confirmed in 2024, and a third edition (ISO project 94091, at committee-draft stage) "will replace ISO/IEC/IEEE 29148:2018". The ISO pages refused direct fetch, so the stage is [unverified] — [ISO 72089](https://www.iso.org/standard/72089.html); [ISO 94091](https://www.iso.org/standard/94091.html)
- A vendor summary (dated 2026-07-16) describes the individual-requirement characteristics, among them Necessary ("If removing any requirement wouldn't leave a gap … it is not necessary"), Complete, Singular, Unambiguous, Correct, Verifiable (no subjective terms such as "user-friendly"), Appropriate and Feasible. For the set it names Complete, Consistent, Feasible, Comprehensible and Validatable. It also notes that 29148 permits user stories in place of formal "shall" statements — [Modern Requirements, "ISO 29148 Explained"](https://www.modernrequirements.com/?p=32595)
- 29148 is guidance, not a regulatory requirement, and there is no certification against it (vendor claim) — [Modern Requirements](https://www.modernrequirements.com/?p=32595)

**IREB CPRE Foundation Level (syllabus v3.2.0, 2024-02-26)**
- Quality criteria for single requirements: Adequate (true and agreed stakeholder needs), Necessary, Unambiguous, Complete (self-contained), Understandable, Verifiable. Criteria for multi-requirement work products: Consistent, Non-redundant, Complete, Modifiable, Traceable, Conformant — [IREB CPRE FL Syllabus 3.2.0](https://media.gasq.org/public/legacy/files/content/gasq/downloads/certification/IREB/cpre_foundationlevel_syllabus_en_v.3.2.pdf)
- A value-based stance that suits lean RE: "the degree of fulfillment for a quality criterion shall correspond to the value created by this requirement … the higher the value of a requirement, the more relevant are the quality criteria". "Adequacy and understandability are the most important quality criteria" — [IREB syllabus](https://media.gasq.org/public/legacy/files/content/gasq/downloads/certification/IREB/cpre_foundationlevel_syllabus_en_v.3.2.pdf)
- Work products by life span: *temporary* (no metadata), *evolving* ("need some metadata; change control may apply") and *durable* ("have been baselined or released; need a full set of metadata; change control must be followed") — [IREB syllabus](https://media.gasq.org/public/legacy/files/content/gasq/downloads/certification/IREB/cpre_foundationlevel_syllabus_en_v.3.2.pdf)
- Templates: phrase templates (single requirement or user story; the syllabus cites ISO 29148, EARS/Mavin 2009, Rupp 2014 and Cohn's user-story template), form templates (use cases, measurable quality requirements) and document templates (ISO 29148, Robertson/Volere) — [IREB syllabus](https://media.gasq.org/public/legacy/files/content/gasq/downloads/certification/IREB/cpre_foundationlevel_syllabus_en_v.3.2.pdf)

**INCOSE Guide to Writing Requirements (GtWR) v4**
- GtWR v4 (INCOSE-TP-2010-006-04) has 42 rules. Individual characteristics: C1 Necessary, C2 Appropriate, C3 Unambiguous, C4 Complete, C5 Singular, C6 Feasible, C7 Verifiable, plus C8/C9. Set characteristics: C10–C15, including complete, consistent, feasible and correct — [Jama Software summary (2026-08-20)](https://www.jamasoftware.com/requirements-management-guide/writing-requirements/incose-requirements-writing-guide/). The release date is given as June 2023 there and as July 2023 in a search snippet of the INCOSE summary sheet (conflict). The official summary sheet returned 403 to fetch: [INCOSE GtWR v4 summary sheet](https://www.incose.org/docs/default-source/working-groups/requirements-wg/guidetowritingrequirements/incose_rwg_gtwr_v4_summary_sheet.pdf)
- C8 = Correct and C9 = Conforming, and the set characteristics C13 Comprehensible and C14 Able to be validated: from my prior knowledge of GtWR v4, not confirmed in a fetched source [unverified]
- The GtWR covers *how to write* requirements, not elicitation or analysis. The full guide is sold; the summary sheet is free — search-snippet summary of [INCOSE GtWR material](https://www.incose.org/docs/default-source/working-groups/requirements-wg/guidetowritingrequirements/incose_rwg_gtwr_v4_summary_sheet.pdf) [partly unverified]

**ISO/IEC/IEEE 15288 / 12207 (life-cycle processes; verification vs. validation)**
- The current 15288 edition is 2023 (dated 2023-05-16). Its technical processes include Verification (6.4.9) and Validation (6.4.11). Each process is defined by purpose, outcomes and activities — [Wikipedia: ISO/IEC 15288](https://en.wikipedia.org/wiki/ISO/IEC_15288). Clause numbers differ between the 2015 and 2023 editions, per DIN TOC previews in search results — [DIN TOC](https://www.din.de/de/mitwirken/normenausschuesse/nia/veroeffentlichungen/wdc-beuth:din21:368724307/toc-3440540/download)
- The 15288 definition of verification (quoted in SEBoK): "confirmation, through the provision of objective evidence, that specified requirements have been fulfilled" — [SEBoK v2.15, System Verification](https://sebokwiki.org/wiki/System_Verification)
- NASA puts it shortly: verification = "Was the end product realized right?", traced to the approved requirements set; validation = "Was the right end product realized?", traced to the ConOps/stakeholder expectations — [NASA SEH 5.3 Product Verification](https://www.nasa.gov/seh/5-3-product-verification)

**German Lastenheft / Pflichtenheft (DIN 69901-5, VDI 2519)**
- DIN 69901-5 defines the Lastenheft as the client's (Auftraggeber's) set of demands on the contractor's deliveries and services. The Pflichtenheft holds the contractor's realization specifications, worked out from the Lastenheft. VDI 2519 adds the method — [Lexware: Lastenheft](https://www.lexware.de/wissen/unternehmerlexikon/lastenheft/); [Lexware: Pflichtenheft](https://www.lexware.de/wissen/unternehmerlexikon/pflichtenheft/); [DIN 69901-5 at DIN](https://din.de/de/wdc-beuth:din21:45903350)
- One source says there is no statutory definition or binding regulation of the Lastenheft content, so the terms rest on standards, not law (search snippet; source among the Lexware/sevdesk pages) — [sevdesk Lexikon](https://sevdesk.de/lexikon/lastenheft/) [attribution unverified]
- VDI 2519 Blatt 1, "Vorgehensweise bei der Erstellung von Lasten-/Pflichtenheften", is dated 2001-12. Its abstract frames it for material-flow and automation systems and for "collaboration between operators, planners and manufacturers". The VDI page does not state current/withdrawn status — [VDI 2519 Blatt 1](https://www.vdi.de/mitgliedschaft/vdi-richtlinien/details/vdi-2519-blatt-1-procedures-for-the-compilation-of-tender-and-performance-specifications)

**V-Modell XT**
- V-Modell XT ("extreme tailoring", 2005) is built to be tailored to project type and size. Example products tied to decision points include "Anforderungen (Lastenheft)" and "Gesamtsystemspezifikation (Pflichtenheft)" — [FU Berlin lecture slides 2023](https://www.inf.fu-berlin.de/inst/ag-se/teaching/V-SWT2-2023/02_vmodell.pdf)
- V-Modell XT Bund 2.3 (ITZBund) is the reference model for federal system-development projects. Its tailoring reference is in Part F — [V-Modell XT Bund 2.3 PDF](https://www.itzbund.de/static/download/Produkte/VMXT/V-Modell-XT-Bund-2.3.pdf)

### Inferences
- What the standards agree on (29148, IREB, INCOSE): each requirement must be *necessary, unambiguous, singular, complete and verifiable*, and the *set* must be consistent and complete. For proof toward customers, **verifiable** and **singular** are the criteria that matter most: a compound or vague requirement cannot get a clean pass/fail line in a verification matrix.
- Lastenheft (customer: "what/why") → Pflichtenheft (supplier: "how", referencing every Lastenheft item) → verification matrix (supplier: "proven how") gives a natural German-language document chain. The Pflichtenheft is the natural place for the supplier's agreed acceptance criteria and verification method per requirement.
- The IREB temporary/evolving/durable distinction is a good lean rule: only items that enter the agreed baseline need the full attribute set and change control. Drafts and notes do not.

### Gaps
- I could not read the normative text of 29148:2018 clause 5.2.8 (paywalled). The exact attribute list is therefore unconfirmed (see section 2).
- I could not confirm the current edition of ISO/IEC/IEEE 12207 (2017 to my knowledge [unverified]) or any 2025/2026 revision.
- I found no current information on whether VDI 2519 Blatt 1 (2001) has been revised or withdrawn.
- I found no published "V-Modell XT light" for very small companies. The V-Modell XT has only its built-in tailoring.

## 2. Requirement attributes that matter for proof

### Takeaway
A minimal, defensible attribute set is: **ID (stable, unique) · version/revision · title/text · source (who or which document) · rationale · priority · type · status (life cycle) · acceptance criterion · verification method (I/A/D/T) · verification reference + result · owner · baseline/CR reference.** Standards and templates converge on roughly this set. IREB says to choose attributes by stakeholder information need, not by maximum.

### Cited Findings
- A ReqView template that follows ISO/IEC/IEEE 29148 defines these attributes: Id ("Unique identifier within the document"), Heading, Text, Owner ("person or element of the organization that maintains the requirement"), Priority ("importance for the stakeholder relative to the whole project"), Source ("name of the person who raised the requirement or reference to a related standard"), Rationale, Difficulty, Type (Functional / Non-functional / Information / Section), Status, and Verification Method ("Test, Demonstration, Inspection or Analysis") — [ReqView ISO 29148 templates](https://reqview-homepage.netlify.app/doc/iso-iec-ieee-29148-templates)
- IREB: attributes "document important metadata"; the set "depends on the information needs of the different stakeholders", and ISO 29148 is named as an overview of the most relevant ones. *Views* (selective, projective, aggregating) are stored filter/sort combinations used for reports — [IREB syllabus 6.5](https://media.gasq.org/public/legacy/files/content/gasq/downloads/certification/IREB/cpre_foundationlevel_syllabus_en_v.3.2.pdf)
- IREB version control needs "A version number to uniquely identify the version of a work product", "A history of what was changed" and "A concept for work product storage". A version number usually has at least two parts, version and increment — [IREB syllabus 6.3](https://media.gasq.org/public/legacy/files/content/gasq/downloads/certification/IREB/cpre_foundationlevel_syllabus_en_v.3.2.pdf)
- IREB: every requirement has a life cycle (created, evaluated, refined, reviewed, reworked, consolidated, agreed …). "The actual status of a work product should always be clear, including (usually) the history of its transitions" — [IREB syllabus 6.2](https://media.gasq.org/public/legacy/files/content/gasq/downloads/certification/IREB/cpre_foundationlevel_syllabus_en_v.3.2.pdf)
- The four verification methods, defined by NASA:
  - **Inspection**: "The visual examination of a realized end product". It covers physical features and can include reviewing drawings and records.
  - **Analysis**: "The use of mathematical modeling and analytical techniques to predict the suitability of a design".
  - **Demonstration**: "Showing that the use of an end product achieves the individual specified requirement", a basic confirmation without detailed data.
  - **Test**: "produces data at discrete points for each specified requirement under controlled conditions". It is the most resource-intensive method.

  — [NASA SEH 5.3](https://www.nasa.gov/seh/5-3-product-verification)
- SEBoK adds **Analogy/Similarity** (reusing evidence from comparable elements, but only if design, use and environment match) and **Sampling** (sample size and tolerance specified in advance). It lists as a pitfall "using only testing, when inspection and analysis can catch errors earlier" — [SEBoK System Verification](https://sebokwiki.org/wiki/System_Verification)
- "Certification" also appears as a fifth method in some verification-matrix guidance (search snippet, likely from Engel, *Verification, Validation and Testing of Engineered Systems*) — [O'Reilly, Engel ch. 4.2](https://oreilly.com/library/view/verification-validation-and/9781118029312/c04-sec1-0002.xhtml) [attribution unverified]
- Wiegers: unprioritized requirements are a classic trap ("over 90% are high priority", no basis for descoping). Tracing every requirement to a source counters gold plating — [Wiegers, 10 Requirements Traps](https://www.cs.hmc.edu/~markk/SWE_copies/reqtraps.html)

### Inferences
- For *proof of fulfillment*, the load-bearing attributes are: **ID + revision** (what exactly was agreed), **source** (who asked: Lastenheft clause, meeting minute, CR), **acceptance criterion** (the pass/fail rule, written so the customer agrees it is objective), **verification method** (I/A/D/T, chosen when the requirement is agreed, not at the end), and **verification result with evidence link** (date, product version, tester, pass/fail).
- For non-software projects (consulting, content), Inspection (review of a deliverable against a checklist) and Demonstration (walk-through with the customer) will dominate. A tool that only links requirements to automated unit tests is not enough. It must also record *manual* verification evidence (signed checklist, review minutes, photo or measurement record).
- A suggested lean status model: Draft → Proposed → Agreed (in baseline) → Implemented → Verified (pass) → Accepted (by customer), with side states Rejected / Deferred / Deleted (kept, never physically removed). This is synthesized from the IREB life-cycle idea, not taken from any one source.

### Gaps
- I could not confirm whether ISO 29148:2018 §5.2.8 itself lists "version number", "risk", "stability" or "verification method" as attributes. The ReqView template omits version and risk. My recollection [unverified] is that the standard lists identification, version number, owner, stakeholder priority, risk, rationale, difficulty and type.
- I did not obtain the INCOSE GtWR v4 attribute list (in the INCOSE NRVV material it runs to ~50 attributes).

## 3. Requirement-writing patterns: EARS, user stories with acceptance criteria, Gherkin — fit for customer contracts

### Takeaway
For a contract-grade catalog, **EARS-style "shall" statements plus an explicit acceptance criterion and verification method** are the most robust choice. They are readable for customers, unambiguous, and map one-to-one to a pass/fail line. User stories are fine as a *source* or planning view but need explicit acceptance criteria to be verifiable. Gherkin is a good *executable acceptance test* format for software behaviour, but a poor sole contract language (for non-functional, hardware or non-software deliverables, and for non-technical customers).

### Cited Findings
- **EARS** was developed by Alistair Mavin et al. at Rolls-Royce while analysing airworthiness regulations for an engine control system, and published at RE'09 (2009) — [Wikipedia: EARS](https://en.wikipedia.org/wiki/Easy_Approach_to_Requirements_Syntax)
- EARS patterns:
  - **Ubiquitous** (no keyword): "The mobile phone SHALL have a mass of less than 150 grams".
  - **Event-driven** (WHEN): "WHEN 'mute' is selected, the laptop SHALL suppress all audio output".
  - **State-driven** (WHILE)
  - **Optional feature** (WHERE)
  - **Unwanted behaviour** (IF … THEN): "IF an invalid credit card number is entered, THEN the website SHALL display …".
  - **Complex** (combinations).

  — [Wikipedia: EARS](https://en.wikipedia.org/wiki/Easy_Approach_to_Requirements_Syntax)
- EARS structure: zero or many preconditions, zero or one trigger, exactly one system name, one or many responses (search-snippet summary) — [Wikipedia: EARS](https://en.wikipedia.org/wiki/Easy_Approach_to_Requirements_Syntax)
- Named EARS users include Airbus, Bosch, Dyson, Honeywell, Intel, NASA, Rolls-Royce and Siemens. Since 2025 it is built into Amazon's Kiro IDE for spec-driven development. Stated benefits: less ambiguity, a low adoption barrier, help for non-native writers, easier derivation of test cases, works in any editor. Stated limits: unwieldy beyond about three preconditions; some content fits better as formulae, decision tables or state diagrams; a poor fit for non-functional or architectural constraints that are not conditional behaviour — [Wikipedia: EARS](https://en.wikipedia.org/wiki/Easy_Approach_to_Requirements_Syntax)
- A 2024 *Requirements Engineering* journal study compares EARS with MASTeR, Adv-EARS, Boilerplates and SPIDER and finds EARS widely cited — [Springer RE journal 2024](https://link.springer.com/article/10.1007/s00766-024-00427-0) (search snippet)
- IREB lists phrase templates for single requirements (ISO 29148, EARS, Rupp) and Cohn's user-story template as standard practice. Customers may prescribe their own templates — [IREB syllabus 3.4](https://media.gasq.org/public/legacy/files/content/gasq/downloads/certification/IREB/cpre_foundationlevel_syllabus_en_v.3.2.pdf)
- **Specification by Example / Gherkin**: illustrating requirements with concrete examples makes them less abstract and gives clearer acceptance criteria; passing examples show the criteria still hold — [Manning, *Writing Great Specifications*, ch. 1](https://livebook.manning.com/book/writing-great-specifications/chapter-1)
- Practitioner warning: Gherkin "done poorly … is probably worse than a simple list of acceptance criteria" — [slide deck "Cuke: we are doing it wrong"](https://www.slideshare.net/slideshow/cuke-we-aredoingitwrong/45224948)
- Book contents list over-specification, hand-offs and under-documentation as common SBE pitfalls — [Manning ToC](https://livebook.manning.com/book/writing-great-specifications/table-of-contents)
- A 2018 experiment compared Fit tables and Gherkin as requirement specifications. It addresses applicability, not contractual use — [Springer chapter 10.1007/978-3-319-91602-6_7](https://link.springer.com/chapter/10.1007/978-3-319-91602-6_7)
- Claim seen in search results: acceptance tests are "more precise and accurate sources of information about the customer's needs than descriptions in natural language" — the source is one of the SBE results above [attribution unverified]
- CMS (2026) recommends that IT contracts define "objektive, überprüfbare Kriterien" per milestone and describe test steps and test cases precisely — [CMS, Meilensteine und Abnahme in IT-Projekten](https://cms.law/de/deu/legal-updates/meilensteine-und-abnahme-in-it-projekten)

### Inferences
- Recommended pattern for the catalog: one EARS-style "shall" sentence per requirement, plus a separate **acceptance criterion** field (measurable: value, tolerance, condition), plus a **verification method**. For software behaviour, the acceptance criterion can point to a Gherkin scenario or test case. The contract text stays readable while the test stays executable.
- For non-functional requirements and non-software deliverables, use measurable form templates (quality requirement: metric, target, measurement method — as IREB mentions form templates for measurable quality requirements) and checklists for Inspection.
- User stories ("As a … I want … so that …") carry rationale well but are not singular or verifiable on their own. If used, each needs numbered acceptance criteria that become the verifiable units in the matrix.

### Gaps
- I found no legal source on whether Gherkin feature files or user stories have been used and tested as the binding performance description in a German Werkvertrag.
- I found no quantitative study comparing customer comprehension of EARS and Gherkin in contract settings.

## 4. Requirements Traceability / Verification Matrix (RTM / RVTM / VCRM)

### Takeaway
Customers and auditors expect a table that, **for one identified requirement baseline and one identified product version**, lists every "shall" requirement with its source, verification method, verification procedure/case ID, result (pass/fail/open), and pointer to evidence, plus deviations and corrective actions. That table is the core artifact of the proof of fulfillment and the natural attachment to the acceptance protocol.

### Cited Findings
- NASA: record verification results in "a requirements compliance or verification matrix", which traces compliance "for each product requirement". Its content: the requirement verified and "its bidirectional traceability", the verification method, special equipment or procedures, results, and corrective actions — [NASA SEH 5.3](https://www.nasa.gov/seh/5-3-product-verification)
- NASA's verification report should state the "version of the set of specified requirements used", the "version of the product verified", the "version or standard for tools, data, and equipment used", "results of each verification including pass or fail declarations", the recorded data, and "any anomalies, variations or out-of-compliance results" — [NASA SEH 5.3](https://www.nasa.gov/seh/5-3-product-verification)
- NASA Appendix D: "Only 'shall' requirements should be included in these matrices". The matrix "should identify each 'shall' by unique identifier" and "be definitive as to the source, i.e., document from which the requirement is taken". It may be split into several matrices, e.g. one per requirements document — [NASA SEH Appendix D](https://www.nasa.gov/reference/appendix-d-requirements-verification-matrix)
- A typical RVM has (1) a requirement identification code, (2) traceability to higher-level documents, (3) verification methods, (4) the stage(s) where verification takes place, and (5) a verification procedure ID (search snippet) — [O'Reilly, Engel ch. 4.2](https://oreilly.com/library/view/verification-validation-and/9781118029312/c04-sec1-0002.xhtml) [attribution unverified]
- FAA VRTM guide: the matrix traces a lower-level requirement to its source or "parent requirement" and is used "to maintain status of requirement verification" (search snippet; the PDF returned 403) — [FAA VVSPT-E5-GDE-017 VRTM v3.0](https://www.faa.gov/sites/faa.gov/files/2022-02/VVSPT-E5-GDE-017_VRTM_V3.0.pdf)
- Status is commonly tracked as a separate column (e.g. passed, failed, in progress, not started) — [Altium: What is an RTM](https://resources.altium.com/p/requirements-traceability-matrix) (search snippet)
- SEBoK lists the verification matrix as an output with fields: action, submitted element, technique, execution step, system block, expected result, obtained result. Analysis means recording each result as compliant or non-compliant, and issue reports and change requests follow — [SEBoK](https://sebokwiki.org/wiki/System_Verification)
- IREB: traceability is backward to origin (stakeholders, documents, justifications), forward to later work products (e.g. test cases), and to dependent requirements. It can be implicit (structure, conventions) or explicit (links by unique ID). Forms: hyperlinks, references, matrices, tables, graphs. Standards, laws and regulations often demand it explicitly — [IREB syllabus 6.6](https://media.gasq.org/public/legacy/files/content/gasq/downloads/certification/IREB/cpre_foundationlevel_syllabus_en_v.3.2.pdf)
- A German IT-law student paper recommends better *traceability* (including documented workshop decisions) to make the Soll/Ist comparison at Abnahme manageable — [Hein 2016, Werkvertragliche Abnahme in IT-Projekten (LMU/sosy-lab)](https://www.sosy-lab.org/Teaching/2016-WS-JurPM/Werkvertragliche_Abnahme%20%28Ausarbeitung%29.pdf)

### Inferences
- A lean RVTM with columns that satisfy the sources above: `Req-ID | Rev | Title/short text | Source (Lastenheft §, CR-ID) | Priority | Acceptance criterion | Verification method (I/A/D/T) | Verification stage (e.g. FAT/SAT/review) | Verification case/procedure ID | Product version verified | Date | Verifier | Result (Pass/Fail/Pass with deviation/Not verified) | Evidence link | Deviation/defect ID | Customer remark`
- The matrix header must carry the **baseline identifier** (requirements version) and the **product/build version** — the two version stamps NASA requires in the report. Without them the matrix proves nothing.
- Coverage indicators a customer will look at: (a) every baselined requirement has at least one verification entry (forward coverage); (b) every verification entry traces to a requirement (no orphan tests); (c) no requirement is "not verified" at acceptance, or the gaps are explicitly listed as deviations.

### Gaps
- I could not see the actual column headers of NASA Table D-1 (an image) or the FAA VRTM template (403). The column list above is synthesized from text descriptions.
- I found no German-language guidance on a "Verifikationsmatrix" or "Nachweismatrix" for SMEs. The term "Nachweisführung" is used in automotive and railway, but I did not research it.

## 5. Baselines, customer sign-off and change control for small teams

### Takeaway
Freeze the agreed requirement set as a **named, immutable baseline** (e.g. "LH-Baseline 1.0"). Have the customer approve **that identified version** in a durable, attributable form (a signed PDF, or at least an e-mail that names the exact baseline ID or hash). From then on, change only via **numbered change requests** with impact analysis and an explicit customer decision, and merge approved CRs into a new baseline version. Git tags work well as the technical freeze mechanism, but the approval record has to be kept alongside them.

### Cited Findings
- IREB: "A baseline is a stable, change-controlled configuration of work products, used for release planning or other delivery milestones". A configuration contains at most one version of each work product and has these properties: logical connection, consistency, uniqueness, unchangeability, basis for reset — [IREB syllabus 6.4](https://media.gasq.org/public/legacy/files/content/gasq/downloads/certification/IREB/cpre_foundationlevel_syllabus_en_v.3.2.pdf)
- IREB on change: changes are handled "by creating a formal change request, or by adding a new item to the product backlog". In linear approaches a Change Control Board often decides; in iterative ones the product owner prioritizes the backlog — [IREB syllabus 6.7](https://media.gasq.org/public/legacy/files/content/gasq/downloads/certification/IREB/cpre_foundationlevel_syllabus_en_v.3.2.pdf)
- NASA: specifications and design documentation "establish the configuration baseline". "Without a verified baseline and appropriate configuration controls", later modifications become costly; the verification plan should be "baselined before entering this verification" — [NASA SEH 5.3](https://www.nasa.gov/seh/5-3-product-verification)
- Wiegers' requirements traps:
  - **Scope creep (#7)**: symptom "sign-off on the requirements documents is just a game or a meaningless ritual"; fix "establish a meaningful process for baselining your requirements specifications"; "All participants must agree on what they are saying when they approve the requirements".
  - **Change process (#8)**: "a tool is not a substitute for a process"; use a CCB that makes binding decisions.
  - **Impact analysis (#9)**: "systematically analyze the impact of each proposed change", using traceability to find affected parts.
  - **Version control (#10)**: tell drafts from baselines; "Periodically merge approved changes into the SRS"; keep the full history.

  — [Wiegers, 10 Requirements Traps (2000)](https://www.cs.hmc.edu/~markk/SWE_copies/reqtraps.html)
- Analysis paralysis (Wiegers #6): "no baseline is ever set". Fix: aim for requirements that allow development at acceptable risk, mark gaps as TBD, name decision makers early — [Wiegers](https://www.cs.hmc.edu/~markk/SWE_copies/reqtraps.html)
- Small CCB: Jama argues that "a small and well-functioning change control board early in a project" is effective even for small projects — [Jama: The Change Control Board](https://www.jamasoftware.com/?p=8607)
- Vendor blogs describe tiered approval (low-risk changes approved by one authority, high-impact ones escalated), recording both approved and denied requests, and assessing impact on scope, schedule, budget, quality, risk and resources (search snippets) — [Atlassian](https://www.atlassian.com/itsm/change-management/change-control-process); [ProjectManager](https://www.projectmanager.com/blog/change-control) [specific attributions unverified]
- German IT-law view: distinguish a **Change Request** (a fundamental change to a requirement, usually extra effort) from a **Konkretisierung** (a refinement within the agreed scope). The contract should state who may decide refinements and how they are documented (e.g. workshop minutes). For CRs, record which parts of the Lastenheft and Pflichtenheft they change. CRs accepted "per Zuruf" under time pressure are a typical source of Abnahme disputes — [Hein 2016](https://www.sosy-lab.org/Teaching/2016-WS-JurPM/Werkvertragliche_Abnahme%20%28Ausarbeitung%29.pdf)
- Git tags as baselines: a requirements-as-code guide recommends annotated, semantically versioned tags for stable requirement sets and diffing requirement files between tags for change review (search snippet) — [requiem docs, version control](https://danieleades.github.io/requiem/integration/version-control.html) [attribution unverified]
- Counterpoint: a tag alone is not a full baseline. A baseline implies that related artifacts, tests and approvals are consistent with that state, and the annotation (who/why) matters for audits (vendor blog) — [ONES blog](https://ones.com/blog/?p=1125623)
- Commit-trailer traceability (a "Requirement:" footer in commit messages) is proposed in an Eclipse functional-safety process discussion. It is a proposal, not a standard — [Eclipse FS process issue #1](https://gitlab.eclipse.org/eclipsefdn/emo-team/policies/functional-safety-process/-/issues/1)
- Docs-as-code fits teams that already work in Git, but gets hard when reviewers or approvers are non-technical — [Slite: Docs as code](https://slite.com/learn/docs-as-code)
- Form of approval: German **Textform** (§ 126b BGB) needs a readable declaration naming the declaring person, on a durable medium that lets the recipient keep it and "die Erklärung unverändert wiederzugeben". E-mail is commonly treated as Textform [general knowledge, not from fetched source]; the definition is from — [§ 126b BGB](https://www.gesetze-im-internet.de/bgb/__126b.html)

### Inferences
- A lean baseline procedure:
  1. Export the agreed set as a PDF or HTML report carrying baseline ID, date, requirement count and a content hash (or Git commit SHA).
  2. The customer approves *that* document by signature or a reply e-mail quoting the baseline ID.
  3. Archive the approval next to the tag (e.g. `/approvals/BL-1.0-customer-approval.pdf`).
  4. Tag the repo `req-baseline-1.0`.
- A lean CR record: `CR-ID | requested by/date | description | affected Req-IDs | impact (effort, cost, schedule, risk, affected verifications) | classification (CR vs. Konkretisierung vs. defect) | decision (approved/rejected/deferred) | decided by (customer name) | date | resulting baseline`. One person on each side (supplier project lead + customer contact) is enough as the "CCB" for a company of a handful of people.
- Every requirement revision should reference the CR (or Konkretisierung minute) that caused it. This is what makes the final RVTM defensible: each Soll item is traceable to an agreed document.

### Gaps
- I found no authoritative source on the evidential value of different sign-off forms (wet signature, qualified e-signature, simple e-mail, ticket approval) for requirement baselines specifically. This needs legal advice.
- I found no empirical study on baseline/CR practices in companies with fewer than ten employees.

## 6. Formal acceptance ("Abnahme") under German Werkvertrag law (§ 640 BGB) — general information, not legal advice

### Takeaway
Under a Werkvertrag, Abnahme is the legal pivot: it makes payment due, starts the limitation period and shifts the burden of proof for defects to the customer. The law prescribes no form and no procedure. A contractually agreed **acceptance procedure** (test cases from the RVTM, defect classes, deadlines) and a **written acceptance protocol** that references the requirement baseline and the verification matrix give both sides a clear Soll/Ist comparison. Services contracts (Dienstvertrag), typical for consulting, have no statutory Abnahme, so milestone approvals must be agreed in the contract.

### Cited Findings
- § 640(1) BGB: the customer must accept the work produced as contracted ("Der Besteller ist verpflichtet, das vertragsmäßig hergestellte Werk abzunehmen"). Acceptance cannot be refused for minor defects ("Wegen unwesentlicher Mängel kann die Abnahme nicht verweigert werden") — [§ 640 BGB](https://www.gesetze-im-internet.de/bgb/__640.html)
- § 640(2): acceptance is deemed given if the contractor sets a reasonable deadline after completion and the customer does not refuse within it *stating at least one defect*. For consumers, this applies only if they were warned of the consequence in text form — [§ 640 BGB](https://www.gesetze-im-internet.de/bgb/__640.html)
- § 640(3): a customer who accepts despite knowing of a defect keeps the rights under § 634 Nr. 1–3 only if they reserve them at acceptance — [§ 640 BGB](https://www.gesetze-im-internet.de/bgb/__640.html)
- Since the 2018 reform, any stated defect (not only a material one) blocks the deemed acceptance; one minor defect probably suffices — [Schneider, Otto Schmidt IT-Recht-Blog, 2017-11-30](https://www.otto-schmidt.de/blog/it-recht-blog/2018-neues-jahr-neues-bgb-die-wichtigsten-anderungen-im-it-vertragsrecht-ITBLOG0003722.html)
- Whether naming a non-existent or pretextual defect blocks the fiction is debated; a pretextual one may be abusive — [123recht](https://www.123recht.de/Abnahme-Aufforderung-zur-Herbeifuehrung-der-Abnahmefiktion-__a158618.html)
- LG Nürnberg-Fürth (2021-05-03, 12 O 6673/20; a construction case, first instance) held that stating the defect *symptoms* is enough — [gesetze-bayern.de](https://www.gesetze-bayern.de/Content/Pdf/Y-300-Z-BECKRS-B-2021-N-45697?all=True) (search snippet)
- Legal effects of Abnahme (IHK Frankfurt):
  - Payment falls due: "Erst mit der Abnahme wird der Vergütungsanspruch fällig".
  - Risk passes (§ 644).
  - Burden of proof: "Nach der vorbehaltlosen Abnahme liegt die Beweislast für Mängel daher beim Besteller".
  - The limitation period (usually two years, five for buildings) runs "beginnend mit der Abnahme".

  — [IHK Frankfurt: Werkvertrag](https://www.frankfurt-main.ihk.de/recht/uebersicht-alle-rechtsthemen/vertragsrecht-und-e-commerce-recht/werkvertrag-5196080)
- IHK Frankfurt: "die Erstellung, Einführung und Anpassung von Software" is a typical Werkvertrag. Individual software is a Werkvertrag; ready-made standard software is a Kaufvertrag. For consumer contracts on digital products (since 2022, §§ 327 ff.), provision ("Bereitstellung") replaces Abnahme. Werkvertrag vs. Dienstvertrag depends on whether a specific *result* is owed — [IHK Frankfurt](https://www.frankfurt-main.ihk.de/recht/uebersicht-alle-rechtsthemen/vertragsrecht-und-e-commerce-recht/werkvertrag-5196080)
- Under a Dienstvertrag no Abnahme is required by law; it should be built in by contract, e.g. as milestone releases tied to criteria — [CMS 2026](https://cms.law/de/deu/legal-updates/meilensteine-und-abnahme-in-it-projekten)
- CMS (2026-01-27, updated 2026-06) recommends:
  - Describe test steps, test cases and who supplies test data, with a maximum duration per step.
  - Set objective, verifiable criteria per milestone.
  - Grade defects (minor to critical, material vs. non-material): "Nicht jeder kleine Fehler sollte automatisch dazu führen, dass ein Test als nicht bestanden gilt", with thresholds at which an accumulation of minor defects means failure.
  - Use a documented, structured review process with protocols, roles, deadlines and escalation.
  - Tie payments to milestones and keep a substantial share for the final one.
  - Partial acceptances suit contractors, but customers usually do better with an overall or at least a final acceptance covering integration and interfaces.

  — [CMS, Meilensteine und Abnahme in IT-Projekten](https://cms.law/de/deu/legal-updates/meilensteine-und-abnahme-in-it-projekten)
- The law prescribes no form or procedure. A joint acceptance appointment, an acceptance test with the customer involved, and an Abnahmeprotokoll recording defects are recommended practice. The acceptance check runs in three phases (citing Bartsch 2006):
  1. The contractor declares the work ready for acceptance (Bereitstellung zur Abnahme).
  2. The customer runs the acceptance tests.
  3. The customer declares acceptance.

  The protocol sits between phases 2 and 3 — [Hein 2016](https://www.sosy-lab.org/Teaching/2016-WS-JurPM/Werkvertragliche_Abnahme%20%28Ausarbeitung%29.pdf)
- Hein 2016 on documents (citing Schneider 2016): without clearly documented requirements, courts and experts struggle to fix the Soll; as with a missing Pflichtenheft, a "mittlerer Ausführungsstandard" applies. Relevant documents (Anforderungskatalog, Pflichtenheft, fachliche Spezifikation, Feinspezifikation, Blueprint) may conflict, so the contract should set their order of precedence — [Hein 2016](https://www.sosy-lab.org/Teaching/2016-WS-JurPM/Werkvertragliche_Abnahme%20%28Ausarbeitung%29.pdf)
- Same source: agreeing "the way the requirement will be checked" together with the requirement reduces the gap between documented requirements and emotional expectations at acceptance. The acceptance test checks fitness for the intended tasks; the system test checks Ist against the specified Soll — [Hein 2016](https://www.sosy-lab.org/Teaching/2016-WS-JurPM/Werkvertragliche_Abnahme%20%28Ausarbeitung%29.pdf)
- Same source: a missing user manual (Benutzerhandbuch) can mean the work is not ready for acceptance, per BGH case law cited via Schneider 2016 — [Hein 2016](https://www.sosy-lab.org/Teaching/2016-WS-JurPM/Werkvertragliche_Abnahme%20%28Ausarbeitung%29.pdf). Note: this is a 2016 student paper written before the 2018 reform; its section on deemed acceptance reflects the old law, and one BGH citation shows an inconsistent date (2010 in the text, 2014 in the footnote).
- Partial acceptances (Teilabnahmen) must be agreed in the contract; the customer is not otherwise obliged to accept parts — [Hein 2016](https://www.sosy-lab.org/Teaching/2016-WS-JurPM/Werkvertragliche_Abnahme%20%28Ausarbeitung%29.pdf). Customers should avoid declaring a partial acceptance unintentionally, as defect rights (Mängelrechte) could be lost — [Computerwoche](https://www.computerwoche.de/article/2761355/das-sind-die-auswirkungen-auf-it-projekte.html) (search snippet)
- Acceptance "unter Vorbehalt" is still an acceptance; only the defects expressly named in the reservation keep their rights (OLG Hamm 21 U 34/07) — [Ferner Alsdorf](https://www.ferner-alsdorf.de/vertragsrecht-abnahme-unter-vorbehalt-ist-abnahme/) (search snippet)
- Typical protocol fields (construction/craft template): parties, object, order date, trade, date/time, participants, type (full or partial acceptance), and result ("ohne Mängel" / "unter Vorbehalt der aufgeführten Mängel" / "verweigert") — [alloq Abnahmeprotokoll-Vorlage](https://alloq.digital/de/blog/abnahmeprotokoll-vorlage/) (search snippet)
- Agile projects: whether sprint reviews count as (partial) acceptances is contested. Silence after sprint reviews risks deemed acceptance under § 640(2). A mixed model (Rahmenvertrag as Dienstvertrag plus sprints as Werkverträge) is possible but risky if the documents contradict each other (search snippets) — [ra-plutte](https://www.ra-plutte.de/agile-softwareentwicklung-vertragsgestaltung-praxistipps); [SRD Rechtsanwälte](https://www.srd-rechtsanwaelte.de/blog/agile-softwareprojekte-vertrag) [specific attributions unverified]

### Inferences
- A lean **Abnahmeprotokoll** for this company would contain:
  - contract/order reference, parties and participants, date and place;
  - the object: product name, **delivered version/build/hash**, and deliverable list including documentation;
  - the reference **requirement baseline ID** (including CRs merged);
  - the reference **acceptance test plan / RVTM version**;
  - a summary of results (n requirements, n passed, n passed with deviation, n failed or not verified);
  - an attached **defect list** with ID, Req-ID, description/symptom, class (e.g. critical / major / minor) and agreed fix date;
  - the decision ("abgenommen" / "abgenommen unter Vorbehalt der Mängel Nr. …" / "verweigert wegen Mängel Nr. …");
  - signatures (or a Textform declaration) of authorized representatives.

  The RVTM is the attachment that turns "the work is in order" into a checkable item-by-item statement.
- Because a single stated defect blocks deemed acceptance, a supplier relying on it should make sure that open items are already listed, classified and agreed (e.g. as "unwesentlich, Nachbesserung bis …") in the protocol, rather than leaving the customer room to name new ones. *General observation, not legal advice.*
- For consulting and content projects, check per contract whether a result (Werk) or an activity (Dienst) is owed. For Dienstverträge, use the same RVTM mechanism as a contractually agreed "Freigabe/Abnahme of deliverables".

### Gaps
- I found no authoritative (court or commentary) list of mandatory Abnahmeprotokoll contents for software or firmware. The field list above is a synthesis.
- The search results mention a joint condition assessment ("gemeinsame Feststellung des Werkzustands") after refusal. To my knowledge this is § 650g BGB and applies to Bauverträge, so probably not to software or firmware [unverified].
- Firmware or hardware delivered as goods may fall under purchase law (§ 650 BGB, Werklieferungsvertrag) rather than Werkvertrag. I did not research this; it needs legal clarification per contract.
- All legal content here is general information from secondary sources, **not legal advice**; specific contracts need review by a lawyer.

## 7. Requirement exchange: ReqIF

### Takeaway
ReqIF (OMG standard, current 1.2) is the established XML format for exchanging requirements *with metadata and stable identifiers* between different RM tools. It is standard practice mainly in German automotive and adjacent OEM/supplier chains. For a very small supplier it matters **only if a customer delivers or expects ReqIF** (typically automotive, rail or industrial OEMs). Otherwise Word/PDF/Excel remain the norm. Being able to import or export ReqIF is a "nice to have / door-opener" requirement for tooling, not a core one.

### Cited Findings
- History: the German automotive consortium HIS defined RIF in 2004; it went to ProSTEP iViP in 2008 and to OMG in 2010, renamed ReqIF. ReqIF 1.0.1 was adopted in April 2011, 1.1 in October 2013 and 1.2 in July 2016. Later versions changed only the text, not the schema, so files are equivalent across versions — [Wikipedia: ReqIF](https://en.wikipedia.org/wiki/Requirements_Interchange_Format); [OMG ReqIF spec](https://www.omg.org/spec/ReqIF)
- Purpose: lossless exchange of requirements, attributes and attached files between partners, suppliers and sub-suppliers, with GUIDs keeping items uniquely identified along the chain; contrasted with Word, Excel and PDF. Automotive (embedded controllers) pioneered it. Exchange succeeds only if the parties agree on a common data model — [Wikipedia: ReqIF](https://en.wikipedia.org/wiki/Requirements_Interchange_Format)
- The ReqIF Implementor Forum (ProSTEP, since 2011) runs interoperability tests between tools — [Wikipedia: ReqIF](https://en.wikipedia.org/wiki/Requirements_Interchange_Format)
- Typical flow: an OEM sends requirements, and the supplier comments on them or links them to its own system specification (search snippet) — [ASAM report on ReqIF](https://report.asam.net/reqif-requirements-interchange-format)
- Eclipse RMF is the reference implementation. Free or open tools include the DOORScope viewer and the reqifsharp .NET library — [Wikipedia: ReqIF](https://en.wikipedia.org/wiki/Requirements_Interchange_Format)
- StrictDoc (Apache 2.0, open source) imports and exports ReqIF via the separate `reqif` library. The feature is labeled experimental, and field mapping between tools needs adjustment (search snippet) — [StrictDoc user guide](https://strictdoc.readthedocs.io/en/stable/strictdoc_01_user_guide.html)

### Inferences
- For a small German supplier with automotive or industrial customers, being able to **read a customer's ReqIF Lastenheft, keep the customer's IDs as "source" references, and return status or comments** is the realistic use case. Full round-trip editing is rarely needed.
- If ReqIF is not required by any current customer, a CSV/Excel import of the customer's catalog with preserved customer IDs gives most of the benefit.

### Gaps
- I found no 2025/2026 adoption statistics for ReqIF, and no evidence about adoption among small suppliers or outside automotive.
- I did not verify which RM/ALM tools currently pass ReqIF Implementor Forum tests.

## 8. How small teams apply this pragmatically; common pitfalls

### Takeaway
The evidence base for very small companies is thin and mostly startup-focused. It points the same way as the practitioner literature: RE in small firms is informal and that causes most downstream problems, but heavyweight processes get dropped under time pressure. The lean answer is a *small number of mandatory artifacts* (catalog with IDs and acceptance criteria, baseline with approval, CR log, RVTM, acceptance protocol) and *value-based rigor* (more rigor for high-value or contract-critical requirements). Classic pitfalls are vague or untestable requirements, missing or ritual baselines, informal changes, no impact analysis, and over-engineering (analysis paralysis).

### Cited Findings
- A multivocal review of 88 startup experience reports (Klotins et al., *Empirical Software Engineering*, 2019) concluded that most engineering difficulties trace back to weak RE, and that poor RE leads to over- or under-building and wasted resources (search snippet; full text 403) — [Springer EMSE 10.1007/s10664-018-9620-y](https://link.springer.com/article/10.1007/s10664-018-9620-y)
- Studies describe RE in early-stage startups as informal, close to agile practice, and evolving with the product. Tailored lightweight processes have been reported to fail because engineering practices are the first thing cut under time pressure (search-snippet summaries) — [arXiv 2312.07106](https://arxiv.org/html/2312.07106v1); [SCITEPRESS: RE in Startups 2021](https://www.scitepress.org/Papers/2021/105610/105610.pdf) [specific attributions unverified]
- A diagnostic study of very small Chilean software enterprises argues that mainstream RE practices fit such companies poorly and that little data exists on how they do RE — [Quispe et al., SCCC 2010](https://www.inf.unibz.it/~rrobbes/p/SCCC2010-requirements.pdf) (search snippet)
- IREB's value-based principle: requirements need not meet all quality criteria fully; rigor should scale with value and risk — [IREB syllabus](https://media.gasq.org/public/legacy/files/content/gasq/downloads/certification/IREB/cpre_foundationlevel_syllabus_en_v.3.2.pdf)
- Wiegers' pitfalls (2000):
  1. confusion over "requirements";
  2. inadequate customer involvement;
  3. vague, ambiguous requirements without testable criteria ("Avoid using intrinsically subjective and ambiguous words"; write test cases early);
  4. unprioritized requirements;
  5. unused functionality or gold plating;
  6. analysis paralysis ("Your goal is not to create a perfect SRS");
  7. scope creep and ritual sign-off;
  8. no change process;
  9. no impact analysis;
  10. inadequate version control (people work from obsolete versions).

  — [Wiegers, 10 Requirements Traps](https://www.cs.hmc.edu/~markk/SWE_copies/reqtraps.html)
- SEBoK verification pitfalls: confusing verification with validation, no verification strategy, skipping verification to save time, only testing, and stopping when money runs out instead of on coverage criteria — [SEBoK](https://sebokwiki.org/wiki/System_Verification)
- German IT-law view: Abnahme disputes mostly stem from an unclear Soll, i.e. requirements that are missing, unsuitable, incomplete or outdated, or that cannot be determined after informal CRs. Better documentation and precise contract rules on requirements management, acceptance testing and partial acceptance are the remedy — [Hein 2016](https://www.sosy-lab.org/Teaching/2016-WS-JurPM/Werkvertragliche_Abnahme%20%28Ausarbeitung%29.pdf)
- Docs-as-code limits: Git-based documentation gets hard for non-technical reviewers, which matters when customers must review or sign — [Slite](https://slite.com/learn/docs-as-code)

### Inferences
- A pragmatic minimal process for a team of a handful of people, synthesized:
  1. **Intake**: take the customer's Lastenheft (or write a short one with them), and give every customer statement an ID while keeping the customer's numbering as "source".
  2. **Specify**: write a Pflichtenheft or requirement catalog in EARS-style singular statements, each with an acceptance criterion and an I/A/D/T method; mark TBDs explicitly.
  3. **Review and agree**: a joint walkthrough with the customer; resolve TBDs or mark them as excluded.
  4. **Baseline and sign-off**: freeze, export, get approval in Textform or by signature, archive it.
  5. **Change**: CR log with impact and customer decision; refinements recorded in minutes; new baseline version per approved batch.
  6. **Verify continuously**: link each requirement to verification cases and record results with product version (automated tests where possible, checklists or minutes for Inspection and Demonstration).
  7. **Acceptance**: generate the RVTM for baseline X / version Y, run the joint acceptance test, sign the protocol with the defect list and classes.
- Over-engineering signals to avoid: more than ~10 attributes per requirement, multi-level requirement hierarchies (stakeholder → system → software → component) for small projects, a formal CCB with meetings, and tools that customers cannot read. Two levels (customer requirement → supplier requirement/acceptance criterion) are usually enough; embedded projects may need a third (hardware/firmware split).
- Under-engineering signals: no IDs, requirements only in e-mails or tickets, "sign-off" without a fixed version, verification method decided only at the end, no record of which build was tested.

### Gaps
- I found no specific case reports or talks from German micro-companies (under 10 people) describing their RE and acceptance process end to end.
- The startup studies concern product startups with *invented* requirements, not contract suppliers with customer-given Lastenhefte, so they transfer only partly.

## 9. Synthesis: artifacts of a lean but credible process and resulting requirements on tooling (derived from the objective)

### Takeaway
The proof chain is: **Customer source (Lastenheft/minutes) → agreed requirement (ID+rev, acceptance criterion, method) → baseline (frozen, approved) → CRs (approved deltas) → verification evidence (per requirement, per product version) → RVTM → Abnahmeprotokoll.** Any tool or tool combination must support this chain end to end, including manual (non-test) evidence and customer-readable exports.

### Cited Findings
- Verification evidence must name both the requirements version and the product version, plus pass/fail and anomalies — [NASA SEH 5.3](https://www.nasa.gov/seh/5-3-product-verification)
- Baselines must be unchangeable, consistent, unique and a basis for reset; versioning needs an ID, a change history and a storage concept — [IREB syllabus 6.3–6.4](https://media.gasq.org/public/legacy/files/content/gasq/downloads/certification/IREB/cpre_foundationlevel_syllabus_en_v.3.2.pdf)
- Explicit traceability through unique IDs, represented as links, matrices or tables; views (filters) for reports — [IREB syllabus 6.5–6.6](https://media.gasq.org/public/legacy/files/content/gasq/downloads/certification/IREB/cpre_foundationlevel_syllabus_en_v.3.2.pdf)
- "A tool is not a substitute for a process" — [Wiegers](https://www.cs.hmc.edu/~markk/SWE_copies/reqtraps.html)
- Verification methods include Inspection, Analysis, Demonstration and Test, plus Analogy and Sampling. Testing alone is a pitfall — [SEBoK](https://sebokwiki.org/wiki/System_Verification); [NASA SEH 5.3](https://www.nasa.gov/seh/5-3-product-verification)

### Inferences (derived tool requirements; synthesized, not from a single source)
- **T1 Identity and versioning**: stable unique IDs that are never reused, a per-requirement revision, full history (who, when, why), and deletion only as a status.
- **T2 Attributes**: a configurable minimal set — text, rationale, source/customer reference, priority, type, status, acceptance criterion, verification method (I/A/D/T + other), owner, CR reference.
- **T3 Baselines**: freeze a named set, diff two baselines (added/changed/removed requirements), export the baseline as a customer-readable document (PDF/DOCX/HTML) with ID/hash, and archive the approval record linked to the baseline.
- **T4 Change control**: a CR object or log linked to affected requirements, an impact view via trace links (which verifications become invalid), and decision fields (approver, date).
- **T5 Verification links**: requirement → verification case (automated test, manual test procedure, inspection checklist, analysis report, demonstration record) → result (pass/fail/deviation, date, verifier, product version, evidence attachment). Manual evidence must be first-class, for non-software projects and for hardware.
- **T6 Coverage and RVTM generation**: per baseline and product version — uncovered requirements, failed or unverified ones, orphan tests — exportable to Excel/PDF as an annex to the Abnahmeprotokoll.
- **T7 Customer interface**: import a customer catalog (Excel/Word; ReqIF optional) preserving customer IDs; customer-readable views and comments; no need for customers to use Git.
- **T8 Acceptance protocol support**: generate a protocol skeleton from the RVTM (baseline ID, version, results summary, defect list with classes, decision field, signature block).
- **T9 Lightweight operation**: usable by a handful of people without admin overhead, text/Git-friendly where possible for developers, with templates per project type (software, embedded, consulting/content).
- **T10 Quality support (optional)**: checks for vague words, compound "and/or" requirements, and missing acceptance criterion or method (INCOSE/EARS rules).

### Gaps
- None of the sources specifies tooling requirements directly; T1–T10 are inferences from the method sources above and must be validated against the separate tool evaluation (OpenSpec, OpenFastTrace, others).
