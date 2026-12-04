# Docs-as-code requirements management and traceability tools: alternatives and complements to OpenFastTrace (as of 2026-12-04)

Method note: Repository metrics (stars, last push, license, open issues incl. PRs, commits in the last 52 weeks, latest release) come from GitHub REST API queries (`/repos`, `/releases`, `/stats/participation`) and the PyPI JSON API, both run on 2026-12-04. Each repo URL below is the source for its metrics. Feature claims come from each project's own docs or source files, read on the same day. Where a finding comes from a search snippet or from my background knowledge rather than from a page I read, it is marked or moved to Gaps.

## Q1: How are requirements written, and how are stable IDs and versions/revisions handled?

### Takeaway
OFT uses plain Markdown or RST with IDs of the form `type~name~revision`. The revision number is part of the link, so changing a requirement makes its existing coverage outdated. StrictDoc uses its own strict SDoc DSL with a UID plus an optional machine ID (MID). Sphinx-Needs uses RST directives with IDs and keeps versions in needs.json. Doorstop stores one YAML file per item with a content fingerprint. TRLC is a typed DSL. BASIL keeps work items in a database behind a web UI.

### Cited Findings
**OpenFastTrace (OFT)**
- The ID syntax is `type~name~revision`, e.g. `dsn~validate-authentication-request~1`. Coverage tags look like `[impl->dsn~...~1]` — [OFT input format support](https://openfasttrace.itsallcode.org/user_guide/reference/input_format_support.html)
- Since 4.12.0 (2026-11-27), `#` can be used instead of `~` as the revision separator. This avoids Markdown rendering the name as strikethrough. The double-tilde syntax stays valid — [changes_4.12.0](https://github.com/itsallcode/openfasttrace/blob/main/doc/changes/changes_4.12.0.md)
- Specifications are written in Markdown with OFT-readable items, and OFT "helps you find outdated code passages" — [OFT User Guide](https://openfasttrace.itsallcode.org/user_guide/user_guide.html)
- The Markdown and RST item sections are `Needs`, `Depends`, `Covers` and `Tags`. An RST importer was added in 4.0.0 (2024-04-03) — [changes_4.0.0](https://github.com/itsallcode/openfasttrace/blob/main/doc/changes/changes_4.0.0.md)
- Gherkin `.feature` scenarios can themselves be specification items, with `Covers` and `Needs` (4.7.0, 2026-07-28) — [changes_4.7.0](https://github.com/itsallcode/openfasttrace/blob/main/doc/changes/changes_4.7.0.md)
- 4.6.0 (2026-07-19) added status filtering at import (`-w/--wanted-statuses`). This lets draft or proposed items be excluded — [changes_4.6.0](https://github.com/itsallcode/openfasttrace/blob/main/doc/changes/changes_4.6.0.md)
- The SpecObject XML format (Elektrobit/ReqM2 heritage) is still supported. OFT 5.0.0, planned for Q4 2027, will replace it with an OFT-native exchange and report format; a draft schema is under `doc/schemas` — [changes_4.10.0](https://github.com/itsallcode/openfasttrace/blob/main/doc/changes/changes_4.10.0.md)
- OFT descends from ReqMgr (3SOFT, 2003) and ReqM2, tools built for automotive safety-critical tracing — [OFT About us](https://github.com/itsallcode/openfasttrace/blob/main/doc/about_us.md)

**StrictDoc**
- Requirements are written in `.sdoc` files, with one file per document and requirements grouped in sections. The grammar is explicit and type-safe, built with textX. Doorstop by contrast uses one YAML file per requirement — [StrictDoc FAQ](https://github.com/strictdoc-project/strictdoc/blob/main/docs/strictdoc_03_faq.sdoc)
- Custom document grammars (user-defined fields) are supported — [StrictDoc feature map](https://github.com/strictdoc-project/strictdoc/blob/main/docs/strictdoc_02_feature_map.sdoc)
- There are two identifiers. The UID is human-readable. The MID (machine identifier) is auto-generated and optional, enabled per document with `ENABLE_MID`; when used, the document needs an explicit grammar — [StrictDoc User Guide (source)](https://github.com/strictdoc-project/strictdoc/blob/main/docs/strictdoc_01_user_guide.sdoc)
- MIDs are "strongly recommended" for change tracking. Without them, a UID change makes it impossible to tell whether a node was modified or relocated — [StrictDoc User Guide, Diff/changelog screen](https://github.com/strictdoc-project/strictdoc/blob/main/docs/strictdoc_01_user_guide.sdoc)
- StrictDoc started as a Doorstop fork and was later rewritten from scratch — [StrictDoc FAQ](https://github.com/strictdoc-project/strictdoc/blob/main/docs/strictdoc_03_faq.sdoc)

**Sphinx-Needs**
- Sphinx-Needs defines class-like "need" objects in Sphinx/RST: by default requirements, specifications, implementations and test cases. The types can be customized — [sphinx-needs README](https://github.com/useblocks/sphinx-needs/tree/master/packages/sphinx-needs)
- needs.json holds a `versions` object keyed by the `conf.py` version, plus `current_version`. "The new version is stored beside the old version(s) inside the needs.json", so archiving it in Git builds a history. An experimental format "2a2" instead stores one snapshot per file — [Sphinx-Needs builders](https://sphinx-needs.readthedocs.io/en/latest/builders.html)
- Need IDs can be namespaced, e.g. `nc::m2::REQ_1`. The grammar is defined in the `ub-needs-exchange` library — [ub-needs-exchange README](https://github.com/useblocks/sphinx-needs/tree/master/packages/ub-needs-exchange)

**Doorstop**
- Each item (requirement, test case, ...) is a YAML file in a directory. A directory forms a document, and the documents form a tree — [Doorstop README](https://github.com/doorstop-dev/doorstop)
- Each item has a `reviewed` fingerprint over its UID, text and links (optionally extended attributes). Doorstop compares it with the current fingerprint to detect unreviewed changes — [Doorstop item reference](https://github.com/doorstop-dev/doorstop/blob/develop/docs/reference/item.md)
- Other attributes include `active`, `derived`, `normative`, `level` and `header` — [Doorstop item reference](https://github.com/doorstop-dev/doorstop/blob/develop/docs/reference/item.md)

**TRLC + LOBSTER**
- TRLC ("Treat Requirements Like Code") is a BMW domain-specific language for writing and linking requirements with metadata. Types are defined in `.rsl` files and records in `.trlc` files. It comes with a pure-Python reference implementation and a static analyser for user-defined check rules — [TRLC README](https://github.com/bmw-software-engineering/trlc); [TRLC LRM](https://bmw-software-engineering.github.io/trlc/lrm-latest.html)
- LOBSTER takes requirements from TRLC, Codebeamer, or PKG — [LOBSTER README](https://github.com/bmw-software-engineering/lobster)
- LOBSTER requirement items carry a `status` field — [LOBSTER schemas](https://github.com/bmw-software-engineering/lobster/blob/main/documentation/schemas.md)

**BASIL**
- BASIL is a web UI with a REST API. Work items are software requirements, test specifications, test cases, test runs, test run configurations, justifications and documents. They are mapped onto "snippets" of a software component specification or of source code — [BASIL README](https://github.com/elisa-tech/BASIL)
- Requirements can be imported from SPDX 3 JSON, YAML, JSON, CSV or XLSX. Work items have a history and lifecycle states (new, in progress, in review, ...) — [BASIL README](https://github.com/elisa-tech/BASIL)
- BASIL needs a database, PostgreSQL by default — [BASIL how_to_run_it](https://github.com/elisa-tech/BASIL/blob/main/docs/source/how_to_run_it.rst)

### Inferences
- OFT is the only tool in this set that puts the revision in the link ID. Bumping `~1` to `~2` breaks every downstream coverage until someone updates it, which is a built-in "re-verify after change" mechanism. Doorstop gets a similar effect from fingerprints; StrictDoc and Sphinx-Needs have no equivalent in the core.
- OFT's Markdown fits OpenSpec's Markdown specs best. StrictDoc (SDoc) and TRLC (`.trlc`) would need a second format or a conversion step.
- BASIL is not "plain text in Git" at its core: its primary store is a PostgreSQL database.

### Gaps
- Whether Sphinx-Needs auto-generates IDs or can enforce an ID regex was not re-verified in this session (background knowledge: `needs_id_required` and `needs_id_regex` exist).
- Whether Sphinx-Needs accepts MyST Markdown as well as RST was not verified in this session.
- It is unclear whether BASIL now supports Git-stored work items. A 2025 Linux Plumbers talk titled "BASIL – Traceability as Code" appeared in search results ([LPC PDF](https://lpc.events/event/19/contributions/2199/attachments/1738/4007/BASIL%20-%20Traceability%20as%20Code.pdf)) but was not read.

## Q2: How are links to code, tests and non-code evidence (inspection protocols, measurement reports) made?

### Takeaway
All the text tools link to code through comment tags or markers. OFT supports the most languages; StrictDoc has language-aware function-level scopes; LOBSTER parses C++ via clang-tidy and GoogleTest via a macro. Non-code evidence is handled the same way everywhere: it becomes another item type (OFT artifact type, StrictDoc node, Sphinx need, Doorstop document) or a file reference. No tool has a special "inspection protocol" object.

### Cited Findings
- **OFT** tag importer languages: Ada, C, C++, C#, Doxygen, SQL/PLS, config files (`.cfg`, `.conf`, `.ini`), Go, Groovy, Java, JavaScript, Kotlin, Lua, Objective-C, Perl, PHP, Protobuf, Python, R, Rust, Shell, Swift, Terraform, TypeScript, Visual Basic and Windows batch. It also reads JSON, TOML, HTML, YAML and PlantUML; Gherkin and Markdown/RST comments can carry coverage tags as well — [OFT input format support](https://openfasttrace.itsallcode.org/user_guide/reference/input_format_support.html)
- **OFT**: a single tag can cover several items, e.g. `// [impl -> dsn~a~1, dsn~b~2]` (4.6.0) — [changes_4.6.0](https://github.com/itsallcode/openfasttrace/blob/main/doc/changes/changes_4.6.0.md)
- **OFT**: the needed artifact types can be declared, e.g. `[dsn->req~1password-login~1>>impl,test]` — [OFT input format support](https://openfasttrace.itsallcode.org/user_guide/reference/input_format_support.html)
- **OFT**: 4.8.0 separates direct from transitive defects in the reports — [changes_4.8.0](https://github.com/itsallcode/openfasttrace/blob/main/doc/changes/changes_4.8.0.md)
- **OFT**: an IntelliJ plugin is available (also for PyCharm and CLion) — [OFT README](https://github.com/itsallcode/openfasttrace)
- **StrictDoc**: source files link to requirements with `@relation(REQ-1, scope=file|class|function...)` markers. Language-aware scopes exist for supported languages, and the markers are Doxygen-compatible — [StrictDoc User Guide (source)](https://github.com/strictdoc-project/strictdoc/blob/main/docs/strictdoc_01_user_guide.sdoc)
- **StrictDoc**: code can also be linked from the requirement side, with relation roles (Parent/Child/File) — [StrictDoc User Guide](https://strictdoc.readthedocs.io/en/stable/strictdoc_01_user_guide.html)
- **StrictDoc**: it reads gcovr JSON coverage reports for C/C++ as a document listing covered and uncovered functions, each linked to its source — [StrictDoc User Guide (source)](https://github.com/strictdoc-project/strictdoc/blob/main/docs/strictdoc_01_user_guide.sdoc)
- **Sphinx-Needs**: sphinx-codelinks creates needs "directly from source code comments" — [useblocks x-as-code reference](https://x-as-code.useblocks.com/reference/index.html); [sphinx-codelinks README](https://github.com/useblocks/sphinx-needs/tree/master/packages/sphinx-codelinks)
- **Sphinx-Needs**: the open-source ecosystem also includes sphinx-modeling (Pydantic schemas/constraints), sphinx-emf (EMF models) and libpdf (extracting requirements from PDFs) — [useblocks x-as-code reference](https://x-as-code.useblocks.com/reference/index.html)
- **Doorstop**: `links` point to parent UIDs and store the parent's fingerprint at review time. `references` point to external files such as `tests/test1.cpp`, optionally with a file hash — [Doorstop item reference](https://github.com/doorstop-dev/doorstop/blob/develop/docs/reference/item.md)
- **LOBSTER**: supported sources are C++ (`lobster-cpp` for code, `lobster-cpptest` for test code), C/C++ via Doxygen XML (third-party `lobster-doxygen` by NewTec), Python, Simulink/MATLAB via MISS_HIT, Rust (third-party, code only), GoogleTest, and a generic JSON importer — [LOBSTER README](https://github.com/bmw-software-engineering/lobster)
- **LOBSTER**: `lobster-cpp` needs a specific clang-tidy version — [LOBSTER README](https://github.com/bmw-software-engineering/lobster)
- **LOBSTER**: GoogleTest tests are tagged with the `LOBSTER_TRACE("req")` macro from `lobster_gtest.h`, which uses gtest RecordProperty — [lobster-gtest manual](https://github.com/bmw-software-engineering/lobster/blob/main/documentation/manual-lobster_gtest.md)
- **LOBSTER**: an activity's `framework` is free text, with examples such as "GTest", "SMTLIB Model" and "Hand-written analysis". Non-test evidence can therefore be modelled as an activity — [LOBSTER schemas](https://github.com/bmw-software-engineering/lobster/blob/main/documentation/schemas.md)
- **LOBSTER**: a "Justified" status covers unmet tracing expectations that have a justification — [LOBSTER user manual](https://github.com/bmw-software-engineering/lobster/blob/main/documentation/user-manual.md)
- **BASIL**: "Justifications" and "Documents" are first-class work items. Each relationship has a completeness percentage — [BASIL README](https://github.com/elisa-tech/BASIL)

### Inferences
- For non-software projects (inspection protocols, measurement reports), every tool works if you define an evidence item type, e.g. an OFT artifact type `insp` or `meas`, or a Doorstop document "VER". Only LOBSTER ("Hand-written analysis" activities, justifications) and BASIL (Justification and Document items) name non-test evidence explicitly.
- OFT's coverage model (`Needs: impl, utest, insp`) gives the most direct "every requirement has every required kind of evidence" check, with no code required.

### Gaps
- No tool documents a dedicated workflow for scanned PDF protocols or signed inspection records. Linking a PDF by file path (Doorstop `references`, StrictDoc File relations) is the closest. I could not verify whether OFT can tag PDFs; it cannot parse binary files, so the tag would have to sit in a Markdown sidecar.

## Q3: Can the tool ingest test RESULTS (e.g. JUnit XML) and show pass/fail per requirement, or only link coverage?

### Takeaway
OFT only checks link coverage; it has no test-result importer, which is why the custom script exists. Four alternatives ingest results natively. LOBSTER (GoogleTest XML gives ok/fail/not run, and JSON can carry a status) is the closest drop-in "tracing backbone with results". StrictDoc reads JUnit XML from pytest, CTest, GTest, LIT and nextest plus Robot Framework, but the docs still mark this experimental. Sphinx-Needs does it via sphinx-test-reports / ub-test-reports. BASIL triggers or collects runs from CI.

### Cited Findings
- **OFT**: the input format reference lists no test-report or JUnit importer, only spec and tag formats — [OFT input format support](https://openfasttrace.itsallcode.org/user_guide/reference/input_format_support.html)
- **LOBSTER**: test activities have `status` ∈ {ok, fail, not run}. If it is unset, LOBSTER assumes "ok", on the rationale that pre-commit checks should block failing tests — [LOBSTER schemas](https://github.com/bmw-software-engineering/lobster/blob/main/documentation/schemas.md)
- **LOBSTER**: `lobster-gtest` reads the GoogleTest XML after the tests run. It sets "not run" if the test was not executed, fail if a `<failure>` element exists, and ok otherwise — [lobster gtest.py source](https://github.com/bmw-software-engineering/lobster/blob/main/lobster/tools/gtest/gtest.py); [lobster-gtest manual](https://github.com/bmw-software-engineering/lobster/blob/main/documentation/manual-lobster_gtest.md)
- **StrictDoc**: it reads test reports "as SDoc content", establishing traceability between requirements, test cases and test results. Supported JUnit flavours are Pytest (`.pytest.junit.xml`), CTest (`.ctest.junit.xml`), Google Test (`.gtest.junit.xml`), LLVM LIT (`.lit.junit.xml`) and cargo-nextest (`.nextest.junit.xml`); Robot Framework `output.xml` (`.robot.xml`) is also supported — [StrictDoc User Guide (source), "Test report integration"](https://github.com/strictdoc-project/strictdoc/blob/main/docs/strictdoc_01_user_guide.sdoc)
- **StrictDoc**: the guide calls the JUnit feature "experimental… not received enough testing by the users", "expected to become stable by no later than 2025 Q4". That note is still on the main branch in Dec 2026. Robot Framework is also marked experimental — [StrictDoc User Guide (source)](https://github.com/strictdoc-project/strictdoc/blob/main/docs/strictdoc_01_user_guide.sdoc)
- **StrictDoc**: recent release notes add mapping of JUnit testcase `<properties>` and the cargo-nextest flavour — [StrictDoc release notes](https://github.com/strictdoc-project/strictdoc/blob/main/docs/strictdoc_04_release_notes.sdoc)
- **Sphinx-Needs**: sphinx-test-reports imports "test results from JUnit XML files as need objects and links them to specifications" — [useblocks x-as-code reference](https://x-as-code.useblocks.com/reference/index.html)
- **Sphinx-Needs**: sphinx-test-reports moved into the sphinx-needs monorepo; the old repo is archived. Latest is sphinx-test-reports 4.0.0 (2026-11-04) — [sphinx-test-reports (archived)](https://github.com/useblocks/sphinx-test-reports); [PyPI sphinx-test-reports](https://pypi.org/project/sphinx-test-reports/)
- **Sphinx-Needs**: the new `ub-test-reports` (2.0.0, 2026-11-04) turns test results into needs without running Sphinx. It has JUnit XML parsers (pytest, googletest, ctest, nose), a unified result vocabulary, deterministic case IDs, a `test-reports build needs` command that writes needs.json, and a pytest plugin — [ub-test-reports README](https://github.com/useblocks/sphinx-needs/tree/master/packages/ub-test-reports); [PyPI ub-test-reports](https://pypi.org/project/ub-test-reports/)
- **BASIL**: it has its own test infrastructure via tmt (containers, VMs, physical hardware). It can trigger, monitor and trace runs on Testing Farm, GitLab CI, GitHub Actions and LAVA, and collect results from KernelCI, GitLab CI, GitHub Actions and LAVA — [BASIL test_run docs](https://github.com/elisa-tech/BASIL/blob/main/docs/source/test_run.rst); [BASIL README](https://github.com/elisa-tech/BASIL)
- **Doorstop**: the docs describe no test-result import; tests are items or file `references` — [Doorstop item reference](https://github.com/doorstop-dev/doorstop/blob/develop/docs/reference/item.md)
- **mantra** (Rust): its latest commit "Only count trace coverage for lines that were executed" shows it uses test/coverage execution data — [mantra commits](https://github.com/mhatzl/mantra)

### Inferences
- The current plan (OFT plus a custom JUnit-to-requirement checker) rebuilds what LOBSTER, StrictDoc and Sphinx-Needs (via sphinx-test-reports) already ship. The checker is small but needs maintaining. OFT 5.0 (Q4 2027) will replace the SpecObject/XML report format, so a script that parses OFT's XML output will need porting.
- One option is to keep OFT and have the script emit OFT-readable "result" items, e.g. Markdown items of artifact type `testresult` covering `utest~...`. Failed tests would then show up as coverage gaps inside OFT's own report. This is my design inference, not a documented OFT feature.
- LOBSTER's default of assuming "ok" when no status is set is a trap for customer evidence. The pipeline must always provide real results.

### Gaps
- I did not test how StrictDoc renders pass/fail in the traceability matrix, or how it handles results from several runs (e.g. different hardware). The docs read cover only the format support.
- I did not check whether ubTrace (commercial) aggregates test results across versions.

## Q4: What reports/exports exist (HTML, PDF, Excel, ReqIF), and are they suitable as a customer acceptance document / RTM?

### Takeaway
StrictDoc has the broadest open-source output for customer deliverables: static HTML, PDF (HTML2PDF via Chrome), Excel XLSX import and export, ReqIF import and export, and RST to Sphinx. OFT produces only console text, HTML and XML tracing reports. Sphinx-Needs gives HTML/PDF via Sphinx; its ReqIF/ALM connectors are commercial (ubConnect). Doorstop publishes text, HTML, Markdown and LaTeX (to PDF) including a trace matrix, and exports XLSX/CSV. BASIL exports SPDX 3, HTML and PDF.

### Cited Findings
- **OFT**: the report chapters are "Console Tracing Report", "Report Summary", "XML Tracing Report" and "HTML Tracing Reports". PDF, Excel and ReqIF are not mentioned — [OFT User Guide](https://openfasttrace.itsallcode.org/user_guide/user_guide.html)
- **OFT**: the HTML report follows a dark theme automatically (4.6.0). An "overview" verbosity mode was added to the plain-text report (4.10.0) — [changes_4.6.0](https://github.com/itsallcode/openfasttrace/blob/main/doc/changes/changes_4.6.0.md); [changes_4.10.0](https://github.com/itsallcode/openfasttrace/blob/main/doc/changes/changes_4.10.0.md)
- **StrictDoc**: HTML export is the default (`strictdoc export docs/ --formats=html`) and also produces the project's own docs — [StrictDoc User Guide (source)](https://github.com/strictdoc-project/strictdoc/blob/main/docs/strictdoc_01_user_guide.sdoc)
- **StrictDoc**: PDF is produced by HTML2PDF, using Selenium and ChromeDriver/Chrome to print the HTML — [StrictDoc feature map](https://github.com/strictdoc-project/strictdoc/blob/main/docs/strictdoc_02_feature_map.sdoc)
- **StrictDoc**: it imports and exports ReqIF. It notes that ReqIF exchange is "tool-specific due to the flexibility of the ReqIF standard" — [StrictDoc feature map](https://github.com/strictdoc-project/strictdoc/blob/main/docs/strictdoc_02_feature_map.sdoc)
- **StrictDoc**: Excel import (XLS/XLSX to SDoc) and export (SDoc to XLSX) exist, as do RST export and PDF via Sphinx/LaTeX — [StrictDoc User Guide (source)](https://github.com/strictdoc-project/strictdoc/blob/main/docs/strictdoc_01_user_guide.sdoc)
- **StrictDoc**: it also has a traceability matrix page and a web GUI (`strictdoc server`) — [StrictDoc traceability matrix](https://strictdoc.readthedocs.io/en/latest/traceability_matrix.html); [StrictDoc feature map](https://github.com/strictdoc-project/strictdoc/blob/main/docs/strictdoc_02_feature_map.sdoc)
- **Sphinx-Needs**: sphinx-simplepdf builds PDFs from Sphinx with WeasyPrint, without LaTeX — [useblocks x-as-code reference](https://x-as-code.useblocks.com/reference/index.html)
- **Sphinx-Needs**: ubConnect (commercial) syncs with DOORS, Polarion, Codebeamer, Jama, Jira, Excel, ReqIF and SysML v2 — [useblocks x-as-code reference](https://x-as-code.useblocks.com/reference/index.html)
- **Sphinx-Needs**: needs.json and per-need JSON (`needs_id` builder) are machine-readable exports — [Sphinx-Needs builders](https://sphinx-needs.readthedocs.io/en/latest/builders.html)
- **Doorstop**: it publishes "plain text, HTML, LaTex or Markdown", for single documents or the whole tree "including trace matrix". The LaTeX output includes a `compile.sh` that runs pdflatex to make PDFs — [Doorstop publishing](https://github.com/doorstop-dev/doorstop/blob/develop/docs/cli/publishing.md)
- **Doorstop**: it exports and imports YAML, CSV, TSV and XLSX — [Doorstop interchange](https://github.com/doorstop-dev/doorstop/blob/develop/docs/cli/interchange.md)
- **LOBSTER**: reports are `lobster-html-report` (local HTML), `lobster-rst-report` (for Sphinx) and `lobster-ci-report` (CI) — [LOBSTER user manual](https://github.com/bmw-software-engineering/lobster/blob/main/documentation/user-manual.md)
- **LOBSTER**: the HTML report renders the tracing-policy diagram, which is "not qualified for safety-related use" — [LOBSTER README](https://github.com/bmw-software-engineering/lobster)
- **LOBSTER**: an example report is the TRLC project's own tracing report — [TRLC tracing report](https://bmw-software-engineering.github.io/trlc/tracing.html)
- **BASIL**: exports are SPDX (JSON-LD, DOT, PNG), an HTML traceability document per API mapping view, and PDF — [BASIL traceability_export](https://github.com/elisa-tech/BASIL/blob/main/docs/source/traceability_export.rst)
- **BASIL**: it exports the traceability matrix "in SPDX Model 3, HTML and PDF" — [BASIL README](https://github.com/elisa-tech/BASIL)
- **ReqIF library**: `strictdoc-project/reqif` is a standalone Python ReqIF parser/unparser, Apache-2.0, release 0.1.1 on 2026-11-15 — [reqif repo](https://github.com/strictdoc-project/reqif); [PyPI reqif](https://pypi.org/project/reqif/)

### Inferences
- For a formal customer acceptance document (PDF, ideally with an Excel RTM), OFT alone is weakest: its HTML report would have to be printed or post-processed. StrictDoc or Doorstop (LaTeX/PDF plus XLSX) cover this out of the box. Sphinx-Needs does too, with needtable plus the PDF builder, at higher setup effort.
- A realistic hybrid is OFT as the checker (CI gate) plus a small generator that turns OFT's XML report plus test results into a Markdown/HTML/PDF acceptance document. That generator is a second custom component, so the custom-script surface grows.

### Gaps
- I did not verify whether Sphinx-Needs can export needtable contents directly to Excel in the open-source core (background knowledge suggests no; there are community workarounds).
- Customer acceptance of any of these formats as contractual evidence is not documented anywhere I found. It depends on the contract.

## Q5: Baseline / release / change tracking (diffs between versions, impact of changed requirements)?

### Takeaway
No open-source text tool has a real baseline manager; Git tags are the baseline everywhere. Change impact comes from three mechanisms: OFT's revision numbers in IDs (stale coverage), Doorstop's fingerprints (suspect links and unreviewed items), and StrictDoc's Git-revision diff/changelog screen (experimental, best with MIDs). Sphinx-Needs stores versions in needs.json; ubTrace (commercial) adds version and change-log views. BASIL claims impact analysis of spec changes, inside its database.

### Cited Findings
- **OFT**: the revision number is part of every ID and of every coverage reference (`impl~name~2->dsn~...`), and OFT "helps you find outdated code passages" — [OFT input format support](https://openfasttrace.itsallcode.org/user_guide/reference/input_format_support.html); [OFT User Guide](https://openfasttrace.itsallcode.org/user_guide/user_guide.html)
- **OFT**: the user guide added "unwanted coverage" documentation and a section on "Understanding and fixing broken links" (4.2.0) — [changes_4.2.0](https://github.com/itsallcode/openfasttrace/blob/main/doc/changes/changes_4.2.0.md)
- **StrictDoc**: the "Git Diff/Changelog" feature is experimental. It is enabled via the `DIFF` project feature and shows a visual diff of added, removed and modified SDoc content between selected Git revisions. CLI: `strictdoc export . --generate-diff-git="HEAD^..HEAD"` — [StrictDoc User Guide (source)](https://github.com/strictdoc-project/strictdoc/blob/main/docs/strictdoc_01_user_guide.sdoc)
- **Doorstop**: the item fingerprint detects unreviewed changes. The parent fingerprint stored on each link flags children when a parent changes ("as a convenience to the writer since such change may also affect its children") — [Doorstop item reference](https://github.com/doorstop-dev/doorstop/blob/develop/docs/reference/item.md)
- **Sphinx-Needs**: needs.json keeps several versions side by side — [Sphinx-Needs builders](https://sphinx-needs.readthedocs.io/en/latest/builders.html)
- **Sphinx-Needs**: ubTrace (commercial) "shows relationships, versions, and change logs for audits and analysis" — [useblocks x-as-code reference](https://x-as-code.useblocks.com/reference/index.html)
- **BASIL**: it claims "Impact analysis of specification changes and automatic fix of warnings" and work-item history — [BASIL README](https://github.com/elisa-tech/BASIL)
- **Practitioner (HN)**: a Sphinx-Needs user sends deep links to renders of the develop, release or feature branch, i.e. per-branch builds act as baselines — [HN comment](https://news.ycombinator.com/item?id=41894631)

### Inferences
- For "proof at project end", the practical baseline in all tools is a Git tag plus the archived generated report (HTML/PDF) plus the archived test results. None of the tools archives results for you.
- OFT's revision mechanism is the most explicit change-impact signal for a small team, but it relies on discipline: people must bump revisions on meaningful changes. Doorstop's fingerprints are automatic but need `doorstop review`/`clear` steps.

### Gaps
- I did not verify whether OFT can compare two trace runs (e.g. release N vs. N+1); nothing in the docs read indicates such a feature.

## Q6: License, language/runtime, installation effort, maintenance status, backing organization, notable users

### Takeaway
All the main contenders are actively maintained in Dec 2026, with releases in the last 1–5 weeks, except BASIL (last release 2026-05-08, commits continue) and Doorstop (last release 2026-07-10, commits continue). StrictDoc and Sphinx-Needs are by far the most active. OFT is mid-sized and steady (10 releases from May to Nov 2026), and since 4.12 it ships Java-free native binaries. LOBSTER is AGPL-3.0 and TRLC GPL-3.0, which matters only if you distribute or modify them.

### Cited Findings
Metrics from GitHub/PyPI APIs on 2026-12-04:

| Tool | License | Runtime | Latest release (verified) | Stars | Commits last 52 wks | Backing |
|---|---|---|---|---|---|---|
| OpenFastTrace | GPL-3.0 | Java 17; native binaries since 4.12 | 4.12.1, 2026-11-27 | 223 | 115 | itsallcode community (ReqM2/3SOFT lineage) |
| StrictDoc | Apache-2.0 (PyPI; GitHub shows NOASSERTION) | Python ≥3.10 | 0.33.0, 2026-12-02 | 476 | 1,970 | strictdoc-project |
| Sphinx-Needs | MIT | Python ≥3.11, Sphinx | sphinx-needs 9.3.0, 2026-11-19 | 331 | 659 | useblocks GmbH |
| sphinx-test-reports / ub-test-reports | MIT | Python ≥3.11 | 4.0.0 / 2.0.0, 2026-11-04 | (archived repo: 36) | in monorepo | useblocks |
| Doorstop | LGPLv3 (README/PyPI; GitHub NOASSERTION) | Python ≥3.10, <3.15 | v3.2, 2026-07-10 | 708 | 242 | doorstop-dev community |
| TRLC | GPL-3.0 | Python | trlc-3.1.3, 2026-11-23 | 130 | 123 | BMW |
| LOBSTER | AGPL-3.0 | Python ≥3.10 | lobster-1.1.1, 2026-11-25 | 66 | 191 | BMW |
| BASIL | GPL-2.0 | Python API + web app + PostgreSQL, Podman | v1.8.12, 2026-05-08 | 64 | 61 | ELISA / Linux Foundation |

Repos: [OFT](https://github.com/itsallcode/openfasttrace), [StrictDoc](https://github.com/strictdoc-project/strictdoc), [Sphinx-Needs](https://github.com/useblocks/sphinx-needs), [sphinx-test-reports](https://github.com/useblocks/sphinx-test-reports), [Doorstop](https://github.com/doorstop-dev/doorstop), [TRLC](https://github.com/bmw-software-engineering/trlc), [LOBSTER](https://github.com/bmw-software-engineering/lobster), [BASIL](https://github.com/elisa-tech/BASIL); PyPI: [strictdoc](https://pypi.org/project/strictdoc/), [sphinx-needs](https://pypi.org/project/sphinx-needs/), [doorstop](https://pypi.org/project/doorstop/), [bmw-lobster](https://pypi.org/project/bmw-lobster/)

**OpenFastTrace**
- Installation options: Debian APT repo, Homebrew, JBang, Maven plugin, Gradle plugin, or the JAR. 4.x needs Java 17, and "only the latest version of OFT is actively supported" — [OFT README](https://github.com/itsallcode/openfasttrace)
- Since 4.12.0, native binaries ship for Linux x64/arm64, Windows x64 and macOS arm64. Since 4.10.0, releases include an SPDX 3 SBOM — [changes_4.12.0](https://github.com/itsallcode/openfasttrace/blob/main/doc/changes/changes_4.12.0.md); [changes_4.10.0](https://github.com/itsallcode/openfasttrace/blob/main/doc/changes/changes_4.10.0.md)
- The release history has a gap: 4.2.0 (2025-06-22), then 4.3.0 (2026-05-07). Ten releases followed between May and Nov 2026 — [OFT releases](https://github.com/itsallcode/openfasttrace/releases)
- OFT ships vendor-neutral AI-agent "skills" in `.agents/skills`: Reverse Specs (4.3.0) and Spec-driven Development/changeset (4.4.0). An `AGENTS.md` was added in 4.5.0 — [changes_4.3.0](https://github.com/itsallcode/openfasttrace/blob/main/doc/changes/changes_4.3.0.md); [changes_4.4.0](https://github.com/itsallcode/openfasttrace/blob/main/doc/changes/changes_4.4.0.md); [changes_4.5.0](https://github.com/itsallcode/openfasttrace/blob/main/doc/changes/changes_4.5.0.md)
- OFT says it is "used in safety-critical projects" — [changes_4.6.0](https://github.com/itsallcode/openfasttrace/blob/main/doc/changes/changes_4.6.0.md)
- Maven and Gradle plugins are maintained: Maven plugin 3.2.0 (2026-12-01), Gradle plugin 3.6.0 (2026-11-27) — [openfasttrace-maven-plugin](https://github.com/itsallcode/openfasttrace-maven-plugin); [openfasttrace-gradle](https://github.com/itsallcode/openfasttrace-gradle)

**StrictDoc**
- Installation is `pip install strictdoc` (Python 3.10+) or a Docker image — [StrictDoc User Guide (source)](https://github.com/strictdoc-project/strictdoc/blob/main/docs/strictdoc_01_user_guide.sdoc)
- The guide refers to DO-178C (aviation) and ECSS-E-ST-40C (space) — [StrictDoc User Guide (source)](https://github.com/strictdoc-project/strictdoc/blob/main/docs/strictdoc_01_user_guide.sdoc)
- Notable user: the Zephyr Project's (preliminary) requirements repo is "captured using StrictDoc" — [zephyrproject-rtos/reqmgmt](https://github.com/zephyrproject-rtos/reqmgmt)
- The FAQ also lists a BUGSENG blog post and an Automotive SPICE tutorial — [StrictDoc FAQ](https://github.com/strictdoc-project/strictdoc/blob/main/docs/strictdoc_03_faq.sdoc)
- Release cadence: 8 releases between 2026-11-18 and 2026-12-02 (0.31.0 to 0.33.0) — [StrictDoc releases](https://github.com/strictdoc-project/strictdoc/releases)

**Sphinx-Needs**
- Since about Sep–Oct 2026 the repo is a monorepo. It contains sphinx-needs, sphinx-test-reports, ub-test-reports, sphinx-codelinks, sphinx-mounts, ub-project, ub-needs-exchange, sphinx-ub-directives, sphinx-ai-index and sphinx-needs-testkit — [sphinx-needs packages](https://github.com/useblocks/sphinx-needs/tree/master/packages); [Sphinx-Needs releases](https://github.com/useblocks/sphinx-needs/releases)
- `ubproject.toml` is a shared declarative project file for all useblocks tools, including ubCode — [ub-project README](https://github.com/useblocks/sphinx-needs/tree/master/packages/ub-project)
- The commercial useblocks tools are ubConnect, ubCode (a VS Code extension that needs a license key) and ubTrace — [useblocks x-as-code reference](https://x-as-code.useblocks.com/reference/index.html); [ubCode/ubConnect licensing](https://x-as-code.useblocks.com/tutorials/licensing-setup.html)
- Prices are not published (search found none).
- Sphinx-Needs-Capri is under the Business Source License 1.1 — [sphinx-needs-capri](https://sphinx-needs-capri.readthedocs.io/en/latest/)
- Eclipse S-CORE (automotive OSS) maintains a "docs-as-code" toolchain built on Sphinx and Bazel; v9.2.0 was released 2026-11-30 — [eclipse-score/docs-as-code](https://github.com/eclipse-score/docs-as-code)
- Open-Needs (useblocks' server/API idea) is dormant: open-needs-server was last pushed 2024-06-19 and has 6 stars — [open-needs-server](https://github.com/open-needs/open-needs-server)

**Doorstop**
- Requires Python 3.10+ and a VCS; install via `pip install doorstop` — [Doorstop README](https://github.com/doorstop-dev/doorstop)
- The release notes for v3.1 and v3.2 on GitHub are empty — [Doorstop releases](https://github.com/doorstop-dev/doorstop/releases)

**TRLC / LOBSTER**
- Installation is `pip3 install bmw-lobster` (meta-package) or pipx — [LOBSTER README](https://github.com/bmw-software-engineering/lobster)
- The repo includes Bazel integration, a Safety Manual and a QUALIFICATION.md with ISO 26262 tool-qualification guidance ("can only serve as inspiration") — [LOBSTER QUALIFICATION.md](https://github.com/bmw-software-engineering/lobster/blob/main/QUALIFICATION.md)
- The TRLC implementation "is not very fast, but designed to be pedantically correct" — [TRLC README](https://github.com/bmw-software-engineering/trlc)
- Third-party LOBSTER extensions come from NewTec (lobster-doxygen, lobster-rust) — [LOBSTER README](https://github.com/bmw-software-engineering/lobster)

**BASIL**
- Deployment needs Podman containers plus a database (PostgreSQL default) — [BASIL how_to_run_it](https://github.com/elisa-tech/BASIL/blob/main/docs/source/how_to_run_it.rst)
- There is a public ELISA instance, and in-app AI suggestions use the OpenAI API — [BASIL README](https://github.com/elisa-tech/BASIL)

**Context, not a tracing tool:** OpenSpec (Fission-AI) has 76,400 stars and released v2.3.0 on 2026-12-02 (MIT, TypeScript) — [OpenSpec](https://github.com/Fission-AI/OpenSpec)

### Inferences
- Lowest install effort: OFT (a single native binary now), then Doorstop, StrictDoc and LOBSTER (pip), then Sphinx-Needs (Sphinx project setup), then BASIL (container stack plus DB).
- Bus-factor and stability: StrictDoc's very high churn (0.x versions, many releases per month) is good for features but risky for a pinned, reproducible acceptance pipeline. Pin versions. OFT's slower 4.x cadence and its explicit lifecycle and deprecation docs suit a small team better.
- AGPL (LOBSTER) and GPL (OFT, TRLC) are unproblematic for internal CI use. They would matter only if the company ships the tools to customers inside a product.

### Gaps
- Maintainer headcount and corporate funding for OFT and StrictDoc were not verified. I did not count contributors.
- Notable OFT users beyond "safety-critical projects" are not named in the docs I read.
- I could not confirm from the files read that Eclipse S-CORE uses Sphinx-Needs specifically; only Sphinx and Bazel were confirmed in MODULE.bazel and README. Background knowledge says it does.

## Q7: Fit for embedded C/C++ projects and for non-software projects

### Takeaway
For embedded C/C++, OFT (comment tags in any C/C++ file, no compiler toolchain needed), StrictDoc (function-scope `@relation`, gcovr coverage, CTest/GTest JUnit) and LOBSTER (clang-tidy based C++ extraction, GTest results) are the strongest. For non-software projects, the generic item-type tools (OFT, Doorstop, StrictDoc, Sphinx-Needs) work equally well, because evidence is just another document type.

### Cited Findings
- **OFT**: the tag importer supports C, C++, Doxygen, config files, YAML, PlantUML and Markdown/RST comments — [OFT input format support](https://openfasttrace.itsallcode.org/user_guide/reference/input_format_support.html)
- **StrictDoc**: it has language-aware scopes and Doxygen-compatible markers, reads gcovr JSON for C/C++ function coverage, and reads CTest and GoogleTest JUnit flavours — [StrictDoc User Guide (source)](https://github.com/strictdoc-project/strictdoc/blob/main/docs/strictdoc_01_user_guide.sdoc)
- **LOBSTER**: `lobster-cpp` needs a specific clang-tidy version. GoogleTest tracing uses the `LOBSTER_TRACE` macro. lobster-doxygen covers C/C++ via Doxygen XML — [LOBSTER README](https://github.com/bmw-software-engineering/lobster); [lobster-gtest manual](https://github.com/bmw-software-engineering/lobster/blob/main/documentation/manual-lobster_gtest.md)
- **BASIL**: it can run tests on physical hardware and on LAVA, an embedded board farm — [BASIL README](https://github.com/elisa-tech/BASIL); [BASIL test_run docs](https://github.com/elisa-tech/BASIL/blob/main/docs/source/test_run.rst)
- **Zephyr RTOS** (embedded) uses StrictDoc for its requirements work — [zephyrproject-rtos/reqmgmt](https://github.com/zephyrproject-rtos/reqmgmt)
- **Sara** is a new Rust CLI. Its author says it is from embedded backgrounds (automotive ASPICE, medical, avionics) and that it treats Markdown architecture docs and requirements as a knowledge graph — [Show HN: Sara](https://news.ycombinator.com/item?id=46752826); [Sara repo](https://github.com/cledouarec/sara)

### Inferences
- For embedded C with on-target tests (Unity, CppUTest, custom HIL rigs), results rarely arrive as GoogleTest XML. Expect a converter to JUnit or LOBSTER JSON whichever tool is chosen, so the custom result-script effort exists with every tool, just in different shapes.
- LOBSTER's clang-tidy dependency is heavyweight for small C firmware projects compared with OFT's regex-style tag scanning.
- For non-software projects (e.g. hardware, installations, services), OFT's Markdown items with `Needs: insp, meas` and coverage from Markdown protocol files, or Doorstop/StrictDoc documents for verification records, are fully adequate. BASIL and LOBSTER are code-centric.

### Gaps
- I found no published case study of OFT, StrictDoc or Doorstop used on a purely non-software (e.g. mechanical or plant engineering) project.

## Q8: Known weaknesses and criticisms from practitioners

### Takeaway
Little public practitioner criticism exists. Hacker News and Reddit threads on these tools are sparse; the community HN consensus is "process over tooling". The documented weaknesses come mostly from the projects themselves: Sphinx-Needs build performance at large scale, StrictDoc's experimental flags and churn, TRLC's speed, Doorstop's file-per-item model, LOBSTER's "status defaults to ok", and OFT's missing result import and limited output formats.

### Cited Findings
- **Sphinx-Needs performance**: one user reports ~20,000 internal plus 30,000 imported needs with a slow write phase, and proposes modular builds with Bazel — [sphinx-needs discussion #1220](https://github.com/useblocks/sphinx-needs/discussions/1220)
- **Sphinx-Needs performance**: the changelog notes that needtable/needuml filtering requires an O(N) scan of all needs — [Sphinx-Needs changelog](https://sphinx-needs.readthedocs.io/en/latest/changelog.html)
- **Sphinx-Needs performance**: a 2022 Sphinx-dev thread cites automotive Sphinx projects with more than 15,000 files and builds of over 1.5 h (Sphinx in general) — [sphinx-dev group](https://groups.google.com/g/sphinx-dev/c/vtCqrimejA8)
- **Sphinx-Needs format churn**: the experimental needs.json format "2a2" "is readable only by the release that wrote it" — [Sphinx-Needs builders](https://sphinx-needs.readthedocs.io/en/latest/builders.html)
- **Sphinx-Needs positive view**: an HN user says "Sphinx-Needs moved the needle" for low-effort docs-as-code architecture persistence — [HN comment](https://news.ycombinator.com/item?id=34555283)
- **StrictDoc**: it is only partially compatible with Sphinx (it uses docutils, not Sphinx) — [StrictDoc FAQ](https://github.com/strictdoc-project/strictdoc/blob/main/docs/strictdoc_03_faq.sdoc)
- **StrictDoc**: JUnit, Robot and Diff are labelled experimental — [StrictDoc User Guide (source)](https://github.com/strictdoc-project/strictdoc/blob/main/docs/strictdoc_01_user_guide.sdoc)
- **StrictDoc**: PDF output needs Chrome/ChromeDriver — [StrictDoc feature map](https://github.com/strictdoc-project/strictdoc/blob/main/docs/strictdoc_02_feature_map.sdoc)
- **StrictDoc on Doorstop**: one YAML file per requirement, and an implicit "ad-hoc" grammar (a competitor's view) — [StrictDoc FAQ](https://github.com/strictdoc-project/strictdoc/blob/main/docs/strictdoc_03_faq.sdoc)
- **LOBSTER**: a missing test status is treated as "ok" — [LOBSTER schemas](https://github.com/bmw-software-engineering/lobster/blob/main/documentation/schemas.md)
- **LOBSTER**: the HTML visualisation is not qualified for safety-related use — [LOBSTER README](https://github.com/bmw-software-engineering/lobster)
- **TRLC**: "not very fast" — [TRLC README](https://github.com/bmw-software-engineering/trlc)
- **OFT**: 4.10.0 fixed a Markdown importer bug that "silently dropp[ed] all specification items after a fenced code block that directly follows a section title". Silent item loss in the trace is a real risk class — [changes_4.10.0](https://github.com/itsallcode/openfasttrace/blob/main/doc/changes/changes_4.10.0.md)
- **OFT**: 4.10.0 also fixed the Gherkin importer dropping scenarios — [changes_4.10.0](https://github.com/itsallcode/openfasttrace/blob/main/doc/changes/changes_4.10.0.md)
- **OFT**: the SpecObject format will be removed in 5.0.0 (Q4 2027) — [changes_4.10.0](https://github.com/itsallcode/openfasttrace/blob/main/doc/changes/changes_4.10.0.md)
- **General (HN, 2023)**: "The old school approach is to use Excel and a Requirements Traceability Matrix… The failure in traceability is usually human error or lack of compliance". The thread's only tool recommendation was sphinx-needs.com — [Ask HN: What are you using for requirement traceability?](https://news.ycombinator.com/item?id=35376403)

### Inferences
- The "silent drop" class of bugs in OFT argues for a sanity check in CI: compare the count of items found with the expected count, or use OFT's own self-trace. This matters for any parser-based tool.
- The lack of practitioner reviews means the choice has to rest on a short hands-on pilot with one real project's requirements, more than on public opinion.

### Gaps
- I found no Reddit threads, and no substantive HN critique of OFT, StrictDoc or Doorstop specifically. The HN Algolia searches for "openfasttrace", "strictdoc" and "doorstop requirements" returned only link posts with no comments, e.g. [HN StrictDoc 2022](https://news.ycombinator.com/item?id=29896767) and [HN Doorstop 2018](https://news.ycombinator.com/item?id=17629814).

## Q9: Minor, legacy and new tools: are they alive?

### Takeaway
rmtoo, Reqflow, Eclipse Capra, Eclipse RMF/ProR, Open-Needs, reqtraq and T-Reqs are effectively dormant or dead. mlx.traceability (Melexis, Sphinx) is alive but low-activity. The only maintained open-source ReqIF building block found is the strictdoc `reqif` library. New, active Rust entrants are Sara, reqvire and mantra, but they are young and small.

### Cited Findings
- **rmtoo**: GPL-3.0-or-later. Latest release v26.0.2 (2025-07-16), last commit 2025-08-02, 0 commits in the last 52 weeks, i.e. dormant — [rmtoo](https://github.com/florath/rmtoo); [PyPI rmtoo](https://pypi.org/project/rmtoo/)
- **Reqflow**: C++. Latest GitHub release v1.6.0 (2019-03-11) with a newer tag v1.6.1. There are sporadic commits (one on 2026-11-09 adding `-req-contains-ref`) and one commit in the last 52 weeks, i.e. near-dormant — [goeb/reqflow](https://github.com/goeb/reqflow); [HN 2025 repost](https://news.ycombinator.com/item?id=42612578)
- **mlx.traceability** (Melexis Sphinx extension): GPL-3.0. Latest v11.8.3 (2026-02-24), 36 commits in the last 52 weeks, 26 stars, i.e. alive, low activity — [melexis/sphinx-traceability-extension](https://github.com/melexis/sphinx-traceability-extension); [PyPI mlx.traceability](https://pypi.org/project/mlx.traceability/)
- **Eclipse Capra**: the Eclipse project page says "Incubating", latest release 0.8.2 dated 2021-05-05. The GitHub repo's last commit is 2021-05-05 and it has 3 stars, i.e. dead in practice — [Eclipse Capra project](https://projects.eclipse.org/projects/modeling.capra); [eclipse-capra/capra](https://github.com/eclipse-capra/capra)
- **Eclipse RMF (incl. the ProR ReqIF GUI)**: "Incubating", latest release 0.14.0 dated 2016-03-01, i.e. dead — [Eclipse RMF project](https://projects.eclipse.org/projects/modeling.rmf)
- **strictdoc `reqif` library**: Apache-2.0, 0.1.1 (2026-11-15), 60 stars, i.e. alive — [strictdoc-project/reqif](https://github.com/strictdoc-project/reqif)
- **Open-Needs server**: last push 2024-06-19, i.e. dormant — [open-needs-server](https://github.com/open-needs/open-needs-server)
- **sphinx-needs-enterprise**: last push 2024-12-16, i.e. dormant (superseded by commercial ub* tools) — [sphinx-needs-enterprise](https://github.com/useblocks/sphinx-needs-enterprise)
- **reqtraq** (Daedalean, Go, Git-hook based): last push 2024-02-28, 9 stars, i.e. dormant — [daedaleanai/reqtraq](https://github.com/daedaleanai/reqtraq)
- **T-Reqs** (Chalmers, Git-based): last push 2021-04-14, i.e. dormant — [regot-chalmers/treqs](https://github.com/regot-chalmers/treqs)
- **Sara** (Rust, Markdown-based): Apache-2.0, 141 stars, sara-cli v0.12.5 (2026-12-03), launched on HN in Jan 2026 — [cledouarec/sara](https://github.com/cledouarec/sara); [Show HN](https://news.ycombinator.com/item?id=46752826)
- **reqvire** (Rust, "semantic engineering framework for building verifiable and traceable software"): Apache-2.0, v1.5.3 (2026-11-13), 29 stars, 326 commits in the last 52 weeks — [reqvire-org/reqvire](https://github.com/reqvire-org/reqvire)
- **mantra** ("Manuels Anforderungs-Tracing", Rust): MIT, newest tag v0.9.0, no GitHub release object, 54 stars, 155 commits in the last 52 weeks, uses coverage of executed lines — [mhatzl/mantra](https://github.com/mhatzl/mantra)

### Inferences
- None of the minor or new tools is a safer bet than OFT for a company's long-term evidence pipeline. Sara and reqvire are worth watching because they are Markdown-native like OpenSpec, but they lack track record.

### Gaps
- I did not verify the feature sets of rmtoo, Reqflow, mlx.traceability, Sara, reqvire or mantra in this session. The descriptions above are limited to repo metadata and README taglines. Background knowledge: Reqflow parses requirements from DOCX/ODT/PDF/text via regex and produces HTML or text reports, and mlx.traceability provides `item`/`item-matrix` directives with attribute and relationship checks. Both are unverified here.
- Reqflow's license was not confirmed (GitHub reports NOASSERTION).

## Q10: Overall — is OpenFastTrace the right tracing backbone, or is something else better?

### Takeaway
OFT remains a defensible backbone for this context. It is Markdown-native (fits OpenSpec), tool-neutral, light to install (native binary), has revision-based change impact, a flexible `Needs` coverage model that suits non-software evidence, and steady 2026 maintenance. Its two real gaps are exactly where the custom script sits: test-result ingestion and customer-grade reports (PDF/Excel). The strongest alternative for an all-in-one open-source acceptance package is StrictDoc. The strongest alternative "tracing engine with pass/fail" is LOBSTER. Sphinx-Needs is the most powerful but heaviest option.

### Cited Findings
- OFT has no JUnit/result importer, and its outputs are console text, HTML and XML — [OFT input format support](https://openfasttrace.itsallcode.org/user_guide/reference/input_format_support.html); [OFT User Guide](https://openfasttrace.itsallcode.org/user_guide/user_guide.html)
- StrictDoc has JUnit and Robot results (experimental), HTML, PDF, XLSX, ReqIF and a Git diff — [StrictDoc User Guide (source)](https://github.com/strictdoc-project/strictdoc/blob/main/docs/strictdoc_01_user_guide.sdoc); [StrictDoc feature map](https://github.com/strictdoc-project/strictdoc/blob/main/docs/strictdoc_02_feature_map.sdoc)
- LOBSTER reads ok/fail/not run from GoogleTest XML, has a generic JSON importer, and produces HTML, RST and CI reports — [LOBSTER schemas](https://github.com/bmw-software-engineering/lobster/blob/main/documentation/schemas.md); [lobster gtest.py](https://github.com/bmw-software-engineering/lobster/blob/main/lobster/tools/gtest/gtest.py); [LOBSTER user manual](https://github.com/bmw-software-engineering/lobster/blob/main/documentation/user-manual.md)
- Sphinx-Needs imports JUnit via sphinx-test-reports and ub-test-reports. Its ReqIF/ALM sync and dashboards are commercial — [useblocks x-as-code reference](https://x-as-code.useblocks.com/reference/index.html)

### Inferences
Comparison summary (my synthesis of the cited findings above):

| Criterion | OFT | StrictDoc | Sphinx-Needs (+test-reports) | Doorstop | TRLC+LOBSTER | BASIL |
|---|---|---|---|---|---|---|
| Requirement source format | Markdown/RST/Gherkin | SDoc DSL | RST (Sphinx) | YAML per item | TRLC DSL (or Codebeamer) | DB via web UI |
| Fit with OpenSpec Markdown | High | Low (conversion) | Low/medium | Low | Low (lobster-json possible) | Low |
| Code links C/C++ | Comment tags | `@relation`, function scope | codelinks comments | file references | clang-tidy / Doxygen | snippets/mapping |
| Test results (pass/fail) | No (custom script) | Yes, experimental | Yes | No | Yes (GTest; JSON status) | Yes (CI/tmt/LAVA) |
| Customer docs (PDF/Excel) | HTML only | HTML, PDF, XLSX, ReqIF | HTML, PDF; ReqIF commercial | HTML, LaTeX→PDF, XLSX | HTML/RST | HTML, PDF, SPDX |
| Change impact | Revision in ID | Git diff (experimental, MID) | needs.json versions; ubTrace (paid) | Fingerprints / suspect links | — (not documented in sources read) | Built-in impact analysis |
| Install effort | Very low | Low | Medium | Low | Medium (clang-tidy) | High (containers+DB) |
| Maturity/stability | Stable 4.x, 5.0 planned 2027 | 0.x, fast churn | 9.x, very active | 3.x, mature | Active, BMW | Active, ELISA |

- Recommendation-relevant reading: if the custom result script stays small (JUnit XML → per-requirement pass/fail table joined with OFT's XML trace), OFT plus the script is the least-effort, most tool-neutral stack. The script should be designed against OFT 5.0's announced new report format.
- If the team would rather not own a script and a report generator, StrictDoc gives the most out-of-the-box acceptance evidence. The cost is a non-Markdown source format and experimental result import; one option is to convert OpenSpec specs to SDoc or ReqIF.
- LOBSTER is the most direct OFT replacement if pass/fail must live inside the tracing engine. It has no Markdown requirement importer, so OpenSpec items would have to be emitted as LOBSTER JSON or TRLC.

### Gaps
- No hands-on benchmark was performed in this research. Suitability for a specific customer's acceptance format needs a pilot.
- LOBSTER's handling of requirement changes and versions was not found in the docs read.
