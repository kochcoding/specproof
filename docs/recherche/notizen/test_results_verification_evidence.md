# Linking test execution RESULTS to requirements and producing verification evidence (state: 2026-12-04)

Scope: the "test result -> requirement" leg (requirement -> verification -> result with date and tested version), with a focus on open-source test management and test-reporting tools, tagging conventions, manual and non-software evidence, evidence integrity, and commercial reference prices.
Method note: release dates marked "(GitHub API, 2026-12-04)" were read from the GitHub REST API (`/repos/<repo>/releases`, `/repos/<repo>`) on 2026-12-04; the cited URL is the matching human-readable releases page. Prices were read from the vendor pages on 2026-12-04 unless stated otherwise.

---

## Q1: Which tools already deliver "requirement X: test Y passed on date Z against version V" out of the box?

### Takeaway
No open-source tool found delivers the full chain (requirement -> test -> pass/fail -> date -> tested version/commit) as a single customer-ready report without configuration or glue code. Squash TM Community comes closest (requirements as first-class objects, coverage, manual and automated executions in campaigns/iterations, REST import of CI results), and Tuleap claims the same. Kiwi TCMS records results per product/version/build very well but only has a free-text requirement field. The docs-as-code tools (LOBSTER, sphinx-test-reports, StrictDoc, OpenFastTrace) cover link coverage. Of these, only LOBSTER (GoogleTest) and sphinx-test-reports (JUnit XML) read result files at all. Neither shows "passed against version V" by itself. OpenFastTrace has no test-result plugin.

### Cited Findings

**Open-source test management systems (TMS)**

