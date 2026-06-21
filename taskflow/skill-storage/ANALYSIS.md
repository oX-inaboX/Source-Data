# SKILL OVERLAP & MERGE ANALYSIS REPORT

Total unique skills in storage: 2138
Categories: 13

================================================================================

## SECTION 1: EXACT CONTENT DUPLICATES (same content, different names)

These skills have identical or near-identical content but different names.
Recommendation: MERGE into one canonical name, purge the rest.

### Group [2c383f3a] — 3 skills

  - internal-comms
    Category: 02-plan-spec
    Size: 1766 bytes
    Path: 02-plan-spec/internal-comms
  - internal-comms-anthropic
    Category: 99-review-purge-candidates
    Size: 1584 bytes
    Path: 99-review-purge-candidates/internal-comms-anthropic
  - internal-comms-community
    Category: 03-build-code
    Size: 1584 bytes
    Path: 03-build-code/internal-comms-community
  **MERGE: Keep `internal-comms`, purge: ['internal-comms-community', 'internal-comms-anthropic']**

### Group [bf6bc275] — 2 skills

  - code-documentation-doc-generate
    Category: 01-discovery-context
    Size: 2221 bytes
    Path: 01-discovery-context/code-documentation-doc-generate
  - documentation-generation-doc-generate
    Category: 01-discovery-context
    Size: 2227 bytes
    Path: 01-discovery-context/documentation-generation-doc-generate
  **MERGE: Keep `code-documentation-doc-generate`, purge: ['documentation-generation-doc-generate']**

### Group [14c2b8d9] — 2 skills

  - agents-v2-py
    Category: 02-plan-spec
    Size: 9543 bytes
    Path: 02-plan-spec/agents-v2-py
  - hosted-agents-v2-py
    Category: 02-plan-spec
    Size: 9517 bytes
    Path: 02-plan-spec/hosted-agents-v2-py
  **MERGE: Keep `agents-v2-py`, purge: ['hosted-agents-v2-py']**

### Group [edb3946e] — 2 skills

  - code-refactoring-tech-debt
    Category: 02-plan-spec
    Size: 10499 bytes
    Path: 02-plan-spec/code-refactoring-tech-debt
  - codebase-cleanup-tech-debt
    Category: 02-plan-spec
    Size: 10499 bytes
    Path: 02-plan-spec/codebase-cleanup-tech-debt
  **MERGE: Keep `code-refactoring-tech-debt`, purge: ['codebase-cleanup-tech-debt']**

### Group [17522f58] — 2 skills

  - brand-guidelines-anthropic
    Category: 06-git-ci-ship-docs
    Size: 2533 bytes
    Path: 06-git-ci-ship-docs/brand-guidelines-anthropic
  - brand-guidelines-community
    Category: 03-build-code
    Size: 2533 bytes
    Path: 03-build-code/brand-guidelines-community
  **MERGE: Keep `brand-guidelines-anthropic`, purge: ['brand-guidelines-community']**

### Group [ce1a8094] — 2 skills

  - code-refactoring-context-restore
    Category: 03-build-code
    Size: 6567 bytes
    Path: 03-build-code/code-refactoring-context-restore
  - context-management-context-restore
    Category: 99-review-purge-candidates
    Size: 6571 bytes
    Path: 99-review-purge-candidates/context-management-context-restore
  **MERGE: Keep `code-refactoring-context-restore`, purge: ['context-management-context-restore']**

### Group [bcb0c1aa] — 2 skills

  - error-debugging-error-analysis
    Category: 04-test-debug
    Size: 2489 bytes
    Path: 04-test-debug/error-debugging-error-analysis
  - error-diagnostics-error-analysis
    Category: 04-test-debug
    Size: 2491 bytes
    Path: 04-test-debug/error-diagnostics-error-analysis
  **MERGE: Keep `error-debugging-error-analysis`, purge: ['error-diagnostics-error-analysis']**

### Group [1cefd865] — 2 skills

  - error-debugging-multi-agent-review
    Category: 04-test-debug
    Size: 7093 bytes
    Path: 04-test-debug/error-debugging-multi-agent-review
  - performance-testing-review-multi-agent-review
    Category: 04-test-debug
    Size: 7115 bytes
    Path: 04-test-debug/performance-testing-review-multi-agent-review
  **MERGE: Keep `error-debugging-multi-agent-review`, purge: ['performance-testing-review-multi-agent-review']**


