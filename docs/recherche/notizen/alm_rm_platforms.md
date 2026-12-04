# ALM / Requirements-Management Platforms for a Very Small Company (alternatives to OpenSpec + OpenFastTrace) — state December 2026

Research date: 2026-12-04. All "seen" dates below = 2026-12-04 unless noted. Legend: **[V]** = taken from the vendor's own pricing page/docs on that date; **[A]** = aggregator/review site or forum (unverified, may be outdated); **[N/P]** = vendor does not publish a price.

## 1. Pricing model and entry price for 2–5 users

### Takeaway
Only a handful of platform tools publish prices that fit a 2–5-person company: ReqView (EUR 440–600 per user/year), Azure DevOps (first 5 Basic users free, Test Plans USD 52/user/month), Jira Free (≤10 users) plus cheap test/RM apps, Tuleap Cloud (~EUR 13/user/month, not re-verified), Valispace (USD 999/user/year, min. 3), Aligned Elements (EUR 400–650/month for 2 floating licenses) and SpiraTeam (~USD 170–180/month for 3 concurrent users). Jama, Polarion, codebeamer, Visure, Matrix Req, Helix ALM, Innoslate and Modern Requirements are quote-only. Where aggregators publish figures, they put these at roughly USD 1,500–1,800+ per user/year or higher. Polarion subscriptions reportedly need at least 10 users.

### Cited Findings

