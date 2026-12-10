# AI Engineering Skills Toolkit

This repository is a working toolkit for AI engineers. It provides a large collection of reusable agent skills, reference knowledge, scripts, templates, evaluations, and assets under [`.github/skills/`](.github/skills/). These skills help AI assistants complete specialized software, data, security, cloud, document, design, media, and engineering tasks consistently.

## What is included

### AI, agents, and data

- AI agent and application development
- Microsoft Foundry resources, agents, models, evaluation, deployment, and fine-tuning
- Azure Machine Learning, LLM APIs, prompt engineering, MCP servers, context management, and RAG-oriented knowledge bases
- Machine learning, data science, data engineering, ETL/ELT, streaming, distributed computing, and modern data platforms
- Structured decision making, evaluation matrices, and multi-perspective LLM analysis

### Software engineering

- Code generation and editing
- Frontend, React, Next.js, mobile, and web application development
- Web and application testing
- Browser automation and web interaction
- API, MCP, and integration development
- GitHub workflow, deployment, Vercel, and Supabase guidance
- Architecture, diagrams, graph-based code understanding, and technical documentation

### Security

- Application, API, web, and source-code security reviews
- OWASP Top 10 testing
- Penetration testing and exploit validation with Strix
- Vulnerability remediation and CI/CD security scanning

### Documents and office deliverables

- Word (`.docx`) document creation and editing
- Excel (`.xlsx`) workbooks and data analysis
- PowerPoint (`.pptx`) presentations
- PDF processing and interactive layered drawing comparisons
- Technical reports, proposals, memos, briefs, and internal communications

### Design, media, and content

- Frontend and visual design
- Brand guidelines and brand asset generation
- Canvas and algorithmic art
- Image and video generation
- Short-form video editing, scripts, subtitles, B-roll, sound effects, and publishing workflows
- Social media audits and content analysis
- Slack GIF creation

### Marketing

- Conversion research and optimization, landing pages, signup flows, popups, paywalls, and onboarding
- Copywriting, copy editing, cold email, SMS, email sequences, social content, and advertising creative
- SEO, AI search visibility, schema, site architecture, programmatic SEO, app store optimization, and link building
- Analytics, attribution, conversion tracking, A/B testing, pricing, offers, and revenue operations
- Product marketing, customer research, competitor profiling, launch planning, lead magnets, referrals, and community growth
- Marketing planning, growth loops, paid ads, public relations, events, influencer programs, and sales enablement

The 53 marketing skill packages included here come from the MIT-licensed [Marketing Skills](https://github.com/coreyhaines31/marketingskills) collection. Their instructions and supporting references are stored under [`.github/skills/`](.github/skills/), with provider CLIs and setup documentation under [`tools/`](tools/), packaging and synchronization scripts under [`scripts/`](scripts/), and regression tests under [`tests/`](tests/).

### ECC engineering workflows

- ECC developer-profile workflows for planning, TDD, verification, code review, debugging, memory, and context optimization
- Framework and language patterns for React, Vue, Angular, Django, FastAPI, Java, Go, Rust, Kotlin, Swift, PHP, .NET, and other stacks
- Database, API, MCP, browser QA, end-to-end testing, architecture, orchestration, and engineering quality workflows

This repository includes the 138-skill ECC `developer` profile rather than the complete 328-skill package. This keeps the catalog broad and practical while avoiding low-use domains, translated copies, harness mirrors, and the optional hook runtime.

### CAD and engineering drawing

- AutoCAD redraw and DWG workflows
- SolidWorks CAD work
- STEP CAD inspection
- STEP/STP DFM, DFA, and DFX review
- Drawing comparison, revision tracking, feature tolerance selection, and engineering deliverables

### Project and workflow support

- Research and documentation lookup
- Knowledge extraction and searchable knowledge-base creation
- Project planning and handoff automation
- Skill creation and evaluation
- Web artifact creation
- Decision briefs and executive-ready recommendations

### Global AI & Automation organization

The role-based playbooks for Dr. Muataz and the four engineering roles are in [`global-ai-automation-org`](.github/skills/global-ai-automation-org/README.md). They provide shared delivery guidance and role-specific capabilities, tool categories, operational boundaries, and evaluation prompts.

## Repository structure

- [`.github/skills/`](.github/skills/) - Installed skill packages, each commonly containing `SKILL.md`, scripts, references, templates, examples, tests, and assets.
- [`skills-lock.json`](skills-lock.json) - Records selected skill sources, source commits or references, skill paths, and computed package hashes.
- [`projects/`](projects/) - Independent imported source trees, kept separate from the skills toolkit:
  - [REA](projects/rea/README.md)
  - [freeCodeCamp](projects/freeCodeCamp/README.md)
  - [OpenClaw](projects/openclaw/README.md)
  - [Ollama](projects/ollama/README.md)
  - [New API](projects/new-api/README.md)
  - [System Design Primer](projects/system-design-primer/README.md)
  - [Xray-core](projects/Xray-core/README.md)
- [`tools/`](tools/), [`scripts/`](scripts/), and [`tests/`](tests/) - toolkit support utilities, packaging workflows, and regression tests.
- [`awesome/`](awesome/), [`build-your-own-x/`](build-your-own-x/), and [`public-apis/`](public-apis/) - Git submodules declared in [`.gitmodules`](.gitmodules).

Each skill has its own instructions and supporting material. Start with its `SKILL.md` to understand when to use it and which scripts or references it provides. Each imported project retains its own license, dependency manifests, and build instructions; these projects are not dependencies of the skills toolkit.

## How to use the toolkit

1. Identify the task category and the relevant skill directory.
2. Read that skill's `SKILL.md`.
3. Follow its prerequisites before running any included scripts.
4. Reuse its references and templates for consistent outputs.
5. Run the skill's tests or validation scripts when they are available.

## Maintenance

Skill packages can include executables, scripts, templates, dependencies, and third-party assets. Review the `SKILL.md`, license, and scripts in a skill before running it, especially when a task changes dependencies or accesses credentials, networks, or external services.