================================================================================

## SECTION 2: NEAR-DUPLICATES (same opening content, different names)

These skills share the same first ~400 chars of body content.
Recommendation: REVIEW each pair. Likely merge candidates.

### Near-dup group — 3 skills

  - internal-comms
    Category: 02-plan-spec
    Size: 1766 bytes
    Path: 02-plan-spec/internal-comms
  - internal-comms-anthropic
    Category: 99-review-purge-candidates
    Size: 1584 bytes
    Path: 99-review-purge-candidates/internal-comms-anthropic
  - internal-comms-community
    Category: 03-build-code
    Size: 1584 bytes
    Path: 03-build-code/internal-comms-community
  **REVIEW: These may be mergeable. Check content manually.**

### Near-dup group — 2 skills

  - code-documentation-doc-generate
    Category: 01-discovery-context
    Size: 2221 bytes
    Path: 01-discovery-context/code-documentation-doc-generate
  - documentation-generation-doc-generate
    Category: 01-discovery-context
    Size: 2227 bytes
    Path: 01-discovery-context/documentation-generation-doc-generate
  **REVIEW: These may be mergeable. Check content manually.**

### Near-dup group — 2 skills

  - agents-v2-py
    Category: 02-plan-spec
    Size: 9543 bytes
    Path: 02-plan-spec/agents-v2-py
  - hosted-agents-v2-py
    Category: 02-plan-spec
    Size: 9517 bytes
    Path: 02-plan-spec/hosted-agents-v2-py
  **REVIEW: These may be mergeable. Check content manually.**

### Near-dup group — 2 skills

  - code-refactoring-tech-debt
    Category: 02-plan-spec
    Size: 10499 bytes
    Path: 02-plan-spec/code-refactoring-tech-debt
  - codebase-cleanup-tech-debt
    Category: 02-plan-spec
    Size: 10499 bytes
    Path: 02-plan-spec/codebase-cleanup-tech-debt
  **REVIEW: These may be mergeable. Check content manually.**

### Near-dup group — 2 skills

  - codebase-cleanup-deps-audit
    Category: 02-plan-spec
    Size: 2333 bytes
    Path: 02-plan-spec/codebase-cleanup-deps-audit
  - dependency-management-deps-audit
    Category: 02-plan-spec
    Size: 2170 bytes
    Path: 02-plan-spec/dependency-management-deps-audit
  **REVIEW: These may be mergeable. Check content manually.**

### Near-dup group — 2 skills

  - brand-guidelines-anthropic
    Category: 06-git-ci-ship-docs
    Size: 2533 bytes
    Path: 06-git-ci-ship-docs/brand-guidelines-anthropic
  - brand-guidelines-community
    Category: 03-build-code
    Size: 2533 bytes
    Path: 03-build-code/brand-guidelines-community
  **REVIEW: These may be mergeable. Check content manually.**

### Near-dup group — 2 skills

  - code-refactoring-context-restore
    Category: 03-build-code
    Size: 6567 bytes
    Path: 03-build-code/code-refactoring-context-restore
  - context-management-context-restore
    Category: 99-review-purge-candidates
    Size: 6571 bytes
    Path: 99-review-purge-candidates/context-management-context-restore
  **REVIEW: These may be mergeable. Check content manually.**

### Near-dup group — 2 skills

  - code-review-ai-ai-review
    Category: 03-build-code
    Size: 15913 bytes
    Path: 03-build-code/code-review-ai-ai-review
  - performance-testing-review-ai-review
    Category: 03-build-code
    Size: 15927 bytes
    Path: 03-build-code/performance-testing-review-ai-review
  **REVIEW: These may be mergeable. Check content manually.**

### Near-dup group — 2 skills

  - hugging-face-model-trainer
    Category: 03-build-code
    Size: 27745 bytes
    Path: 03-build-code/hugging-face-model-trainer
  - huggingface-llm-trainer
    Category: 99-review-purge-candidates
    Size: 27741 bytes
    Path: 99-review-purge-candidates/huggingface-llm-trainer
  **REVIEW: These may be mergeable. Check content manually.**

### Near-dup group — 2 skills

  - hugging-face-trackio
    Category: 03-build-code
    Size: 5041 bytes
    Path: 03-build-code/hugging-face-trackio
  - huggingface-trackio
    Category: 99-review-purge-candidates
    Size: 4847 bytes
    Path: 99-review-purge-candidates/huggingface-trackio
  **REVIEW: These may be mergeable. Check content manually.**