- **Kiwi TCMS**
  - **License, releases:** GPL-2.0. Latest release v17.3 on 2026-11-24, v17.2 on 2026-11-17 (GitHub API, 2026-12-04). — [GitHub releases](https://github.com/kiwitcms/Kiwi/releases)
  - **Release cadence:** 2026 releases include 15.3 (28 Jan), 15.4 (17 Mar), 16.0 (5 Jun), 16.1 (24 Jun), 16.2 (22 Jul) and 16.3 (24 Aug), so the project is actively maintained. — [GitHub releases](https://github.com/kiwitcms/Kiwi/releases)
  - **Requirement link is free text only:** `TestCase` has `requirement = models.CharField(max_length=255, blank=True, null=True)` plus `extra_link` (URL) and `is_automated`. No model links test cases to requirement objects. — [Kiwi source tcms/testcases/models.py](https://raw.githubusercontent.com/kiwitcms/Kiwi/master/tcms/testcases/models.py)
  - **Automation plugins:** junit.xml-plugin, tap-plugin, native JUnit 5, PHPUnit, Robot Framework, Django test runner, and a native py.test plugin. They "parse test results from the test runner, then send those results to Kiwi TCMS through the API". — [Kiwi docs: automation frameworks](https://kiwitcms.readthedocs.io/en/latest/plugins/automation-frameworks.html)
  - **Version/build recording:** set by environment variables. `TCMS_PRODUCT_VERSION` falls back to `GIT_COMMIT`, `TRAVIS_COMMIT` or `TRAVIS_PULL_REQUEST_SHA` and "defines the version under test". `TCMS_BUILD` falls back to `BUILD_NUMBER` or `TRAVIS_BUILD_NUMBER`. `TCMS_RUN_ID` and `TCMS_PLAN_ID` target existing runs and plans. — [Kiwi docs: automation frameworks](https://kiwitcms.readthedocs.io/en/latest/plugins/automation-frameworks.html)
  - **Hosting and prices:** container image `pub.kiwitcms.eu/kiwitcms/kiwitcms`. Self Support 35 $/mo, Private Tenant 150 $/mo, Enterprise 600 $/mo, Managed Hosting 2000 $/mo per instance (kiwitcms.org, read 2026-12-04). — [kiwitcms.org](https://kiwitcms.org/)
  - **IEEE 829:** a customer testimonial calls it "IEEE 829 compatible". This is a testimonial, not a documented feature. — [kiwitcms.org](https://kiwitcms.org/)

- **Squash TM (Henix)**
  - **Editions:** Server Community is "Gratuit & open source", self-hosted. Community links requirements to test cases to measure coverage, includes dashboards and reports, syncs Jira user stories with requirements, and includes automated test execution. — [squashtm.com/pricing](https://squashtm.com/pricing)
  - **Prices (annual, excl. VAT):**
    - Server Premium: 4,000 € for up to 25 users.
    - Cloud Premium: 2,000 € for up to 5 users, 3,000 € for up to 10. It does not include automation.
    - Cloud Ultimate: 5,000 € for up to 5 users.
    - Source: [squashtm.com/pricing](https://squashtm.com/pricing), read 2026-12-04.
  - **Automated result import:** a CI job produces JUnit/xUnit XML, a parser converts it to Squash JSON, and the job POSTs it to `{SQUASH_TM_URL}/api/rest/latest/import/results/{iteration_id}` with a bearer token (HTTP 204 on success). — [Squash doc v15: post-to-squash](https://tm-en.doc.squashtest.com/v15/howto/ci-cd/post-to-squash.html)
  - **Result matching:** results are "reintegrated into SquashTM by matching the automated test reference provided in the API request with that of the test in the execution plan of the selected iteration". The endpoint "is not available" on Cloud Premium. — [Squash CI/CD how-to (search-result excerpt)](https://tm-en.doc.squashtest.com/v14/howto/ci-cd/parse-results.html)
  - **Squash Orchestrator:** since 2024-03 it can generate an HTML report of a workflow and also provides an Allure report and execution logs. — [Squash doc: import results from pipeline](https://tm-en.doc.squashtest.com/v14/user-guide/manage-automated-tests/devops/importResultsFromPipeline.html)
  - **Versions:** latest 15.0.5 (not LTS) and 14.0.10 (LTS); 12.x supported until 10/29/2027. The release-notes index gives no dates for these, and lists planned dates 14.0 May 2026, 15.0 Sep 2026, 16.0 Nov 2026. — [Squash release notes index v15](https://tm-en.doc.squashtest.com/v15/release-notes/index.html)
  - **Java requirement:** 14.0 requires Java 25. — [Squash release notes index v15](https://tm-en.doc.squashtest.com/v15/release-notes/index.html)
  - **Dated patch releases:** 13.0.2 (3/24/2026) and 14.0.5 (8/31/2026). — [Squash 14.x notes](https://tm-en.doc.squashtest.com/v15/release-notes/squash/squash-tm-14.x.html)
  - **Recent requirement-related fix:** "the last execution of test cases linked to high-level requirements [was] displayed randomly". — [Squash 14.x notes](https://tm-en.doc.squashtest.com/v15/release-notes/squash/squash-tm-14.x.html)
  - **License (UNVERIFIED):** third-party directories say LGPL-3.0, or "LGPL v3 or Apache 2.0 depending on components". Not confirmed from the source repository. — [alternativeto](https://alternativeto.net/software/squash-tm/about/)

- **TestLink**
  - GPL-2.0; no GitHub releases are published. The README says "1.9.20 will be the last version of the 1.9.x family", that 2.x is still being worked on (as of 2025-12-06), and that it "is not supported by a company or a foundation but is result of usage of free time". — [TestLink GitHub](https://github.com/TestLinkOpenSourceTRMS/testlink-code)
  - The repository was last pushed 2026-11-25 (GitHub API, 2026-12-04).
  - TestLink's requirement module was not verified in this session.

- **Tuleap (Enalean)**
  - The vendor feature page says Test Management can "associate unit and functional tests with requirements or stories" and "Generate a traceability matrix and export test campaign directly from Tuleap Test Management for audits and compliance purposes". It can also launch and monitor CI jobs. — [Tuleap Test Management](https://www.tuleap.org/features/test-management%20)
  - Community edition is described as GNU GPL with no user limits (third-party listing; UNVERIFIED whether Test Management is fully included in Community). — [search-result excerpt, us.fitgap.com](https://us.fitgap.com/products/tuleap)
  - The GitHub API returned 404 for `Enalean/tuleap` on 2026-12-04, so the source location and release dates were not verified.

- **ReportPortal**
  - Apache v2.0 (site footer). Blog post dated 2026-04-02: "TMS will be available for free as part of ReportPortal's open-source offering". The TMS allows teams to "create and manage test cases directly within ReportPortal" and "report both automated and manual test results". SSO/SAML and LDAP move to the paid subscription, and Active Directory support ends from 26.1. — [ReportPortal blog](https://reportportal.io/blog/refocusing-reportportal-investing-in-core-automation-value/)
  - Requirements management is not mentioned in that post. — [ReportPortal blog](https://reportportal.io/blog/refocusing-reportportal-investing-in-core-automation-value/)
  - Releases: 26.1 on 2026-11-20, 26.0.8 on 2026-11-26 (GitHub API, 2026-12-04). — [GitHub releases](https://github.com/reportportal/reportportal/releases)

**Test reporting and docs-as-code traceability tools**

- **Allure Report**
  - Allure 3 v3.33.0 (2026-11-05) and Allure 2 2.46.2 (2026-11-10), both Apache-2.0 (GitHub API, 2026-12-04). — [allure3 releases](https://github.com/allure-framework/allure3/releases), [allure2 releases](https://github.com/allure-framework/allure2/releases)
  - Allure 3 supports three link types: web link, issue link, and TMS link. SDK APIs include Java `@TmsLink`, JS `tms("TMS-456", ...)`, and Gherkin tags `@tms:`/`@allure.tms:`. — [Allure 3 docs: readability](https://allurereport.org/docs/v3/readability/)
  - No requirement coverage matrix feature was found in the Allure Report docs (gap; see Gaps).

- **Allure TestOps (commercial):** $39 per user/month for both Cloud and On-premise, with a free trial. Requirements traceability is not mentioned on the pricing page. — [qameta.io/pricing](https://qameta.io/pricing/)

- **sphinx-test-reports (useblocks)**
  - MIT. The standalone repo is archived: "Sphinx-Test-Reports is now developed in useblocks/sphinx-needs" (packages/sphinx-test-reports). — [archived repo](https://github.com/useblocks/sphinx-test-reports)
  - Releases from the monorepo: sphinx-test-reports v4.0.0 (2026-11-04) and v3.0.0 (2026-10-14); sphinx-needs v9.3.0 (2026-11-19); a separate `ub-test-reports` v2.0.0 (2026-11-04) whose license and product status were not checked. — [sphinx-needs releases](https://github.com/useblocks/sphinx-needs/releases)
  - Directives: `test-file` ("Documents all test cases from a junit-based xml file"), `test-suite`, `test-case`, and `test-report`. It has a JUnit parser and a JSON parser. Objects "are based on Sphinx-Needs", so Sphinx-Needs filtering and linking apply. — [sphinx-test-reports docs](https://sphinx-test-reports.readthedocs.io/en/latest/)

- **mlx.xunit2rst (Melexis):** converts xUnit/JUnit XML to reStructuredText "with traceable items" for the mlx.traceability Sphinx extension, so test reports are linked to test cases. — [xunit2rst docs](https://melexis.github.io/xunit2rst/readme.html), [PyPI](https://pypi.org/project/mlx-xunit2rst)

- **StrictDoc**
  - Latest release 0.33.0 (2026-12-02). The GitHub API reports license "NOASSERTION", so the license was not verified from the API. — [StrictDoc releases](https://github.com/strictdoc-project/strictdoc/releases)
  - No native JUnit result import was found. In discussion #2162 (opened 2024-11-21, labelled Backlog, last comment 2025-04-20), a user built an XSLT that turns JUnit XML into `.sdoc` with a custom TEST_RESULT element. The maintainer suggested standalone Python scripts on the StrictDoc Python API and gave no timeline. — [StrictDoc discussion #2162](https://github.com/strictdoc-project/strictdoc/discussions/2162)
  - A StrictDoc presentation snippet lists "2025: Extending traceability to test and coverage reports". UNVERIFIED that this shipped. — [StrictDoc docs PDF (search snippet)](https://strictdoc.readthedocs.io/_/downloads/en/latest/pdf/)

- **OpenFastTrace (OFT)**
  - GPL-3.0. Latest release 4.12.1 (2026-11-27). 4.12.0 (2026-11-27) added `#` as revision separator, JSX/TSX tag import, and native binaries for Linux, Windows and macOS. A `changes_4.12.2.md` exists in the repo, but no 4.12.2 release was seen. — [OFT releases](https://github.com/itsallcode/openfasttrace/releases), [changes_4.12.0](https://github.com/itsallcode/openfasttrace/blob/main/doc/changes/changes_4.12.0.md)
  - Plugins: "You can add new importers, exporters, and reporters by using plugins". JARs are loaded from `%APPDATA%/oft/plugins/` on Windows. — [OFT plugins.md](https://github.com/itsallcode/openfasttrace/blob/main/doc/plugins.md)
  - Official itsallcode repos (2026-12-04): asciidoc-plugin ("AsciiDoc-importer"), gradle, maven, github-action, intellij-plugin, vscode-extension, language-server, ai-skills, architecture-template, pdf-importer (last pushed 2019), lambda. None is a test-result importer or reporter. A GitHub issue search for "junit" or "test result" in the OFT repo found no feature request. — [itsallcode org](https://github.com/itsallcode)
  - OFT has an XML tracing report (ASPEC). The repo ships `doc/aspec-sample.xml`, a machine-readable trace a merge script could consume. — [aspec-sample.xml](https://github.com/itsallcode/openfasttrace/blob/main/doc/aspec-sample.xml)

- **LOBSTER (BMW)**
  - AGPL-3.0. Releases lobster-1.1.1 (2026-11-25) and lobster-1.1.0 (2026-11-16) (GitHub API, 2026-12-04). — [LOBSTER releases](https://github.com/bmw-software-engineering/lobster/releases)
  - Tools: lobster-python, lobster-trlc, lobster-json, lobster-cpp, lobster-cpptest, lobster-codebeamer, lobster-gtest and lobster-pkg; report tools lobster-report, lobster-html-report, lobster-online-report, lobster-rst-report and lobster-ci-report. — [LOBSTER GitHub](https://github.com/bmw-software-engineering/lobster)
  - lobster-gtest parses GoogleTest XML *result* files. Each `<testcase>` becomes an Activity with `status` "ok", "fail" (if a `<failure>` child exists) or "not run" (if `status != "run"`). Requirement tags come from `<property name="lobster-tracing">` (comma-separated). — [lobster/tools/gtest/gtest.py](https://github.com/bmw-software-engineering/lobster/blob/main/lobster/tools/gtest/gtest.py)
  - Tags are emitted by a public-domain header macro, `LOBSTER_TRACE(prop)`, which calls `RecordProperty("lobster-tracing", ...)` plus file and line. — [support/gtest/include/lobster_gtest.h](https://github.com/bmw-software-engineering/lobster/blob/main/support/gtest/include/lobster_gtest.h)
  - Coverage status ignores test results. `determine_status` computes OK, PARTIAL, MISSING or JUSTIFIED purely from up/down references and justifications. The test `status` is not used there, and the HTML report prints "Status:" only for Requirement items. — [lobster/common/items.py](https://github.com/bmw-software-engineering/lobster/blob/main/lobster/common/items.py), [html_report.py](https://github.com/bmw-software-engineering/lobster/blob/main/lobster/tools/core/html_report/html_report.py)

- **OSQAr:** a project with pages titled "Test Results & Traceability" (C and Python examples) appeared in search results. The page returned 404 on fetch, so it is UNVERIFIED. — [search result URL](https://bitvortex.github.io/OSQAr/examples/c/05_test_results.html)

### Inferences
- Among the open-source TMS, Squash TM Community is the only one verified to have requirements as first-class objects with coverage *and* executions (manual plus CI-imported) in one data model. It can therefore produce "requirement -> test case -> last execution status" natively. Whether the standard report prints tested version/commit and date per execution was not verified; Squash records iterations/campaigns, so version is usually encoded in the iteration or campaign name.
- Kiwi TCMS gives "test Y passed in build B of version V on date D". But "requirement X" is only a free-text string on the test case, so a per-requirement coverage roll-up would need an export plus a script. That is the same work as the self-build plan.
- LOBSTER is the only docs-as-code tool that ingests pass/fail per test with a requirement tag. Its coverage view still counts a failing test as tracing coverage, so a "verified/not verified" column needs post-processing of the `.lobster` JSON.
- For the stated plan (OFT link coverage plus a script that merges JUnit XML), no OFT plugin exists to reuse. A self-built merger can read OFT's ASPEC XML output and the JUnit XML. Alternatively, a custom OFT *reporter* plugin (Java) could be written; the plugin mechanism supports reporters.
- AGPL-3.0 (LOBSTER) matters only if the company offers modified LOBSTER as a network service to third parties. Internal CI use is normally unproblematic (general license reading, not legal advice).

### Gaps
- Squash TM: exact license per component, and whether the standard "requirement coverage" report shows execution date and build/version per execution. Not verified.
- Tuleap: whether Test Management (TTM) is part of the free Community edition in 2026, its release dates, and its repo location.
- TestLink requirement/coverage features in the current code: not verified.
- Allure Report: no documented requirement-coverage or traceability view found. Allure TestOps traceability features were not documented on the pricing page.
- ReportPortal TMS: whether requirements or links to external requirement IDs are supported.
- StrictDoc: whether any native test-result import shipped in 0.2x–0.33. No release note was found.

---

## Q2: Conventions to tag tests with requirement IDs in common frameworks, and how they appear in JUnit XML

### Takeaway
There is no formal JUnit XML standard for requirement IDs. The de facto patterns are a `<property name="requirements" value="REQ-1,REQ-2"/>` (or `requirement`) inside `<testcase><properties>` (popularized by Xray), a tool-specific property such as `lobster-tracing`, or encoding the ID in the test name. pytest and GoogleTest can emit such properties natively. Robot Framework, Unity/Ceedling and Playwright's built-in reporter need a listener, a post-processing step, or a third-party reporter.

### Cited Findings
- **Xray JUnit XML conventions** (testcase-level):
  - `test_key` / `test_id`.
  - `requirement` (attribute or property, single key) and `requirements` (property, comma-separated).
  - `test_summary`, `test_description` (CDATA), `tags`, `testrun_comment`.
  - `testrun_evidence`: `<item name="file.png">` with base64 content.
  - `testrun_customfield:<name>`.
  - `started-at` / `finished-at` attributes in ISO 8601 (UTC assumed without offset).
  - No Xray-specific testsuite-level properties are defined.
  - Source: [Xray docs: Taking advantage of JUnit XML reports](https://docs.getxray.app/display/XRAYCLOUD/Taking+advantage+of+JUnit+XML+reports)
- **pytest**
  - `record_property("key", value)` adds `<properties><property name="..." value="..."/></properties>` inside `<testcase>`. Warning: "using this feature will break schema verifications for the latest JUnitXML schema". — [pytest docs: output](https://docs.pytest.org/en/stable/how-to/output.html)
  - `record_xml_attribute` (experimental) adds arbitrary attributes, e.g. `assertions="REQ-1234"`. — [pytest docs: output](https://docs.pytest.org/en/stable/how-to/output.html)
  - `record_testsuite_property` (session-scoped, since 4.5) writes `<testsuite><properties>` and is "compatible with the latest xunit standard". It suits global facts such as version or environment. — [pytest docs: output](https://docs.pytest.org/en/stable/how-to/output.html)
- **GoogleTest:** `RecordProperty("key", value)` (string or int). "The last value recorded for a key will be emitted to the XML output". The documented example shows it as an *attribute* on `<testcase>`. Keys must be valid XML attribute names and may not be `name`, `status`, `time`, `classname`, `type_param` or `value_param`. — [GoogleTest advanced guide](https://google.github.io/googletest/advanced.html)
  - LOBSTER's parser reads `<testcase><properties><property>` children from GoogleTest XML. — [lobster gtest.py](https://github.com/bmw-software-engineering/lobster/blob/main/lobster/tools/gtest/gtest.py). This implies current GoogleTest versions also emit `<properties>` children; the exact GoogleTest version that introduced this is UNVERIFIED.
- **LOBSTER convention for C++:** `LOBSTER_TRACE("REQ-ID")` and `LOBSTER_EXCLUDE("reason")` macros wrap `RecordProperty("lobster-tracing"/"lobster-exclude", ...)` plus file and line. The header is public domain. — [lobster_gtest.h](https://github.com/bmw-software-engineering/lobster/blob/main/support/gtest/include/lobster_gtest.h)
- **Unity / Ceedling (embedded C)**
  - Ceedling's `report_tests_log_factory` plugin produces JUnit XML (default `junit_tests_report.xml` in `<build root>/artifacts/<context>`). Unity execution times are 0 unless `UNITY_INCLUDE_EXEC_TIME` is defined. Documentation page is for Ceedling 1.1.0. — [Ceedling 1.1.0 plugin docs](https://throwtheswitch.github.io/Ceedling/1.1.0/plugins/report-tests-log-factory/)
  - Ceedling latest release is v1.2.3 (2026-11-20) (GitHub API, 2026-12-04). — [Ceedling releases](https://github.com/ThrowTheSwitch/Ceedling/releases)
  - Unity itself writes no XML; `stylize_as_junit.rb` converts Unity output to JUnit XML. — [throwtheswitch Google group](https://groups.google.com/g/throwtheswitch/c/7qjhT3U0oGk)
  - The older `xml_tests_report` plugin produced xUnit-format XML; a 2019 practitioner post shows it feeding Jenkins via XSL. — [Embedded Artistry 2019](https://embeddedartistry.com/blog/2019/2/25/unit-testing-and-reporting-on-a-build-server-using-ceedling-and-unity/)
- **Robot Framework**
  - Tags are not written as xUnit `<property>` natively. A forum thread asking to put requirement IDs into the `-x` xUnit file points to a feature request (`log_property`) and a workaround: a listener whose `xunit_file` method post-processes the file. — [Robot Framework forum](https://forum.robotframework.org/t/customize-xunit-properties/1764)
  - Latest release v7.5.1 (2026-11-02) (GitHub API, 2026-12-04). — [RF releases](https://github.com/robotframework/robotframework/releases)
  - Some consumers ignore properties; for example, Azure DevOps does not display `<property>` in web test results. — [Microsoft Q&A](https://learn.microsoft.com/en-us/answers/a/12216789)
- **Playwright**
  - Built-in JUnit reporter options documented: `outputFile` / `PLAYWRIGHT_JUNIT_OUTPUT_FILE`, `stripANSIControlSequences`, `includeProjectInTestName`, `omitTags`, `PLAYWRIGHT_JUNIT_SUITE_ID` / `_NAME`. Annotation-to-property options are not documented there. — [Playwright reporters](https://playwright.dev/docs/test-reporters)
  - Xray enhancements were in the built-in reporter until v1.33 and moved to `@xray-app/playwright-junit-reporter` from v1.34. That package offers `embedAnnotationsAsProperties` (test annotations become `<property>`) and `textContentAnnotations`. — [npm @xray-app/playwright-junit-reporter](https://npmjs.com/package/@xray-app/playwright-junit-reporter)
  - Repo is Apache-2.0, last pushed 2026-10-15 (GitHub API, 2026-12-04). — [Xray-App/playwright-junit-reporter](https://github.com/Xray-App/playwright-junit-reporter)
  - A TestRail guide also uses `embedAnnotationsAsProperties: true`. — [TestRail: Integrating with Playwright](https://support.testrail.com/hc/en-us/articles/9682231778324-Integrating-with-Playwright)
- **Allure:** requirement or test-case IDs are attached as TMS links (`@TmsLink`, `tms()`, `@tms:` tags). They appear in Allure's own result JSON, not in JUnit XML. — [Allure 3 docs: readability](https://allurereport.org/docs/v3/readability/)
- **JUnit (Java):** JUnit 5.14.4 (2026-04-26) notes "Legacy XML reports now include parent display names" (search snippet). JUnit 6.1.x was released in 2026. — [JUnit 5.14.4 release notes](https://docs.junit.org/5.14.4/release-notes/), [JUnit 6.1.0 notes](https://docs.junit.org/6.1.0/release-notes.html)
- **CTRF (Common Test Report Format, JSON)** was proposed in the StrictDoc discussion as an alternative input "which carry tags for linking". — [StrictDoc discussion #2162](https://github.com/strictdoc-project/strictdoc/discussions/2162)

### Inferences
- A pragmatic house convention for the merge script:
  - Accept requirement IDs from (a) `<property name="requirements">` or `requirement` (Xray style; pytest `record_property` and GoogleTest `RecordProperty` can emit it), (b) `lobster-tracing` if LOBSTER is ever used, and (c) a fallback regex on the test name.
  - Put version, commit and environment at testsuite level (pytest `record_testsuite_property`; elsewhere via CI post-processing).
- For Unity/Ceedling, the robust options are naming tests with the requirement ID (e.g. `test_REQ_123_...`) or a sidecar mapping. Another option is keeping OFT-style source tags in the test file and joining on the test function name, because the JUnit XML from Ceedling has no property mechanism found in this research.
- Using the Xray property names costs nothing and keeps a migration path open to Xray, TestRail (which also uses `embedAnnotationsAsProperties`) or other tools that understand them.

### Gaps
- CppUTest JUnit output (`-ojunit`) and any property support: not verified in this session.
- Cypress requirement-ID conventions in JUnit output (mocha-junit-reporter): not researched.
- JUnit 5 `@Tag` -> XML mapping, and Xray's JUnit 5 extension (`@Requirement`): not verified.
- Since which GoogleTest version `RecordProperty` values appear as `<properties>` children (as LOBSTER's parser expects) rather than only as attributes (as the docs example shows): not verified.

---

## Q3: Manual test and non-software verification evidence (protocols for manual tests, inspections, measurements)

### Takeaway
Standards (ISO/IEC/IEEE 29119-3, formerly IEEE 829) define the document types: test specification, execution log, incident report and completion report. Open-source TMS (Squash, Kiwi, ReportPortal TMS, Tuleap) provide manual execution with step results and attachments. The hard practical problem reported by practitioners is merging *manual* results with automated results in a versioned way. No source found describes a lightweight, open-source pattern for signed inspection or measurement protocols; this has to be designed in-house.

### Cited Findings
- **ISO/IEC/IEEE 29119-3 structure:** 2021 edition clause 8.10 "Test execution log" with subsections Unique identifier, Date/time, Description and Impact; Annex G "Test completion report". In the 2013 edition the log was 7.11 and the completion report 6.4. The standard is paywalled; only previews and tables of contents were accessible. — [VDE preview ed2.0](https://www.vde-verlag.de/iec-normen/preview-pdf/info_isoiecieee29119-3{ed2.0}en.pdf), [ANSI preview 2013](https://webstore.ansi.org/preview-pages/ISO/preview_ISO+IEC+IEEE+29119-3-2013.pdf), [iteh catalog 2021](https://standards.iteh.ai/catalog/standards/iso/b4f42a41-dd8f-446c-9674-238ba5dc90f1/iso-iec-ieee-29119-3-2021)
- **Completion report topics** (course slide summary, secondary source): testing performed, deviations from plan, completion evaluation, factors that blocked progress, test measures, residual risks, and deliverables. — [Edinburgh course: ISO 29119-3 examples](https://opencourse.inf.ed.ac.uk/sites/default/files/https/opencourse.inf.ed.ac.uk/st/2024/iso-29119-3-examples.pdf)
- **Practitioner pain point:** in StrictDoc discussion #2162, the user who built the JUnit -> `.sdoc` pipeline reports that manual test results were harder to merge and version. They proposed CI-prepared packages for manual testers, possibly served through an internal web portal, because requiring Python on every tester machine was a concern. A contributor wanted a release-time check that every requirement is covered "by tests or code reviews", meaning non-test verification methods. — [StrictDoc discussion #2162](https://github.com/strictdoc-project/strictdoc/discussions/2162)
- **TMS support for manual execution**
  - ReportPortal TMS will "report both automated and manual test results in real time" (announcement, April 2026). — [ReportPortal blog](https://reportportal.io/blog/refocusing-reportportal-investing-in-core-automation-value/)
  - Tuleap markets "Automated and Manual test campaigns". — [LinuxLinks review (search excerpt)](https://www.linuxlinks.com/tuleap-software-development-agile-management)
  - Squash TM Community covers test case design and execution with requirement coverage. — [squashtm.com/pricing](https://squashtm.com/pricing)
- **Evidence attachments in machine-readable results:** Xray's `testrun_evidence` property embeds base64 files (screenshots, measurement logs) in JUnit XML per test case. — [Xray docs](https://docs.getxray.app/display/XRAYCLOUD/Taking+advantage+of+JUnit+XML+reports)

### Inferences
- **Treat manual, inspection and measurement verifications as data, not prose.** Each verification activity becomes a record with: requirement IDs, method (T, I, A or D: test, inspection, analysis, demonstration), procedure/version, item under test (software version or commit, hardware revision, serial number), environment and equipment (including calibration ID and due date for measurements), measured value with limits and units, verdict, date/time, executor, reviewer, and attachments (photos, scope screenshots, raw CSV).
  - Capturing these in a simple form (YAML, CSV, or a spreadsheet exported to CSV) or as a JUnit-compatible XML or CTRF JSON fragment lets the same merge script treat them exactly like automated results.
  - This also covers non-software projects, where everything is inspection or measurement.
- **Signatures:** for a small company with non-regulated customers, a signed PDF of the final verification report (qualified or advanced e-signature, or a scanned wet signature) plus named executor and reviewer fields per record is usually sufficient. Per-record e-signatures in the style of FDA 21 CFR Part 11 are only needed if a regulated customer demands them (no source checked; see Gaps).
- A TMS such as Squash or Kiwi gives a ready UI for manual step execution with attachments, which is the main thing a pure docs-as-code approach lacks.

### Gaps
- No open-source template or tool was found that is specifically for signed inspection or measurement protocols linked to requirement IDs.
- The detailed field list of the 29119-3 test execution log beyond the clause headings could not be read (paywalled).
- Kiwi TCMS `TestExecution` fields (tested_by, build, start/stop date, case text version) were not verified from source in this session.
- Regulatory e-signature requirements (21 CFR Part 11, EU eIDAS) were not researched.

---

## Q4: Evidence integrity: recording tested version/commit, date and environment; archiving; what makes a report credible

### Takeaway
Credibility rests on four things: (1) every result is bound to an immutable identifier of what was tested (commit SHA or build ID, hardware revision); (2) raw evidence (JUnit XML, logs, measurement files) is archived beyond CI retention windows, ideally with hashes; (3) the report is generated rather than hand-edited; (4) failing, skipped and not-run results are shown as such. A formal, generic schema exists for (1): the in-toto test-result attestation predicate. CI defaults delete evidence after 30–90 days unless archived.

### Cited Findings
- **in-toto test-result predicate** (`https://in-toto.io/attestation/test-result/v0.1`, version 0.1.0):
  - Fields: `result` (PASSED, WARNED or FAILED, required), `configuration` (list of ResourceDescriptor, required), `url` (optional link to the test run/logs "so verifiers can confirm the test ran against the expected subject"), and `passedTests`, `warnedTests`, `failedTests`.
  - Subject: the tested source artifacts, identified by digest; the example uses `gitCommit`.
  - Source: [in-toto test-result predicate](https://github.com/in-toto/attestation/blob/main/spec/predicates/test-result.md)
- **Kiwi TCMS** binds results to `TCMS_PRODUCT_VERSION` (default `GIT_COMMIT`) and `TCMS_BUILD` (default CI `BUILD_NUMBER`). — [Kiwi docs](https://kiwitcms.readthedocs.io/en/latest/plugins/automation-frameworks.html)
- **pytest** `record_testsuite_property` is the schema-compliant way to put environment facts (example: `ARCH`, `STORAGE_TYPE`) into JUnit XML. — [pytest docs](https://docs.pytest.org/en/stable/how-to/output.html)
- **Xray** records `started-at` / `finished-at` per test case in ISO 8601. — [Xray docs](https://docs.getxray.app/display/XRAYCLOUD/Taking+advantage+of+JUnit+XML+reports)
- **CI retention**
  - GitHub Actions: "By default, the artifacts and log files generated by workflows are retained for 90 days before they are automatically deleted". — [GitHub docs: retention](https://docs.github.com/en/organizations/managing-organization-settings/configuring-the-retention-period-for-github-actions-artifacts-and-logs-in-your-organization)
  - From 2026-10-01, checks, workflow runs and statuses are governed by the same retention setting. — [GitHub changelog 2026-08-27](https://github.blog/changelog/2026-08-27-actions-retention-will-cover-checks-workflow-runs-and-statuses?from=bd_signal)
  - GitLab: default artifact expiry 30 days (instance setting, overridable with `expire_in`); GitLab.com applied a 30-day expiry for new job artifacts from 2020. — [GitLab admin docs: job artifacts](https://docs.gitlab.com/ee/administration/job_artifacts.html), [GitLab blog 2020](https://about.gitlab.com/blog/job-artifact-meta-data-expiration-change)
- **"Green but unverified" in LOBSTER:** the tracing status is computed from links only, so a requirement traced to a failing test still shows as traced. — [lobster items.py](https://github.com/bmw-software-engineering/lobster/blob/main/lobster/common/items.py)

### Inferences
- **Minimum metadata per result row in the verification matrix:** requirement ID and revision (OFT `~1`/`#1`), verification ID and method, verdict (passed, failed, skipped, not run, blocked), timestamp (ISO 8601 with timezone), tested item version (git describe, full commit SHA, firmware build ID; hardware revision or serial for HIL and bench), test environment (runner image or toolchain versions, HIL rig ID, instrument IDs), CI job URL or ID, executor (person or CI), and the source result file name with its SHA-256.
- **Archive rule:** at release, copy raw result files, logs and the generated matrix into an immutable store such as a git tag, a release asset or a WORM bucket, because GitHub (90 days) and GitLab (30 days) delete them by default. Optionally wrap the summary in an in-toto test-result attestation signed with Sigstore or GPG to make tampering evident.
- **Report credibility checklist:**
  - Generated from raw data by a versioned script whose own commit is printed in the report.
  - States the baseline (requirement document version, software version, hardware revision).
  - Shows every requirement, including uncovered, failed and waived ones, with justification.
  - Distinguishes "linked" from "passed", and passed results on the *release* version from passed results on older builds.
  - Lists open deviations.
  - Is signed and dated by a responsible person.
- These points come from the cited mechanisms and general engineering practice; no single authoritative source was found that lists "what customers accept".

### Gaps
- No primary source (standard or customer study) was found that defines minimum content for a customer-facing verification report outside regulated domains (DO-178C, ISO 26262, IEC 62304 were not researched here).
- Practitioner blog claims seen in search results (e.g. "auditors want raw execution records", "a hand-maintained spreadsheet RTM doesn't survive an audit") came from low-authority SEO blogs. They are not cited as facts.

---

## Q5: Effort of self-building such a report vs. adopting a tool: what practitioners report

### Takeaway
No quantified effort figures (hours or person-days) were found. Qualitative reports show that even "adopting" requires glue code: Squash needs a JUnit -> JSON parser plus a REST call, Robot Framework needs a listener, and Playwright needs a third-party reporter. Docs-as-code users who built JUnit -> requirement pipelines (XSLT/Python) report that the automated part is straightforward, while manual results, versioning and multi-run merges are the hard parts.

### Cited Findings
- **StrictDoc discussion #2162 (2024-11 to 2025-04):**
  - A user built XSLT from JUnit XML and Doxygen tagfiles to `.sdoc`, with test UIDs equal to GoogleTest names, plus a CI-generated TEST_RESULT element.
  - Open issues: `@relation` didn't work with the custom grammar, manual results were hard to merge and version, and there is a "chicken-and-egg" problem (tests must run before results exist, so it is unclear whether StrictDoc must run twice).
  - The maintainer suggested starting with "a minimal script" on the Python API.
  - Other participants pointed to LOBSTER and AWS Duvet, and to CTRF JSON as input.
  - Source: [StrictDoc discussion #2162](https://github.com/strictdoc-project/strictdoc/discussions/2162)
- **Squash TM CI integration** is itself a scripted pipeline: JUnit/xUnit -> parser -> Squash JSON -> `POST api/rest/latest/import/results/{iteration_id}`, with matching by automated test reference. — [Squash doc: post-to-squash](https://tm-en.doc.squashtest.com/v15/howto/ci-cd/post-to-squash.html), [Squash parse-results](https://tm-en.doc.squashtest.com/v14/howto/ci-cd/parse-results.html)
- **Robot Framework** needs a custom listener to put requirement IDs into xUnit output. — [RF forum](https://forum.robotframework.org/t/customize-xunit-properties/1764)
- **Version-drift maintenance burden:** Squash 14 requires Java 25, and Xsquash4Jira sync for instances on 13 or earlier stops after 2026-11-01. — [Squash release notes index](https://tm-en.doc.squashtest.com/v15/release-notes/index.html), [Squash 15.x notes](https://tm-en.doc.squashtest.com/v15/release-notes/squash/squash-tm-15.x.html)
- **Kiwi TCMS release pace:** roughly monthly (v17.2 on 2026-11-17, v17.3 on 2026-11-24), implying regular container upgrades for self-hosters. — [Kiwi releases](https://github.com/kiwitcms/Kiwi/releases)

### Inferences
- **Self-build is small for the automated path.** Parse JUnit XML, extract requirement IDs from properties or names, join with OFT's ASPEC XML (or OFT's tag export), and render HTML, PDF or Markdown: likely a few hundred lines of Python. Python's standard library XML parser is enough, and junitparser-style libraries exist.
- **The real effort is elsewhere:**
  - Defining the convention for manual, inspection and measurement records.
  - Deciding "which result counts" (latest run on the release baseline, and what to do with skipped results).
  - Handling multiple runs per requirement (HIL plus unit plus bench).
  - Archiving.
  - These have to be solved whether or not a tool is adopted.
- **Adopting a TMS (Squash or Kiwi)** adds hosting and upgrade cost (Java 25 for Squash 14+; monthly Kiwi releases) and a second source of truth next to OFT. Requirements would need to be synced into Squash (no OFT importer exists), or Kiwi's free-text requirement field would have to be used. For a handful of people with mostly git-based requirements, the docs-as-code self-build plus a simple manual-record format is likely lower total effort. A TMS is mainly worth it if many manual step-by-step test executions with attachments are needed.

### Gaps
- No Reddit (r/QualityAssurance, r/embedded) or Hacker News threads with concrete effort numbers were found by the searches performed.
- No case study comparing total cost of ownership of a self-hosted open-source TMS against a script was found.

---

## Q6: License, maintenance status (last release), hosting and small-team effort: summary table

### Takeaway
All open-source candidates listed below except TestLink are actively maintained as of late 2026. Releases in Oct–Dec 2026 were found for Kiwi TCMS, OpenFastTrace, LOBSTER, sphinx-needs/sphinx-test-reports, StrictDoc, Allure and ReportPortal; Squash TM published versions 14.x and 15.x in 2026. TestLink is effectively in maintenance limbo (1.9.20 final, 2.x unfinished).

### Cited Findings

| Tool | License | Latest release (date) | Hosting | Req. link | Reads results | Source |
|---|---|---|---|---|---|---|
| Kiwi TCMS | GPL-2.0 | v17.3 (2026-11-24) | Self-host (Docker) or SaaS 35–2000 $/mo | Free-text field | Yes (JUnit XML, pytest, RF, JUnit5…) | [releases](https://github.com/kiwitcms/Kiwi/releases), [kiwitcms.org](https://kiwitcms.org/) |
| Squash TM | Open source Community (license UNVERIFIED, reportedly LGPL-3.0) | 15.0.5 / 14.0.10 LTS (dates not on index) | Self-host Community free; Cloud from 2,000 €/yr (≤5 users) | First-class requirements with coverage | Yes (REST import; Orchestrator) | [pricing](https://squashtm.com/pricing), [release notes](https://tm-en.doc.squashtest.com/v15/release-notes/index.html) |
| TestLink | GPL-2.0 | 1.9.20 (no GH releases); 2.x WIP | Self-host (PHP) | (not verified) | (not verified) | [GitHub](https://github.com/TestLinkOpenSourceTRMS/testlink-code) |
| Tuleap | GPL Community (third-party claim) | not verified | Self-host or vendor | Yes (vendor claim, incl. matrix export) | CI integration (vendor claim) | [Tuleap TTM](https://www.tuleap.org/features/test-management%20) |
| ReportPortal (+TMS) | Apache-2.0 | 26.1 (2026-11-20), 26.0.8 (2026-11-26) | Self-host (Docker/K8s) | Not documented | Yes (agents) | [blog](https://reportportal.io/blog/refocusing-reportportal-investing-in-core-automation-value/), [releases](https://github.com/reportportal/reportportal/releases) |
| Allure Report 3 | Apache-2.0 | v3.33.0 (2026-11-05) | Static HTML | TMS/issue links | Yes (own adapters) | [releases](https://github.com/allure-framework/allure3/releases), [docs](https://allurereport.org/docs/v3/readability/) |
| sphinx-test-reports | MIT | v4.0.0 (2026-11-04), in sphinx-needs monorepo | Static docs | Via Sphinx-Needs links | Yes (JUnit XML, JSON) | [sphinx-needs releases](https://github.com/useblocks/sphinx-needs/releases), [docs](https://sphinx-test-reports.readthedocs.io/en/latest/) |
| StrictDoc | (API: NOASSERTION) | 0.33.0 (2026-12-02) | Static/web UI | Native | No native import found | [releases](https://github.com/strictdoc-project/strictdoc/releases), [#2162](https://github.com/strictdoc-project/strictdoc/discussions/2162) |
| OpenFastTrace | GPL-3.0 | 4.12.1 (2026-11-27) | CLI/Java, native binaries | Native (tags) | No (no plugin exists) | [releases](https://github.com/itsallcode/openfasttrace/releases), [plugins.md](https://github.com/itsallcode/openfasttrace/blob/main/doc/plugins.md) |
| LOBSTER | AGPL-3.0 | lobster-1.1.1 (2026-11-25) | CLI/Python | Native | GoogleTest XML status (ok/fail/not run), not used in coverage | [releases](https://github.com/bmw-software-engineering/lobster/releases), [gtest.py](https://github.com/bmw-software-engineering/lobster/blob/main/lobster/tools/gtest/gtest.py) |
| mlx.xunit2rst | (not checked) | (not checked) | Sphinx | Via mlx.traceability | Yes (JUnit XML) | [docs](https://melexis.github.io/xunit2rst/readme.html) |

### Inferences
- **Lowest-friction additions to an OFT-based setup:**
  - (a) A self-built Python merger (OFT ASPEC XML plus JUnit XML plus manual-record files), or
  - (b) switching the docs layer to Sphinx-Needs with sphinx-test-reports, which already renders JUnit results as linkable objects. Moving away from OFT is a larger change.
- **If a TMS is wanted for manual and bench tests,** Squash TM Community (free, self-hosted, requirements and coverage) is functionally closest. Its cost is Java 25 / server upkeep.
- Kiwi TCMS is lighter to run (Docker) but weaker on requirements.

### Gaps
- Squash TM component licenses, and the exact release date of 15.0.5.
- Tuleap repository, release dates and Community feature scope.
- License and maintenance of mlx.xunit2rst.

---

## Q7: Commercial reference points (feature patterns and entry prices)

### Takeaway
Commercial tools converge on the same pattern: requirement objects (often Jira issues) <- test cases <- test runs/executions with environment and version, plus JUnit XML import keyed by test ID or properties and a traceability or coverage report. For a small team, entry prices (read 2026-12-04) range from free tiers of 3–4 users (Testiny, Qase) to about $35–$39 per user/month (Qase Teams, TestRail, Allure TestOps). Xray costs about $100/year for up to 10 Jira users on top of Jira.

### Cited Findings
- **TestRail**
  - Professional $38 per user/month billed annually (the FAQ on the same page says $39). Enterprise $78 per user/month.
  - On-premise "Requires 10+ seats and a 12-month minimum contract".
  - "Reports on traceability & defects" are included from Essentials upward.
  - Source: [testrail.com/pricing](https://www.testrail.com/pricing/), read 2026-12-04.
- **Xray (Jira app)**
  - Cloud Standard about $100/year for up to 10 Jira users.
  - Priced on the total number of Jira users on the site; no free tier, trial only.
  - The live Marketplace pricing tab was not fetched, so this needs verification.
  - Sources: [Xray test management (search snippet)](https://www.getxray.app/test-management), [Atlassian Community](https://community.atlassian.com/forums/Jira-questions/How-does-X-Ray-Flat-Fee-work-Same-with-Zephyr/qaq-p/3191570)
  - Feature pattern: JUnit XML properties `requirements`, `test_key`, `testrun_evidence`, and `started-at`/`finished-at`. — [Xray docs](https://docs.getxray.app/display/XRAYCLOUD/Taking+advantage+of+JUnit+XML+reports)
- **Qase**
  - Free $0 for up to 4 users, without the requirement traceability matrix or audit logs.
  - Teams $35/user/month billed yearly ($42 monthly), including the Requirement Traceability Matrix and audit logs. Enterprise is custom.
  - Free plan allows 5k API-submitted results per month.
  - Source: [qase.io/pricing](https://qase.io/pricing), read 2026-12-04.
- **Testiny**
  - Free for up to 3 users. Starter $15.42, Business $17.08 (from 5 users; includes "Automation"), Enterprise $25.00 per user/month (packages of 5 seats). Yearly billing gives 2 months free.
  - Traceability is not mentioned on the pricing page.
  - Source: [testiny.io/pricing](https://www.testiny.io/pricing/), read 2026-12-04.
- **Allure TestOps:** $39 per user/month for Cloud or On-premise. — [qameta.io/pricing](https://qameta.io/pricing/)
- **AIO Tests (Jira app):** claims to be free for Jira Cloud teams of up to 10 users (search snippet, not verified). — [aiotests.com/pricing](https://www.aiotests.com/pricing)

### Inferences
- **Feature patterns worth copying into a self-built matrix:**
  - Xray's JUnit property names.
  - TestRail and Qase-style "run" objects that carry milestone/version and environment.
  - A "latest result per requirement per version" roll-up with explicit untested/failed states.
  - Evidence attachments per execution.
- **Cost for a team of three to five:**
  - Qase Free or Testiny Free covers basic test management, but not traceability in Qase's case.
  - Traceability tiers cost roughly $35–$40 per user/month, or about $1,300–$2,400 per year for 3–5 users at Qase Teams/TestRail pricing.
  - Xray is cheap but requires Jira as the requirement store.

### Gaps
- EUR prices and VAT handling for TestRail, Qase and Testiny were not captured.
- The Xray Marketplace price was not read from the primary page.
- Whether Testiny's plans include a requirements/traceability feature at all was not visible on the pricing page.