**ReqView (file/Git-based desktop + optional server)**
- [V] FREE: 1 document, max 150 objects, 1 custom attribute, read-only access to projects. PRO EUR 440/user/year. TEAM EUR 600/user/year ("adds collaboration and integrations"). ENTERPRISE EUR 1,800/year per floating client, minimum 3 clients (EUR 5,400/year), unlimited users, floating license server. No monthly subscriptions, no perpetual licenses (long-term licenses of up to 5 years on request). 14-day TEAM trial. — [ReqView Pricing](https://www.reqview.com/pricing) (seen 2026-12-04)
- [A] Capterra also lists PRO at EUR 440 per user/year. — [Capterra ReqView](https://www.capterra.com/p/145388/ReqView/)
- Derived cost: 3 users TEAM = EUR 1,800/yr; 5 users TEAM = EUR 3,000/yr; 5 users PRO = EUR 2,200/yr (arithmetic from the vendor prices above).

**GitLab**
- [V] Requirements management is **Ultimate tier only** (GitLab.com, Self-Managed, Dedicated). — [GitLab Docs: Requirements](https://docs.gitlab.com/user/project/requirements/) (seen 2026-12-04)
- [V] Free USD 0 (5 users per top-level group on GitLab.com), Premium USD 29/user/month billed annually, Ultimate "Get custom pricing" (no public list price). — [GitLab Pricing](https://about.gitlab.com/pricing/) (seen 2026-12-04)

**GitHub**
- [V] Free USD 0, Team USD 4/user/month, Enterprise USD 21/user/month. — [GitHub Pricing](https://github.com/pricing) (seen 2026-12-04)
- GitHub has no native requirements object. Approaches built on GitHub are Issues/Projects or docs-as-code in the repo. I found no first-party GitHub requirements feature to cite (see Gaps).

**Azure DevOps Services + Modern Requirements**
- [V] Basic plan: "First 5 users free, then $6 per user per month". Basic + Test Plans: "$52 per user per month". Stakeholder access free. The page also contains a contradictory line that additional users are charged USD 6/user/month on this tier. — [Azure DevOps Pricing](https://azure.microsoft.com/en-us/pricing/details/devops/azure-devops-services/) (seen 2026-12-04)
- [V/N/P] Modern Requirements4DevOps: four tiers (Frontier, Frontier AI, Engineering, Engineering AI), annual USD billing, named users. **No public per-user prices**: "Detailed pricing is provided in your tailored proposal". Standard term is three years, billed annually (shorter on request). Stakeholder reviewers/approvers need no paid seat. Sold direct, via Azure Marketplace or resellers. — [Modern Requirements Pricing](https://www.modernrequirements.com/pricing/) (seen 2026-12-04)

**Jira + apps**
- [V] Jira Cloud Free up to 10 users. Standard USD 8.48/user/month, Premium USD 15.56/user/month (the page did not say whether this is monthly or annual billing). — [Jira Pricing](https://www.atlassian.com/software/jira/pricing) (seen 2026-12-04)
- [A] Xray can be installed on Jira Free. After the trial, Xray Standard for up to 10 users is USD 10/month or USD 100/year (forum answers, one dated June 2025). Cloud apps are billed by the total Jira user count, not by how many people use the app. — [Atlassian Community (Xray on free Jira)](https://community.atlassian.com/forums/App-Central-questions/Can-I-use-the-free-version-of-JIRA-with-XRay-Test-Management-add/qaq-p/3043554); [Atlassian Community (flat fee Xray/Zephyr)](https://community.atlassian.com/forums/App-Central-questions/How-does-X-Ray-Flat-Fee-work-Same-with-Zephyr/qaq-p/3191570). The vendor page getxray.app/pricing returned 404, and the Marketplace pricing tab could not be read, so **unverified**.
- [A] Zephyr: under Marketplace rules, Cloud apps with ≤10 users are billed at a flat rate. I did not retrieve the exact Zephyr price. — [Atlassian Community](https://community.atlassian.com/forums/App-Central-questions/How-does-X-Ray-Flat-Fee-work-Same-with-Zephyr/qaq-p/3191570); listing: [Zephyr Marketplace pricing](https://marketplace.atlassian.com/plugins/com.thed.zephyr.je/cloud/pricing) (not readable)
- [A] RTM (Requirements and Test Management for Jira, Deviniti): "free for up to 10 users, then 0.22–1.82 USD per user per month". Source is a Deviniti blog that may predate the price change. — [Deviniti blog](https://deviniti.com/blog/devops/6-ai-tools-for-software-testing-in-jira-a-guide-for-qa-teams/). Deviniti announced new prices effective **July 16, 2026**. That page returned 404 when fetched, so the current small-team price is **unverified**. — [Deviniti 2026 pricing announcement](https://deviniti.com/requirements-and-test-management-for-jira-updated-pricing/)
- [V] Requirement Yogi: a Cloud example estimate "as of November 28, 2026" shows Jira Standard USD 2,450 + Requirement Yogi for Jira USD 147.50, and Confluence Standard USD 1,800 + Requirement Yogi for Confluence USD 330, per year. The user count behind these figures is not stated. 30-day trial, no free tier mentioned. Dedicated Cloud costs EUR 20,880. Still sold on Data Center. — [Requirement Yogi Pricing](https://www.requirementyogi.com/pricing/) (seen 2026-12-04)
- R4J (Requirements Management for Jira, easeRequirements): **price not found** (see Gaps).

**Open-source / self-hosted ALM**
- [A/partly V] Tuleap: myTuleap Cloud EUR 13/user/month billed annually excl. VAT (up to 30 users). Premium Cloud EUR 25/user/month. Community Edition free (GPL, self-hosted). These figures come from a search snippet of the vendor page [tuleap.org/pricing](https://www.tuleap.org/pricing/). That page now redirects to [tuleap.com/pricing](https://www.tuleap.com/pricing/), which **did not show prices** when fetched on 2026-12-04, so they are **unverified**. On-premise "Expert" is quoted inconsistently: EUR 23/user/month in packs of 25 users ([FitGap](https://us.fitgap.com/products/tuleap)) vs EUR 8/user/month ([Capterra](https://www.capterra.com/p/175234/Tuleap/pricing/)).
- [V] OpenProject: Community free. Basic EUR 5.95, Professional EUR 10.95, Premium EUR 15.95 per user/month, Corporate on request. The page lists minimums of 25 users (Basic, Professional), 100 (Premium) and 250 (Corporate). — [OpenProject Pricing](https://www.openproject.org/pricing/) (seen 2026-12-04)
- Redmine (free, GPL) with plugins: the Redmineflux Testcase Management plugin is commercial. Its price was not retrieved. — [Redmine plugin directory](https://www.redmine.org/plugins/redmineflux-testcase-management-plugin)
- Eclipse ProR / RMF, Capra and ReqCycle are open source (EPL). — [Eclipse ProR](https://eclipse.org/rmf/pror); [Eclipse Capra](https://eclipse.org/capra)

**Mid-market RM/ALM (price level and minimum seats)**
- [V] Valispace: USD 999 per user/year, **minimum 3 users** (= USD 2,997/yr). Enterprise (on-prem option) on request. 30-day evaluation, no free tier. — [Valispace Pricing](https://www.valispace.com/pricing/) (seen 2026-12-04)
- [V] Aligned Elements: plans at **EUR 400/month** and **EUR 650/month**, each including **2 floating licenses**, billed yearly, minimum 12 months. The extracted page did not clearly show which price is SaaS and which is on-prem. Additional licenses are available but not priced. 30-day trial. — [Aligned Elements Pricing](https://www.aligned.ch/pricing) (seen 2026-12-04). Derived: EUR 4,800–7,800/yr for 2 concurrent users.
- [A] SpiraTeam (Inflectra): cloud billed per **concurrent** user per month, 3-user minimum. Capterra and TrustRadius list USD 57.33/concurrent user/month. A cached Inflectra price list reportedly starts at USD 176.29/month for 3 concurrent users. AWS Marketplace lists USD 171.99/month for 3 and USD 268.99/month for 5 concurrent users, with unlimited named users and projects. — [Capterra](https://www.capterra.com/p/85434/SpiraTeam/pricing/); [TrustRadius](https://www.trustradius.com/products/spirateam/pricing); [AWS Marketplace](https://aws.amazon.com/marketplace/pp/prodview-o57bj5c2sec44). The vendor page (inflectra.com) returned HTTP 403, so the vendor price is **unverified**.
- [N/P] Matrix Req (formerly Matrix Requirements; now under the "Matrix One" brand): "bespoke" pricing, no generic tiers. Annual subscription including hosting and support. Read-only/viewer access free on most plans. — [Matrix One pricing](https://matrixone.health/get-pricing) (seen 2026-12-04; matrixreq.com/pricing redirects there)
- [N/P] Visure: perpetual license (one-time) plus optional Support & Maintenance at **20% of license cost per year**, or an annual cloud subscription. Named or floating seats. No published prices. 14-day trial. — [Visure Pricing](https://visuresolutions.com/pricing) (seen 2026-12-04). [A] "Starting at USD 2,990 one time" — [Software Advice](https://www.softwareadvice.com/project-management/visure-requirements-profile/) (SaaSWorthy notes its data dates from 2022: [SaaSWorthy](https://www.saasworthy.com/product/visure-requirements-alm-platform/pricing)).
- [N/P] Jama Connect: sales-led, no public tiers. Per-user subscription by user count and feature set. — [xpay pricing summary](https://www.xpay.sh/saas-pricing/jama-connect/); [Gartner Peer Insights](https://www.gartner.com/reviews/market/application-development-life-cycle-management/vendor/jama/product/jama-connect). The vendor page jamasoftware.com/pricing/ returned 404 on fetch.
- [A] Polarion (Siemens): named and concurrent licenses. Perpetual on-prem licenses carry 20% annual S&M, mandatory in year 1. Reviewer licenses are "low cost" but require a minimum of 10. — [Siemens Polarion licensing (search snippet)](https://polarion.plm.automation.siemens.com/products/licensing). The old standard-pricing URL now redirects to [siemens.com/polarion](https://www.siemens.com/en-us/products/polarion/). [A] Annual subscription "starts at $1,788" per user with a **minimum of 10 users**, perpetual approx. USD 2,490 per user. — [ZoftwareHub](https://zoftwarehub.com/en-ae/products/polarion-alm/pricing) (**unverified**)
- [A] codebeamer (PTC): about USD 1,500 per user/year (Capterra notes plans "including 4x User Licenses", so it may be a bundle). Another plan is listed at USD 1,800/user/year. — [Capterra codebeamer](https://www.capterra.com/p/92177/codeBeamer/pricing/); [GetApp](https://www.getapp.com/all-software/a/codebeamer/) (**unverified**)
- [A] Helix ALM / P4 ALM (Perforce): listed at USD 89/user/month by Software Advice/GetApp. OMR and ITQlick say pricing is not disclosed. — [Software Advice](https://www.softwareadvice.com/project-management/helix-alm-profile/); [OMR](https://omr.com/en/reviews/product/helix-alm/pricing) (**unverified**)
- [N/P] Innoslate (SPEC Innovations): pricing on request. Named and floating licenses. Cloud on AWS, on-prem Enterprise. — [SPEC Innovations pricing & licensing](https://specinnovations.com/innoslate/pricing-and-licensing); [Innoslate license types](https://help.specinnovations.com/license-types-organization-roles-project-roles)

### Inferences
- Cheapest full requirement→test→result chains for ≤5 users:
  - Jira Free + Xray/RTM: roughly USD 0–150/yr if the forum figures hold.
  - Azure DevOps: 5 Basic users free. Every user who authors or manages test plans needs Basic + Test Plans (USD 52/month, about USD 624/user/yr).
  - Tuleap Community: free, but you run it yourself.
  - ReqView PRO/TEAM: EUR 1,300–3,000/yr for 3–5 users. It covers requirements and test descriptions, but not test execution.
- GitLab's native requirements need Ultimate, which is quote-only and historically priced far above Premium. That is very likely uneconomic for 2–5 people just for RM.
- Of the mid-market tools, only Valispace, Aligned Elements and SpiraTeam publish small-team entry points: roughly USD/EUR 2,000–8,000 per year. Jama, Polarion, codebeamer, Visure, Helix ALM, Matrix Req and Innoslate need a sales conversation. Polarion's reported 10-user minimum would put it at roughly USD 18k/yr or more (aggregator data).

### Gaps
- Exact current (post-July-2026) RTM price. Exact Xray, Zephyr Scale/Squad and R4J cloud prices for ≤10 users: the Marketplace pricing tabs were not machine-readable.
- Tuleap's own current price table (tuleap.com did not render prices). Self-hosted Tuleap Enterprise price is inconsistent across aggregators.
- GitLab Ultimate list price (custom quote only). Jama, Polarion, codebeamer, Helix ALM, Innoslate, Matrix Req, Visure and Modern Requirements list prices (not public).
- Which Aligned Elements price (EUR 400 vs EUR 650) applies to SaaS and which to on-prem.

## 2. Traceability: requirement → test case → test run result; coverage/traceability matrix; export to PDF/Word/Excel/ReqIF for customer acceptance

### Takeaway
Azure Test Plans, the Jira test apps (Xray/RTM/Zephyr), Tuleap and SpiraTeam natively connect requirements to executed test results. GitLab Ultimate only sets a coarse "satisfied/failed" status per requirement from a CI artifact. ReqView traces to test descriptions and exports traceability reports to Word/Excel/PDF/HTML, but I found no documentation of test-run result import. For customer acceptance documents, ReqView, Modern Requirements and the RM tools offer document-style exports.

### Cited Findings
- **GitLab**:
  - A CI job uploads a `requirements.json` artifact (`artifacts:reports:requirements`). `{"*":"passed"}` marks all open requirements as Satisfied. Individual requirements can be set "passed"/"failed" by IID.
  - CSV import covers title and description only. CSV export is emailed, with columns ID, title, description, author, state and timestamps.
  - Requirements and test cases are being migrated to **work items**. With work items enabled, the CI key changes to `requirements_v2`.
  - [GitLab Docs](https://docs.gitlab.com/user/project/requirements/)
- **Azure Test Plans**:
  - Requirement-based suites are the only suite type that supports end-to-end requirement traceability. They automatically link test cases to backlog items (User Story, PBI, Requirement, Issue). — [Azure Test Plans FAQ](https://learn.microsoft.com/en-us/azure/devops/test/reference-qa)
  - Once requirements are linked to test results, results can be grouped by requirement. A "Requirements quality" dashboard widget also tracks requirements with no associated test. — [Requirements traceability (MS Learn)](https://learn.microsoft.com/en-ie/azure/devops/pipelines/test/requirements-traceability?view=azure-devops); [What is Azure Test Plans](https://learn.microsoft.com/azure/devops/test/overview)
- **Modern Requirements4DevOps** (on top of Azure DevOps): bidirectional traceability matrices across work item types with coverage analytics. Reports in Word, PDF or HTML from live ADO data. All tiers. "Test Reporting" is listed only in the Engineering tiers. — [Modern Requirements Pricing](https://www.modernrequirements.com/pricing/)
- **ReqView**:
  - PRO includes "End-to-End Requirements Traceability" and "Export to Word, Excel, PDF & HTML". Cross-project traceability ("Linked Projects") starts at TEAM. — [ReqView Pricing](https://www.reqview.com/pricing)
  - Custom export templates can produce "a nice multi-level traceability report displaying coverage of your high level user requirements". Two predefined Word templates exist. — [ReqView support: Word export](https://reqview.freshdesk.com/support/solutions/articles/3000085529-how-can-i-export-a-ms-word-document-)
  - Export to Word/Excel generates an RTM from a requirements baseline for offline review. The example project contains a TESTS document next to NEEDS/SRS/RISKS/ARCH. — [ReqView blog: RTM](https://reqview-homepage.netlify.app/blog/requirements-traceability-matrix) (netlify mirror of reqview.com)
  - [A] A G2 listing names DOCX, XLSX, HTML, CSV and PDF export. One reviewer praised Word/PDF exports where links remain functional, and a 2020 reviewer called them "clunky". — [G2 ReqView](https://www.g2.com/products/reqview/discuss); [Capterra reviews](https://www.capterra.com/p/145388/ReqView/)
- **Jira apps**:
  - [V] Requirement Yogi (Confluence) offers "a live, customizable traceability matrix, with calculations" and links requirements to Jira issues to follow their status. — [Requirement Yogi Pricing](https://www.requirementyogi.com/pricing/)
  - Xray, RTM and Zephyr are positioned as test management apps with requirement coverage. I did not retrieve their feature docs in this session (see Gaps).
- **Redmine**:
  - The Redmineflux Testcase Management plugin links requirements to test cases and shows requirement coverage in a Traceability Matrix. Test cases are Redmine issues, so they keep custom fields, history and permissions. — [Redmine plugins: Redmineflux](https://www.redmine.org/plugins/redmineflux-testcase-management-plugin)
  - Older plugins are dated. redmine_traceability supports Redmine ≤2.0 and was last released in 2012. traceability_matrix 0.3.0 supports Redmine 3.0–3.3. — [redmine_traceability](https://www.redmine.org/plugins/redmine_traceability); [traceability_matrix](https://www.redmine.org/plugins/traceability_matrix)
- **Tuleap**: requirements can be linked to tasks, commits, tests and deliverables with full traceability. Manual and automated test campaigns can be planned, executed and traced on one platform. — [Tuleap Pricing page](https://www.tuleap.com/pricing/)
- **Valispace**: Requirements, Components, V&V and Analysis modules in the standard tier. — [Valispace Pricing](https://www.valispace.com/pricing/)
- **SpiraTeam**: sold as an integrated requirements + test + planning tool with unlimited named users per concurrent license. — [AWS Marketplace](https://aws.amazon.com/marketplace/pp/prodview-o57bj5c2sec44). Feature docs were not retrieved (inflectra.com returned 403).
- **Zero-cost DIY**: an embedded engineer describes requirement↔test↔code traceability with Git plus Google Sheets for USD 0. — [DEV Community](https://dev.to/armandoperico/stop-fighting-requirements-how-your-small-dev-team-can-master-traceability-for-0-feo)

### Inferences
- The "requirement → executed test → result" proof is native in test-management-centric platforms (Azure Test Plans, Xray/RTM/Zephyr, Tuleap, SpiraTeam).
- In GitLab Ultimate the "proof" is a status flag set by a CI job. It does not link individual test-run evidence to requirements unless you write custom per-IID logic.
- ReqView is strong for the document side (customer-facing specs, RTM exports from baselines). Test execution results would have to come from elsewhere or be maintained as attributes, which is not verified.

### Gaps
- Xray, RTM, Zephyr and R4J feature details (coverage status calculation, traceability report export formats) were not fetched.
- ReqView test-result import (e.g., JUnit) is not documented in the sources found.
- Tuleap document generation and export formats were not confirmed.

## 3. Baselines, electronic sign-off/approval, change history / impact analysis

### Takeaway
Baselines are standard in ReqView (as Git tags), Modern Requirements (immutable snapshots with Word diff reports), Requirement Yogi and Tuleap. OpenProject's full baseline comparison is Enterprise-only. Formal electronic signatures (21 CFR Part 11 style) are explicitly offered by Matrix Req and Aligned Elements (EUR 2,000 one-time fee), and mentioned by Modern Requirements. I found no evidence of native e-signatures in ReqView, GitLab or plain Azure DevOps.

### Cited Findings
- **ReqView**: baselines are Git tags. The Git History dialog browses commits and manages tagged commits as baselines (v2.20). SVN tags are also supported. — [ReqView 2.20 release](https://reqview-homepage.netlify.app/blog/2024-10-25-release-2.20.0); [Collaborate via Git](https://reqview-homepage.netlify.app/doc/git-collaboration); [Collaborate via SVN](https://reqview-homepage.netlify.app/doc/svn-collaboration). The pricing page lists "Manage Git Baselines" and "Propose, Review and Approve Changes", but the per-tier checkmarks were not recoverable. — [ReqView Pricing](https://www.reqview.com/pricing)
- **ReqView impact analysis**: links to V&V items and risks expose missing coverage and the artefacts a change may affect (per a G2 listing). — [G2 ReqView](https://www.g2.com/products/reqview/discuss)
- **Modern Requirements**: immutable point-in-time baselines with Word-format difference reports, and review cycles with reviewers and approvers, with mandatory audit trails on rejection (all tiers). E-signatures are mentioned in the overview but not in the comparison table. Stakeholder reviewers/approvers need no paid seat. — [Modern Requirements Pricing](https://www.modernrequirements.com/pricing/)
- **Requirement Yogi**: "Variants & baselines" in every plan. — [Requirement Yogi Pricing](https://www.requirementyogi.com/pricing/)
- **OpenProject**: Community includes baseline comparison "to yesterday" only. Full baseline comparison (any date/range) is an Enterprise feature. — [OpenProject Pricing](https://www.openproject.org/pricing/)
- **Tuleap**: the vendor lists "requirements and baseline management". — [Tuleap cloud page](https://www.tuleap.com/pricing/in-the-cloud)
- **Matrix Req**: 21 CFR Part 11 electronic signatures, audit trails and validation documentation (IQ/OQ/PQ). — [Matrix One pricing](https://matrixone.health/get-pricing)
- **Aligned Elements**: e-signatures listed at a one-time fee of EUR 2,000 (the table is ambiguous about whether this applies to the Aligned Elements column). — [Aligned Elements Pricing](https://www.aligned.ch/pricing)
- **Valispace**: "collaboration and review" and "automated custom workflows" in the standard tier. — [Valispace Pricing](https://www.valispace.com/pricing/)
- **Polarion**: dedicated low-cost Reviewer licenses, minimum 10 (search snippet of the Siemens licensing page). — [Polarion licensing](https://polarion.plm.automation.siemens.com/products/licensing)
- **Redmine**: the Isotrol RequMNGT plugin claimed requirements, use cases, test cases, traceability and baselines (OpenUP/CMMI). A user reported it did not work with Redmine 1.0.2, so it is likely obsolete. — [Redmine forum thread](https://redmine.org/boards/1/topics/1171)

### Inferences
- For "customer signs a baseline":
  - In Git-based tools (ReqView, docs-as-code) a baseline is a tag. The customer signature normally happens outside the tool (signed PDF export of the tagged baseline).
  - Modern Requirements and Polarion allow in-tool review/approval by unpaid or cheap reviewer seats. Polarion's reviewer minimum makes that unattractive for very small teams.
  - True Part-11-style e-signatures are mostly a medical-device-tool feature (Matrix Req, Aligned Elements). They are usually unnecessary for a non-regulated customer acceptance.

### Gaps
- E-signature and approval features of Jama, codebeamer, Visure, SpiraTeam, Tuleap and the Jira apps were not verified in this session.
- Azure DevOps native approval workflow for requirements (beyond the Modern Requirements add-on) was not verified.

## 4. Git integration / text export (lock-in avoidance), API, ReqIF import/export

### Takeaway
ReqView is the only GUI RM tool here whose storage model is explicitly Git-based: Git/SVN version control, baselines as tags, every ReqIF import/export auto-committed. It also has ReqIF round-tripping with stable IDs. codebeamer, R4J and IBM DOORS Next document ReqIF exchange. GitLab requirements are only CSV in/out. Database tools (Jira, ADO, Tuleap, OpenProject) offer APIs but no Git-native text storage.

### Cited Findings
- **ReqView Git and ReqIF**:
  - PRO: "Basic Version Control in Git or Subversion (SVN)". TEAM: "Advanced Version Control in Git" and ReqIF integration. — [ReqView Pricing](https://www.reqview.com/pricing)
  - Each ReqIF import/export is committed to Git automatically. Baselines are managed as tags. — [Collaborate via Git](https://reqview-homepage.netlify.app/doc/git-collaboration)
  - ReqIF export from the File menu. ReqIF IDs are kept so re-imports update existing requirements, and requirement IDs, custom attributes and links are preserved across imports. — [ReqView ReqIF blog](https://reqview-homepage.netlify.app/blog/import-export-reqif)
- **GitLab requirements**: CSV import (title and description only; "no way to undo a large import without using the GitLab API") and CSV export. — [GitLab Docs](https://docs.gitlab.com/user/project/requirements/)
- **ReqIF exchange documented by**:
  - codebeamer: [PTC codebeamer help: Exchanging data via ReqIF](https://support.ptc.com/help/codebeamer/r2.1/en/codebeamer/user_guide/ug_exchange_data_via_reqif.html)
  - R4J / easeRequirements: a page titled "Export and Import using ReqIF". — [easesolutions wiki](https://easesolutions.atlassian.net/wiki/spaces/EASEREQULT/pages/3645145632) (page not read; existence only)
  - IBM DOORS Next: [IBM docs](https://ibm.com/support/knowledgecenter/SSYMRC_7.0.2/com.ibm.rational.rrm.help.doc/topics/t_reqif_intro.html)
  - MATLAB Simulink Requirements: [MathWorks](https://au.mathworks.com/help/slrequirements/ug/import-requirements-from-reqif-files.html)
- **Open-source ReqIF editor**: Eclipse ProR is "a tool for requirements engineering that supports the ReqIF 1.0.1 Standard natively" and the GUI of the Eclipse RMF reference implementation. — [Eclipse ProR](https://eclipse.org/rmf/pror). Eclipse Capra (EPL-2.0) traces between UML/SysML/AADL/EAST-ADL elements and ReqIF models (e.g., from ProR). First release 0.7.0 in June 2019. — [Eclipse newsletter on Capra](https://www.eclipse.org/community/eclipse_newsletter/2020/december/2.php); [Capra 0.7.0 plan](https://projects.eclipse.org/node/16798/plan). ReqCycle (PolarSys) aimed at requirement traceability with SVN/Git connectors. Its maintenance status is unclear. — [Eclipse newsletter 2014](https://www.eclipse.org/community/eclipse_newsletter/2014/april/article3.php)
- **Modern Requirements**: ReqIF is not mentioned on the pricing/feature page. "Smart Import" is listed in the Engineering tiers. — [Modern Requirements Pricing](https://www.modernrequirements.com/pricing/)

### Inferences
- If "Git-friendly and tool-neutral" is a hard constraint, ReqView is the closest GUI fit: Git storage plus ReqIF for customer exchange. Database ALMs (Jira, ADO, Tuleap, Polarion, Jama) mean data lives in a server DB and exits via API, CSV or ReqIF.
- Eclipse ProR is a free way to produce or consume ReqIF files for customer exchange alongside a docs-as-code stack. Its active maintenance was not confirmed.

### Gaps
- ReqView's on-disk file format (JSON?) and diff-friendliness were not confirmed in fetched sources.
- ReqIF support in Tuleap, OpenProject, Jira-native, Azure DevOps-native, Jama, Polarion, Visure, Valispace and SpiraTeam was not verified this session.
- API availability per tool was not systematically verified.

## 5. Suitability for non-software projects and embedded/regulated contexts (ISO 26262, IEC 62304, ISO 13485)

### Takeaway
The medical-device-focused tools (Matrix Req, Aligned Elements) explicitly target ISO 13485, IEC 62304 and 21 CFR 820/Part 11. Valispace and Innoslate target hardware/systems engineering (good for non-software projects). Polarion, codebeamer, Jama and Visure are the classic safety-critical (automotive/medical) tools, but priced for larger teams. General ALM (Jira, ADO, GitLab, OpenProject) is software-centric. ReqView's generic document model is domain-neutral.

### Cited Findings
- **Matrix Req**: described as combining design control, risk management and end-to-end traceability for ISO 13485, IEC 62304 and 21 CFR 820 for lean regulated teams. — [HackerNoon (vendor-adjacent listicle)](https://hackernoon.com/the-7-best-requirements-management-software-tools-for-lean-regulated-teams-in-2026). The vendor page cites 21 CFR Part 11 e-signatures and IQ/OQ/PQ validation documentation. — [Matrix One pricing](https://matrixone.health/get-pricing)
- **Aligned Elements**: "Design Control ALM" plans with ISO 14971 risk management and an integrated DHF index. ISO 13485 and IEC 62304 are not named on the pricing page. — [Aligned Elements Pricing](https://www.aligned.ch/pricing)
- **Valispace**: requirements, components, V&V, analysis, simulation and scripting modules. Engineering/hardware oriented. — [Valispace Pricing](https://www.valispace.com/pricing/)
- **ReqView**: example project with NEEDS, SRS, RISKS, ARCH and TESTS documents, i.e. a generic systems-engineering document set. — [ReqView RTM blog](https://reqview-homepage.netlify.app/blog/requirements-traceability-matrix)
- **Tuleap**: claims traceability "helps meet standards such as ISO and IEC". — [Tuleap Pricing page](https://www.tuleap.com/pricing/)
- **Eclipse Capra**: aimed at traceability for safety and security assessments in model-based engineering. — [Eclipse newsletter on Capra](https://www.eclipse.org/community/eclipse_newsletter/2020/december/2.php)
- **OSRMT** (open source): described as accessible requirement/test traceability for small teams, but "not great for regulated industries". — [The Digital Project Manager](https://thedigitalprojectmanager.com/tools/best-open-source-requirements-management-tools/)

### Inferences
- For mixed portfolios (apps, firmware, non-software), a generic document/object model (ReqView, Valispace, Tuleap trackers, docs-as-code) adapts more easily than software-backlog-centric tools (Jira/ADO/GitLab work items).
- Regulated templates (ISO 26262, IEC 62304) are a selling point of the expensive tier (Polarion, codebeamer, Jama, Matrix Req). A very small company without certification obligations pays mostly for features it will not use.

### Gaps
- No verified ISO 26262 or IEC 62304 template packs were confirmed for ReqView, Tuleap, Valispace or SpiraTeam.
- I did not fetch the regulated templates of Polarion, codebeamer and Jama (known industry claims, not verified here).

## 6. Admin effort, hosting options (cloud/self-hosted), data location (EU)

### Takeaway
Lowest admin effort comes from SaaS: Azure DevOps (EU region selectable), Jira Cloud, Valispace, Matrix Req, Tuleap Cloud. ReqView needs no server at all: desktop app plus Git/SVN, with an optional floating-license server. Self-hosted open source (Tuleap Community, OpenProject Community, Redmine + plugins, Eclipse tools) is free but shifts maintenance to the company. Redmine's plugin ecosystem for traceability is largely stale.

### Cited Findings
- **Azure DevOps**: the organization's data location is chosen at creation, and **Europe (EU)** is an option. Customer data (code, work items, test results, backups) stays in the selected geography with limited exceptions. Token data (PATs, SSH keys) is stored in the US. Copilot Code Review processing may occur outside the EU. — [MS Learn: Data locations](https://learn.microsoft.com/en-us/azure/devops/organizations/security/data-location) (doc dated 2026-11-20)
- **Tuleap**: cloud and on-prem. Open source, developed in France. The cloud hosting location was not stated on the fetched page. — [Tuleap cloud page](https://www.tuleap.com/pricing/in-the-cloud)
- **OpenProject**: cloud or on-prem. The pricing page does not state the cloud data location. — [OpenProject Pricing](https://www.openproject.org/pricing/)
- **Visure**: Visure Cloud is fully managed on AWS or Azure. On-prem supports air-gapped environments. — [Visure Pricing](https://visuresolutions.com/pricing)
- **Valispace**: standard tier is cloud-only, with on-prem and a staging server only in Enterprise. — [Valispace Pricing](https://www.valispace.com/pricing/)
- **Aligned Elements**: hosted SaaS, own cloud, or on-prem. — [Aligned Elements Pricing](https://www.aligned.ch/pricing)
- **Innoslate**: Cloud on AWS (bring your own AWS to choose a region). On-prem Enterprise available. — [SPEC Innovations pricing & licensing](https://specinnovations.com/innoslate/pricing-and-licensing)
- **Matrix Req**: subscription includes cloud hosting, storage and support. — [Matrix One pricing](https://matrixone.health/get-pricing)
- **ReqView**: the ENTERPRISE tier uses a floating license server. PRO/TEAM are per-user annual licenses. — [ReqView Pricing](https://www.reqview.com/pricing)
- **GitLab**: requirements are available on GitLab.com, Self-Managed and Dedicated (Ultimate). — [GitLab Docs](https://docs.gitlab.com/user/project/requirements/)
- **Requirement Yogi**: Dedicated Cloud (enterprise subdomain, BYOK) costs EUR 20,880. Data Center still sold. — [Requirement Yogi Pricing](https://www.requirementyogi.com/pricing/)
- **Redmine plugin maintenance risk**: most traceability plugins target old Redmine versions (≤2.0 or ≤3.3), and the maintainer had not tested on 3.4. — [traceability_matrix forum](https://redmine.org/boards/3/topics/39661); [redmine_traceability](https://www.redmine.org/plugins/redmine_traceability)

### Inferences
- For a handful of people with EU-data preferences:
  - Azure DevOps EU region is the lowest-effort full chain (ADO + Test Plans).
  - ReqView with an existing Git server has near-zero admin.
  - Tuleap (French vendor) is the open-source ALM candidate if self-hosting is acceptable.
- Practitioner signal is thin. I found no Reddit threads via search. What exists (DEV Community, listicles) recommends lightweight tools (ReqView) or DIY Git + spreadsheets for small embedded teams. Medical-grade tools (Matrix Req) are recommended only when standards demand them. — [DEV Community](https://dev.to/armandoperico/stop-fighting-requirements-how-your-small-dev-team-can-master-traceability-for-0-feo); [HackerNoon](https://hackernoon.com/the-7-best-requirements-management-software-tools-for-lean-regulated-teams-in-2026)

### Gaps
- EU data residency for Jira Cloud (Atlassian data residency is likely limited to paid plans; not verified), Valispace, Matrix Req, Tuleap Cloud and SpiraTeam cloud was not verified.
- Independent admin-effort measurements (hours/month) were not found for any tool.
- G2/Capterra review scores and practitioner (Reddit r/systems_engineering, r/embedded) threads were not retrieved. The search tool returned no direct Reddit hits.