### Near-dup group — 2 skills

  - error-debugging-error-analysis
    Category: 04-test-debug
    Size: 2489 bytes
    Path: 04-test-debug/error-debugging-error-analysis
  - error-diagnostics-error-analysis
    Category: 04-test-debug
    Size: 2491 bytes
    Path: 04-test-debug/error-diagnostics-error-analysis
  **REVIEW: These may be mergeable. Check content manually.**

### Near-dup group — 2 skills

  - error-debugging-multi-agent-review
    Category: 04-test-debug
    Size: 7093 bytes
    Path: 04-test-debug/error-debugging-multi-agent-review
  - performance-testing-review-multi-agent-review
    Category: 04-test-debug
    Size: 7115 bytes
    Path: 04-test-debug/performance-testing-review-multi-agent-review
  **REVIEW: These may be mergeable. Check content manually.**

### Near-dup group — 2 skills

  - hugging-face-papers
    Category: 07-research-data
    Size: 9543 bytes
    Path: 07-research-data/hugging-face-papers
  - huggingface-papers
    Category: 99-review-purge-candidates
    Size: 9348 bytes
    Path: 99-review-purge-candidates/huggingface-papers
  **REVIEW: These may be mergeable. Check content manually.**

### Near-dup group — 2 skills

  - hugging-face-vision-trainer
    Category: 09-mlops-ai
    Size: 29758 bytes
    Path: 09-mlops-ai/hugging-face-vision-trainer
  - huggingface-vision-trainer
    Category: 99-review-purge-candidates
    Size: 29993 bytes
    Path: 99-review-purge-candidates/huggingface-vision-trainer
  **REVIEW: These may be mergeable. Check content manually.**

### Near-dup group — 2 skills

  - hugging-face-jobs
    Category: 99-review-purge-candidates
    Size: 31595 bytes
    Path: 99-review-purge-candidates/hugging-face-jobs
  - huggingface-jobs
    Category: 99-review-purge-candidates
    Size: 31591 bytes
    Path: 99-review-purge-candidates/huggingface-jobs
  **REVIEW: These may be mergeable. Check content manually.**


================================================================================

## SECTION 3: SKILLS BY CATEGORY (counts)

### 00-meta-routing — 91 skills

  Substantial skills (>5KB): 71
    - code-review-and-quality (27522B)
    - m5-onboard (23757B)
    - security-and-hardening (18720B)
    - saga-orchestration (17032B)
    - web-performance-optimization (16421B)
    - doubt-driven-development (16397B)
    - kanban-orchestrator (15747B)
    - test-driven-development (15335B)
    - azure-maps-search-dotnet (15324B)
    - revops (15170B)
    ... and 61 more
  Small skills (<=5KB): 20
    - airflow-dag-patterns (1797B)
    - cardputer-buddy (1841B)
    - antigravity-workflows (2736B)
    - unslop (2798B)
    - tribal-overseer (2840B)
    - event-sourcing-architect (2953B)
    - opencode-delegate (3085B)
    - kanban (3162B)
    - workspace-dispatch (3317B)
    - app-builder (3570B)
    ... and 10 more

### 01-discovery-context — 34 skills

  Substantial skills (>5KB): 14
    - research-paper-writing (102437B)
    - llm-wiki (19903B)
    - sales-enablement (14414B)
    - code-wiki (14060B)
    - google-workspace (13339B)
    - qmd (13015B)
    - osint-investigation (11972B)
    - system-prompts (10812B)
    - coda-automation (9478B)
    - api-documenter (8439B)
    ... and 4 more
  Small skills (<=5KB): 20
    - wiki-changelog (1146B)
    - wiki-qa (1651B)
    - saas-integrations (1920B)
    - cloudflare-tunnel-updater (2160B)
    - code-documentation-doc-generate (2221B)
    - documentation-generation-doc-generate (2227B)
    - wiki-architect (2753B)
    - opensrc (2877B)
    - microsoft-docs (2891B)
    - context7-cli (2925B)
    ... and 10 more

### 02-plan-spec — 252 skills

  Substantial skills (>5KB): 154
    - seedance-real-estate (94954B)
    - dcf-model (49193B)
    - discord-bot-architect (38627B)
    - electron-development (27936B)
    - inventory-demand-planning (26061B)
    - 007 (22949B)
    - auri-core (21521B)
    - nestjs-expert (21458B)
    - impeccable (21118B)
    - readme (19772B)
    ... and 144 more
  Small skills (<=5KB): 98
    - aws-skills (1012B)
    - threat-mitigation-mapping (1395B)
    - projection-patterns (1426B)
    - security-requirement-extraction (1462B)
    - nextjs-app-router-patterns (1500B)
    - platform-scheduling (1504B)
    - sql-optimization-patterns (1533B)
    - react-native-architecture (1534B)
    - fastapi-templates (1576B)
    - cqrs-implementation (1590B)
    ... and 88 more

### 03-build-code — 629 skills

  Substantial skills (>5KB): 443
    - seedance-comic-to-video (86974B)
    - seedance-3d-cgi (71568B)
    - geoffrey-hinton (64239B)
    - fp-refactor (46125B)
    - agentphone (45518B)
    - slack-bot-builder (41865B)
    - azure-functions (36313B)
    - shopify-apps (35187B)
    - claude-code (34157B)
    - fp-backend (33785B)
    ... and 433 more
  Small skills (<=5KB): 186
    - cc-skill-strategic-compact (634B)
    - cc-skill-continuous-learning (638B)
    - ffuf-claude-skill (812B)
    - vexor (962B)
    - makepad-skills (1136B)
    - skill-seekers (1168B)
    - varlock-claude-skill (1248B)
    - screen-reader-testing (1391B)
    - tavily-web (1399B)
    - protocol-reverse-engineering (1403B)
    ... and 176 more

### 04-test-debug — 67 skills

  Substantial skills (>5KB): 46
    - agent-evaluation (36952B)
    - leiloeiro-risco (18104B)
    - ai-md (17889B)
    - instructor (16833B)
    - doc-coauthoring (16091B)
    - wordpress-penetration-testing (15302B)
    - deployment-validation-config-validate (14528B)
    - llm-evaluation (14401B)
    - shodan-reconnaissance (13697B)
    - spark-optimization (13651B)
    ... and 36 more
  Small skills (<=5KB): 21
    - pypict-skill (858B)
    - muapi-platform (944B)
    - infinite-gratitude (1314B)
    - error-handling-patterns (1584B)
    - dbt-transformation-patterns (1621B)
    - debugger (1654B)
    - backtesting-frameworks (1692B)
    - data-quality-frameworks (1784B)
    - quant-analyst (2091B)
    - error-debugging-error-trace (2119B)
    ... and 11 more

### 05-review-quality — 106 skills

  Substantial skills (>5KB): 63
    - seedance-cinematic (89913B)
    - seedance-music-video (80009B)
    - quality-nonconformance (30994B)
    - api-security-best-practices (23739B)
    - agentic-actions-auditor (20807B)
    - oss-forensics (19910B)
    - azure-mgmt-applicationinsights-dotnet (17647B)
    - ai-seo (17514B)
    - advanced-evaluation (16934B)
    - postgresql (16923B)
    ... and 53 more
  Small skills (<=5KB): 43
    - gh-address-comments (1278B)
    - startup-metrics-framework (1408B)
    - similarity-search-patterns (1419B)
    - stride-analysis-patterns (1426B)
    - risk-metrics-calculation (1455B)
    - address-github-comments (1708B)
    - attack-tree-construction (1812B)
    - vector-index-tuning (1836B)
    - fix-review (2149B)
    - risk-manager (2184B)
    ... and 33 more

### 06-git-ci-ship-docs — 324 skills

  Substantial skills (>5KB): 229
    - pytorch-fsdp (159270B)
    - seedance-fashion-lookbook (85556B)
    - seedance-social-hook (82002B)
    - seedance-cartoon (79831B)
    - seedance-anime-action (70270B)
    - jynx-operations (64216B)
    - seedance-product-360 (63129B)
    - yann-lecun (60406B)
    - elon-musk (60304B)
    - ilya-sutskever (59820B)
    ... and 219 more
  Small skills (<=5KB): 95
    - claude-scientific-skills (920B)
    - fal-platform (1066B)
    - claude-speed-reader (1090B)
    - create-pr (1121B)
    - example-command (1224B)
    - gdpr-data-handling (1403B)
    - nano-pdf (1407B)
    - memory-safety-patterns (1413B)
    - git-pushing (1428B)
    - hybrid-search-implementation (1473B)
    ... and 85 more

### 07-research-data — 23 skills

  Substantial skills (>5KB): 18
    - lbo-model (17005B)
    - embedding-strategies (15191B)
    - notion (14572B)
    - obsidian-bases (13513B)
    - weights-and-biases (12391B)
    - food-database-query (12085B)
    - rag-engineer (9955B)
    - ui-ux-designer (9757B)
    - azure-resource-manager-sql-dotnet (9704B)
    - azure-search-documents-dotnet (9692B)
    ... and 8 more
  Small skills (<=5KB): 5
    - vector-database-engineer (2627B)
    - cloudflare-workers-expert (3688B)
    - draw (4116B)
    - agentfolio (4434B)
    - base (4610B)

### 08-media-creative — 74 skills

  Substantial skills (>5KB): 52
    - agent-tool-builder (19075B)
    - xurl (15474B)
    - audiocraft-audio-generation (15383B)
    - baoyu-comic (14506B)
    - videodb (14135B)
    - instagram (13530B)
    - sendgrid-automation (13149B)
    - azure-ai-openai-dotnet (13103B)
    - segment-anything-model (13093B)
    - mailchimp-automation (12867B)
    ... and 42 more
  Small skills (<=5KB): 22
    - nanobanana-ppt-skills (1008B)
    - fal-generate (1010B)
    - fal-upscale (1030B)
    - fal-audio (1038B)
    - fal-image-edit (1074B)
    - media-content (1315B)
    - ddd-strategic-design (1587B)
    - muapi-media-generation (1692B)
    - apple-notes (2157B)
    - songsee (2336B)
    ... and 12 more

### 09-mlops-ai — 22 skills

  Substantial skills (>5KB): 18
    - hugging-face-vision-trainer (29758B)
    - chat-widget (26292B)
    - outlines (15756B)
    - llm-structured-output (15543B)
    - obliteratus (15364B)
    - conversation-memory (14359B)
    - context-fundamentals (12332B)
    - evaluating-llms-harness (12019B)
    - fine-tuning-with-trl (11996B)
    - intercom-automation (10083B)
    ... and 8 more
  Small skills (<=5KB): 4
    - unsloth (2298B)
    - huggingface-hub (3670B)
    - bdistill-knowledge-extraction (3704B)
    - axolotl (4909B)

### 10-platform-integrations — 66 skills

  Substantial skills (>5KB): 56
    - twilio-communications (45763B)
    - hermes-agent (33395B)
    - 3-statement-model (21671B)
    - skill-creator-ms (18387B)
    - one-drive-automation (13019B)
    - notion-template-business (12708B)
    - dropbox-automation (12696B)
    - pipedrive-automation (12606B)
    - azure-resource-manager-durabletask-dotnet (12478B)
    - monday-automation (12471B)
    ... and 46 more
  Small skills (<=5KB): 10
    - claude-win11-speckit-update-skill (910B)
    - busybox-on-windows (2384B)
    - imessage (2424B)
    - openhue (2711B)
    - stocks (2747B)
    - hig-components-search (3316B)
    - apple-reminders (3598B)
    - powershell-windows (3883B)
    - windows-shell-reliability (4030B)
    - bash-linux (4586B)

### 11-productivity-ops — 25 skills

  Substantial skills (>5KB): 15
    - customs-trade-compliance (28730B)
    - workflow-automation (27730B)
    - email-systems (18359B)
    - daily (14548B)
    - tmux (11208B)
    - delight (10025B)
    - tdd-workflows-tdd-cycle (9002B)
    - minimax-pdf (8552B)
    - makepad-animation (8153B)
    - himalaya (7146B)
    ... and 5 more
  Small skills (<=5KB): 10
    - fal-workflow (1018B)
    - kaggle-cli (1086B)
    - agent-manager-skill (1431B)
    - fp-pipe-ref (1889B)
    - fp-either-ref (2597B)
    - explain-like-socrates (4548B)
    - makepad-platform (4793B)
    - makepad-splash (4794B)
    - makepad-dsl (4818B)
    - makepad-basics (4960B)

### 99-review-purge-candidates — 425 skills

  Substantial skills (>5KB): 230
    - computer-use-agents (67326B)
    - andrej-karpathy (51175B)
    - heygen-video (37083B)
    - fp-data-transforms (36922B)
    - conversation-intelligence (35385B)
    - twilio-conversation-orchestrator (33442B)
    - ai-sdk (32926B)
    - frontend-app-builder (31802B)
    - hugging-face-jobs (31595B)
    - huggingface-jobs (31591B)
    ... and 220 more
  Small skills (<=5KB): 195
    - files (0B)
    - no-frontmatter (61B)
    - greet (86B)
    - missing-description (95B)
    - calendar (113B)
    - child-skill (129B)
    - valid-skill (153B)
    - Invalid_Name (155B)
    - bad--name (155B)
    - different-name (168B)
    ... and 185 more


================================================================================

## SECTION 4: PURGE CANDIDATES

Skills in 99-review-purge-candidates that are clearly:
- Test fixtures
- Invalid skill files
- Trash/cache artifacts
- Near-empty stubs

Total in 99-review-purge-candidates: 425

Clear purge candidates: 17

  - runtime-cache                                      [Cache/trash artifact]
  - Invalid_Name                                       [Invalid/test fixture]
  - missing-description                                [Invalid/test fixture]
  - no-frontmatter                                     [Invalid/test fixture]
  - unknown-field                                      [Invalid/test fixture]
  - alpha                                              [Near-empty stub]
  - bad--name                                          [Near-empty stub]
  - beta                                               [Near-empty stub]
  - child-skill                                        [Near-empty stub]
  - different-name                                     [Near-empty stub]
  - files                                              [Near-empty stub]
  - greet                                              [Near-empty stub]
  - minimal-plugin-skill                               [Near-empty stub]
  - minimal-skill                                      [Near-empty stub]
  - this-is-a-very-long-skill-name-that-exceeds-the-sixty-four-character-limit-set-by-the-standard [Near-empty stub]
  - valid-skill                                        [Near-empty stub]
  - calendar                                           [Test fixture (collision test)]

Skills in 99-review that might be real (review): 408

  - 10-andruia-skill-smith                             cat=99-review-purge-candidates     size=  2501
  - Zotero                                             cat=99-review-purge-candidates     size=  4992
  - agent-browser-verify                               cat=99-review-purge-candidates     size=  6535
  - agent-memory-systems                               cat=99-review-purge-candidates     size= 31178
  - agents-sdk                                         cat=99-review-purge-candidates     size=  5581
  - ai-analyzer                                        cat=99-review-purge-candidates     size=  4771
  - ai-gateway                                         cat=99-review-purge-candidates     size= 19002
  - ai-generation-persistence                          cat=99-review-purge-candidates     size=  7719
  - ai-sdk                                             cat=99-review-purge-candidates     size= 32926
  - alphafold-skill                                    cat=99-review-purge-candidates     size=  2536
  - andrej-karpathy                                    cat=99-review-purge-candidates     size= 51175
  - android-performance                                cat=99-review-purge-candidates     size= 13709
  - apify-lead-generation                              cat=99-review-purge-candidates     size=  4854
  - apify-ultimate-scraper                             cat=99-review-purge-candidates     size= 10054
  - appkit-interop                                     cat=99-review-purge-candidates     size=  2962
  - attack-path-analysis                               cat=99-review-purge-candidates     size= 16930
  - auth                                               cat=99-review-purge-candidates     size=  9339
  - autonomous-agents                                  cat=99-review-purge-candidates     size= 29829
  - avalonia-layout-zafiro                             cat=99-review-purge-candidates     size=  2743
  - awareness-stage-mapper                             cat=99-review-purge-candidates     size=  5965
  - bgee-skill                                         cat=99-review-purge-candidates     size=  1694
  - bindingdb-skill                                    cat=99-review-purge-candidates     size=  2431
  - biobankjapan-phewas-skill                          cat=99-review-purge-candidates     size=  2437
  - biorxiv-skill                                      cat=99-review-purge-candidates     size=  2515
  - biostudies-arrayexpress-skill                      cat=99-review-purge-candidates     size=  2346
  - bootstrap                                          cat=99-review-purge-candidates     size=  6981
  - box-content-api                                    cat=99-review-purge-candidates     size=  9319
  - build-chatgpt-app                                  cat=99-review-purge-candidates     size= 19644
  - build-run-debug                                    cat=99-review-purge-candidates     size=  8037
  - building-ai-agent-on-cloudflare                    cat=99-review-purge-candidates     size=  9787
  ... and 378 more