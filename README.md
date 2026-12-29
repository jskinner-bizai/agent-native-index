# Agent-native index

Open-source projects that an AI agent can use to do the work of 30 kinds of professional software, from CAD to bookkeeping. Each table shows the most-starred project per category. Refreshed every week.

**December 29, 2026:** 30 categories, 119 projects counted. The leader has under 1k stars in 10 categories, 1k to 10k in 10, and 10k or more in 10.

## How to read this

- **What counts:** a project an agent can use for that category's work as it comes, through an MCP server, an agent skill, or a command line made for agents.
- **What does not:** programming libraries that need a developer to write code first, products only their own built-in agent can use, and projects whose license limits who can use them or what for. Google's OR-Tools is the clearest library left out: it can build rosters and routes, but someone has to write the program.
- **Kind:** an *app* does the work itself. A *connector* drives another product you need as well. A *hosted client* needs an account with an online service. A *skill* is instructions and scripts your agent follows. A *library* is code that also ships an MCP server.
- **How projects get in:** a weekly GitHub search looks at the top 30 results per query, with at least 25 stars and a push in the last 120 days. Someone then reads the description, plus the README and license where needed. A project that is already in stays in if it later drops below 25 stars or goes quiet.
- **Limits:** stars measure attention, not quality or market share, and some are bought. Nothing here has been tested hands-on. Search misses things, and a bigger project may still be waiting in the [review queue](queue.json). Commercial products and code outside GitHub are not covered.

## Under 1k

The leading project has fewer than 1,000 stars.

| Category | People use | Most-starred project | Kind | Stars |
|---|---|---|---|---:|
| RFPs and proposals | Loopio, Responsive | none counted yet | | |
| Forecasting | Anaplan, Prophet | [D2I-Group/TSFLab](https://github.com/D2I-Group/TSFLab) | app | 75 |
| Compliance evidence | Vanta, Drata | [kriss-b/llm-iso27001](https://github.com/kriss-b/llm-iso27001) | skill | 78 |
| Shift rosters and routes | 7shifts, Deputy, Routific | [szeider/mcp-solver](https://github.com/szeider/mcp-solver) | app | 190 |
| Phone and voice agent testing | Cyara | [attenlabs/hotato](https://github.com/attenlabs/hotato) | app | 217 |
| Statistics and experiments | SPSS, Optimizely | [brycewang-stanford/StatsPAI](https://github.com/brycewang-stanford/StatsPAI) | library | 400 |
| Simulation | AnyLogic, Simio | [AirsupHQ/factory-skill](https://github.com/AirsupHQ/factory-skill) | skill | 433 |
| Print and packaging | InDesign | [Chenruishuo/posterly](https://github.com/Chenruishuo/posterly) | skill | 457 |
| Maps and GIS | ArcGIS, QGIS | [dekart-xyz/geosql](https://github.com/dekart-xyz/geosql) | skill, needs PostGIS, BigQuery, Snowflake or Wherobots | 694 |
| Taxes | TurboTax | [karanb192/itr-wala](https://github.com/karanb192/itr-wala) | skill | 904 |

## 1k to 10k

The leading project has 1,000 to 9,999 stars.

| Category | People use | Most-starred project | Kind | Stars |
|---|---|---|---|---:|
| Contracts and legal review | Ironclad, Lexis | [Open-Source-Legal/OpenContracts](https://github.com/Open-Source-Legal/OpenContracts) | app | 1,594 |
| Data pipelines | dbt, Fivetran | [slothflowlabs/duckle](https://github.com/slothflowlabs/duckle) | app | 1,638 |
| Construction estimating | Bluebeam, PlanSwift | [datadrivenconstruction/OpenConstructionERP](https://github.com/datadrivenconstruction/OpenConstructionERP) | app | 1,771 |
| Circuit boards and electronics | KiCad, Altium | [aklofas/kicad-happy](https://github.com/aklofas/kicad-happy) | skill, needs KiCad project files | 2,190 |
| Bookkeeping | QuickBooks, Xero | [bex-co/beancount-io](https://github.com/bex-co/beancount-io) | app | 2,452 |
| Project plans and Gantt | Microsoft Project, Smartsheet | [croffasia/itsaplan](https://github.com/croffasia/itsaplan) | app | 3,543 |
| Music and audio | Ableton, Logic, Audacity | [ahujasid/ableton-mcp](https://github.com/ahujasid/ableton-mcp) | connector, needs Ableton Live | 3,650 |
| Email | Gmail, Outlook | [taylorwilsdon/google\_workspace\_mcp](https://github.com/taylorwilsdon/google_workspace_mcp) | hosted client, needs a Google account | 3,711 |
| Genealogy | Ancestry | [DenisSergeevitch/ex-ussr-kinship-research](https://github.com/DenisSergeevitch/ex-ussr-kinship-research) | skill | 3,762 |
| CRM and sales | Salesforce, HubSpot | [macro-inc/macro](https://github.com/macro-inc/macro) | app, needs a Macro account for its hosted MCP server | 7,261 |

## 10k and up

The leading project has 10,000 stars or more.

| Category | People use | Most-starred project | Kind | Stars |
|---|---|---|---|---:|
| PDF editing and forms | Acrobat | [genspark-ai/genoffice](https://github.com/genspark-ai/genoffice) | app | 16,149 |
| Dashboards and BI | Tableau, Power BI | [Canner/WrenAI](https://github.com/Canner/WrenAI) | app, needs a database to query | 18,656 |
| Architecture and BIM | Revit, SketchUp | [pascalorg/editor](https://github.com/pascalorg/editor) | app | 27,064 |
| Office documents | Word, Excel, PowerPoint | [iOfficeAI/OfficeCLI](https://github.com/iOfficeAI/OfficeCLI) | app | 34,377 |
| 3D modeling and CAD | Blender, SolidWorks, AutoCAD | [ahujasid/mcp-for-blender](https://github.com/ahujasid/mcp-for-blender) | connector, needs Blender | 42,315 |
| Photo and image editing | Photoshop, Lightroom | [storytold/photocraft](https://github.com/storytold/photocraft) | app | 86,671 |
| UI and brand design | Figma | [nexu-io/open-design](https://github.com/nexu-io/open-design) | app | 113,947 |
| Diagrams | Visio, Lucidchart | [tt-a1i/archify](https://github.com/tt-a1i/archify) | skill | 115,205 |
| Video editing | Premiere, CapCut | [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes) | app | 115,990 |
| Browser control | Chrome | [browser-use/browser-use](https://github.com/browser-use/browser-use) | app | 124,625 |

## Every project counted

<details><summary><b>3D modeling and CAD</b> (8)</summary>

- [ahujasid/mcp-for-blender](https://github.com/ahujasid/mcp-for-blender), 42,315 stars. Connector, needs Blender. Agents use its MCP server. "Community plugin to control Blender 3D with any LLM of your choice. Not affiliated with the official Blender Foundation."
- [wrong-nebula/sculta](https://github.com/wrong-nebula/sculta), 41,574 stars. App. Agents use its MCP server, CLI and skill. "A 1.2 MB pure-Rust 3D modeling engine for AI agents, an independent alternative to headless Blender: B-rep modeling, CLI, and MCP server"
- [earthtojake/text-to-cad](https://github.com/earthtojake/text-to-cad), 29,534 stars. App. Agents use its CLI and agent plugin. "Design physical products with AI"
- [tangency-labs/solidcraft](https://github.com/tangency-labs/solidcraft), 23,463 stars. App. Agents use its MCP server. "SolidCraft: an open-source parametric 3D CAD application built in pure Rust. Desktop, web, and automation through MCP."
- [arjun988/blender-skills](https://github.com/arjun988/blender-skills), 10,187 stars. Skill, needs Blender. "94 specialist Blender skills for Cursor, Claude Code, Kiro &amp; Codex -&gt; MCP-powered production pipeline from blockout to engine export."
- [EL4CTEO/blender-skills](https://github.com/EL4CTEO/blender-skills), 8,122 stars. Skill, needs Blender. "Professional Blender 5.3 workflows as Agent Skills for Claude Code, Codex, Gemini CLI, Copilot and Cursor: modeling, UVs, PBR, baking, rigging, animation..."
- [Bndrwe/bob](https://github.com/Bndrwe/bob), 4,700 stars. App. Agents use its MCP server, CLI and skill. "A 3D modeling, lighting and rendering engine for AI agents. One small file, no dependencies."
- [wzyn20051216/solidworks-automation-skill](https://github.com/wzyn20051216/solidworks-automation-skill), 3,713 stars. Connector, needs SolidWorks or AutoCAD. Agents use its MCP server and skill. "Reliable AI Skill + MCP toolkit for agent-driven desktop CAD automation."

</details>

<details><summary><b>Architecture and BIM</b> (9)</summary>

- [pascalorg/editor](https://github.com/pascalorg/editor), 27,064 stars. App. Agents use its MCP server and CLI. "Open-source 3D architecture software for AECO, scan-to-BIM. Agent-friendly, browser-first, MCP, CLI."
- [IPedrax/BIMCraft](https://github.com/IPedrax/BIMCraft), 1,578 stars. App. Agents use its MCP server and CLI. "BIMCraft: building information modeling; an open-source, clean-room take on the Revit workflow in pure Rust, built to be driven by agents"
- [U-C4N/Autocad-MCP](https://github.com/U-C4N/Autocad-MCP), 752 stars. Connector, needs AutoCAD (or nothing extra for DXF files). Agents use its MCP server. "AutoCAD MCP server for AI agents (Claude, Cursor, any MCP client): 240+ tools to draw, edit and read DWG/DXF drawings. Live AutoCAD via COM, or headless with..."
- [datadrivenconstruction/DDC\_Skills\_for\_AI\_Agents\_in\_Construction](https://github.com/datadrivenconstruction/DDC_Skills_for_AI_Agents_in_Construction), 520 stars. Skill. "221 AI skills for construction: BIM analysis, cost estimation, scheduling, document control, and automation with Claude Code"
- [3dneweraai/3d-new-era-ai](https://github.com/3dneweraai/3d-new-era-ai), 445 stars. App. Agents use its MCP server. "Open-source home design and floor plan editor in Rust (a Sweet Home 3D alternative) with a built-in MCP server: your AI agent draws walls, furnishes rooms..."
- [mcp-servers-for-revit/mcp-server-for-revit-python](https://github.com/mcp-servers-for-revit/mcp-server-for-revit-python), 258 stars. Connector, needs Autodesk Revit. Agents use its MCP server.
- [bimwright/rvt-mcp](https://github.com/bimwright/rvt-mcp), 246 stars. Connector, needs Autodesk Revit. Agents use its MCP server. "Local .NET MCP gateway for Autodesk Revit 2022-2027 - query, edit BIM elements, views, schedules, families, and C\# scripting."
- [Sam-AEC/aec-model-bridge](https://github.com/Sam-AEC/aec-model-bridge), 161 stars. Connector, needs Autodesk Revit or Rhino. Agents use its MCP server. "Open-source MCP server and native Revit add-in for model inspection, QA checks, and controlled AI-assisted changes."
- [HorizunGroup/horizun-revit-mcp](https://github.com/HorizunGroup/horizun-revit-mcp), 153 stars. Connector, needs Autodesk Revit. Agents use its MCP server. "Revit MCP server for Revit 2023–2027. Lets Claude, ChatGPT, Codex or any MCP client read, model, document and audit a Revit project; every write is rehearsed..."

</details>

<details><summary><b>Bookkeeping</b> (4)</summary>

- [bex-co/beancount-io](https://github.com/bex-co/beancount-io), 2,452 stars. App. Agents use its CLI, skills and MCP server. "💰 Double-entry bookkeeping made easy — plain-text accounting for humans and AI agents. Polished iOS &amp; Android app built with React Native + Expo."
- [intuit/quickbooks-online-mcp-server](https://github.com/intuit/quickbooks-online-mcp-server), 484 stars. Hosted client, needs a QuickBooks Online account. Agents use its MCP server. "The QuickBooks MCP Server lets AI assistants access QuickBooks data via a standard interface. It uses the Model Context Protocol to expose QBO features as..."
- [dubbl-org/dubbl](https://github.com/dubbl-org/dubbl), 78 stars. App. Agents use its MCP server. "A full-featured, open-source alternative to Xero and QuickBooks. It is API-first, developer-friendly, and built for teams that want full control over their..."
- [giltotherescue/slashbooks](https://github.com/giltotherescue/slashbooks), 59 stars. App. Agents use its CLI and skills. "Open-source bookkeeping engine your AI agent runs. Local books, deterministic math, cash and opt-in accrual for single-company USD SaaS and services. Works in..."

</details>

<details><summary><b>Browser control</b> (6)</summary>

- [browser-use/browser-use](https://github.com/browser-use/browser-use), 124,625 stars. App. Agents use its CLI, skill and MCP server. "Stealth browser infrastructure for AI agents."
- [vercel-labs/agent-browser](https://github.com/vercel-labs/agent-browser), 57,018 stars. App. Agents use its CLI, skill and MCP server. "Browser automation CLI for AI agents"
- [microsoft/playwright-mcp](https://github.com/microsoft/playwright-mcp), 41,636 stars. App. Agents use its MCP server. "Playwright MCP server"
- [jackwener/OpenCLI](https://github.com/jackwener/OpenCLI), 33,926 stars. App, needs Chrome or Chromium. Agents use its CLI and skills. "Make Any Website your CLI &amp; automate your logged-in Chrome for AI agents (Claude Code, Cursor, MCP). 170+ built-in site adapters + general browser primitives."
- [citrolabs/ego-lite](https://github.com/citrolabs/ego-lite), 30,344 stars. Connector, needs the ego lite browser (free, closed source). Agents use its skill. "The fastest browser for AI agents to run browser automation, built for sharing your logged-in browser state with your AI agents, like Codex or Claude Code..."
- [browseros-ai/BrowserOS](https://github.com/browseros-ai/BrowserOS), 14,864 stars. App. Agents use its MCP server. "🌐 The browser built for your agents\!"

</details>

<details><summary><b>Circuit boards and electronics</b> (6)</summary>

- [aklofas/kicad-happy](https://github.com/aklofas/kicad-happy), 2,190 stars. Skill, needs KiCad project files. "KiCad design review for AI agents: schematics, PCB layouts, Gerbers, EMC, SPICE, parts sourcing and fab prep."
- [BackplaneWorks/Backplane](https://github.com/BackplaneWorks/Backplane), 1,816 stars. App. Agents use its skills and MCP tools. "Agentic hardware development with KiCad, written in Rust"
- [zhoushoujianwork/easyeda-agent](https://github.com/zhoushoujianwork/easyeda-agent), 1,730 stars. Connector, needs EasyEDA Pro. Agents use its CLI, skill and MCP server. "嘉立创 EDA 专业版（EasyEDA Pro）开源 AI 自动化：原理图、PCB 布局布线与工程检查，支持 CLI / Agent Skill / MCP。配套 EdaDesk Desktop 内测版可下载体验。Open-source AI schematic and PCB automation for..."
- [tangency-labs/pcbcraft](https://github.com/tangency-labs/pcbcraft), 430 stars. App. Agents use its MCP server and CLI. "Electronics design that feels like KiCad, built for people and agents to work on the same board"
- [oaslananka/kicad-mcp-pro](https://github.com/oaslananka/kicad-mcp-pro), 335 stars. Connector, needs KiCad. Agents use its MCP server. "MCP server for KiCad, connecting AI agents to schematic and PCB workflows, ERC/DRC validation, DFM checks, BOM analysis, and manufacturing preparation—with..."
- [daishuge/pcb-skill](https://github.com/daishuge/pcb-skill), 227 stars. Skill, needs EasyEDA Pro. "Agent skill for taking a hardware idea to a manufacturable PCB: concept, schematic, sourcing, layout, routing, verification, and a purchase staged to the..."

</details>

<details><summary><b>Compliance evidence</b> (2)</summary>

- [kriss-b/llm-iso27001](https://github.com/kriss-b/llm-iso27001), 78 stars. Skill. "ISO 27001 (+ 42001 + NIS2 + EN 18286) ISMS framework designed to be operated by LLM Agents"
- [better-isms/grcskills](https://github.com/better-isms/grcskills), 68 stars. Skill. "Open GRC skills for AI agents. By ISMS Copilot."

</details>

<details><summary><b>Construction estimating</b> (4)</summary>

- [datadrivenconstruction/OpenConstructionERP](https://github.com/datadrivenconstruction/OpenConstructionERP), 1,771 stars. App. Agents use its MCP server. "Open-source construction ERP - BOQ, PDF/CAD/BIM takeoff, AI cost matching, 293 guided cases. 120,000+ priced positions, 45 languages, 277 modules, cost data..."
- [Kentucky-ai/opentakeoff](https://github.com/Kentucky-ai/opentakeoff), 1,235 stars. App. Agents use its MCP server. "Free, open-source construction takeoff, estimating and bidding that runs on your computer. Add AI models from the Kentucky AI marketplace that read your..."
- [braedonsaunders/bidwright](https://github.com/braedonsaunders/bidwright), 96 stars. App. Agents use its MCP server. "AI-native construction estimating platform for intake, takeoff, pricing, scheduling, knowledge, and quotes."
- [constructelligence-lab/construction-agent-skills](https://github.com/constructelligence-lab/construction-agent-skills), 63 stars. Skill. "46 installable agent skills for construction: estimating, architecture, rendering, engineering, scheduling, site, safety, commercial and BD. Claude Code..."

</details>

<details><summary><b>Contracts and legal review</b> (3)</summary>

- [Open-Source-Legal/OpenContracts](https://github.com/Open-Source-Legal/OpenContracts), 1,594 stars. App. Agents use its MCP server. "The open-source document backend for legal AI: ingestion, annotation, permissions, citation graph and agents behind GraphQL, REST and MCP. Part of the Open..."
- [evolsb/claude-legal-skill](https://github.com/evolsb/claude-legal-skill), 550 stars. Skill. "AI-powered contract review skill with CUAD risk detection, market benchmarks, and lawyer-ready redlines. Works with Claude Code, Codex, Cursor, and 26+ tools."
- [JSv4/Docxodus](https://github.com/JSv4/Docxodus), 136 stars. Library. Agents use its MCP server and CLI. "The open-source Word engine: render, edit, diff and redline .docx with native tracked changes, in .NET, the browser, Python or MCP. Part of the Open Source..."

</details>

<details><summary><b>CRM and sales</b> (3)</summary>

- [macro-inc/macro](https://github.com/macro-inc/macro), 7,261 stars. App, needs a Macro account for its hosted MCP server. Agents use its MCP server. "Macro is a unified workspace for teams: email, chat, docs, tasks, agents, calls, and CRM — \@-linked together with shared AI memory."
- [relaticle/relaticle](https://github.com/relaticle/relaticle), 1,989 stars. App. Agents use its MCP server. "Open-source CRM your AI agents can read and update: companies, people, opportunities, tasks and notes. REST API, self-hosted or cloud."
- [pdovhomilja/nextcrm-app](https://github.com/pdovhomilja/nextcrm-app), 764 stars. App. Agents use its MCP server. "The open-source, AI-native CRM you can self-host. CRM, projects, invoicing, documents, email and an MCP server for AI agents. Next.js + PostgreSQL."

</details>

<details><summary><b>Dashboards and BI</b> (5)</summary>

- [Canner/WrenAI](https://github.com/Canner/WrenAI), 18,656 stars. App, needs a database to query. Agents use its CLI, skill and MCP server. "GenBI (Generative BI) for AI agents, an open-source, governed text-to-SQL through an open context layer that turns natural-language questions into trusted..."
- [getnao/nao](https://github.com/getnao/nao), 2,095 stars. App, needs a database to query. Agents use its skills, CLI and MCP server. "👾 nao is the \#1 open source agentic BI. (1) Create context with nao-core cli, (2) deploy nao chat interface for everyone"
- [data-goblin/power-bi-agentic-development](https://github.com/data-goblin/power-bi-agentic-development), 1,146 stars. Skill, needs Microsoft Power BI. "Power BI AI skills and Power BI agents for Claude Code and GitHub Copilot: a plugin marketplace of Power BI skills, subagents, and hooks for semantic models..."
- [tableau/tableau-mcp](https://github.com/tableau/tableau-mcp), 393 stars. Hosted client, needs Tableau Cloud or Server. Agents use its MCP server. "Tableau's official MCP Server. Helping agents see and understand data."
- [mprove-io/mprove](https://github.com/mprove-io/mprove), 340 stars. App, needs a database to query. Agents use its MCP server. "Open Source Agentic Business Intelligence with Malloy Semantic Layer :tada:"

</details>

<details><summary><b>Data pipelines</b> (4)</summary>

- [slothflowlabs/duckle](https://github.com/slothflowlabs/duckle), 1,638 stars. App. Agents use its MCP server and CLI. "Open-source ETL/ELT on DuckDB for every environment: build data pipelines on a visual canvas, in Python or in SQL, then run them self-hosted on your servers..."
- [AltimateAI/altimate-code](https://github.com/AltimateAI/altimate-code), 830 stars. App. Agents use its CLI and agent plugins. "Open-source agentic data engineering harness for dbt, SQL, and cloud warehouses. 100+ tools, 10 warehouses, AI-powered."
- [dbt-labs/dbt-agent-skills](https://github.com/dbt-labs/dbt-agent-skills), 801 stars. Skill, needs dbt. "A curated collection of Agent Skills for working with dbt, to help AI agents understand and execute dbt workflows more effectively."
- [astronomer/agents](https://github.com/astronomer/agents), 473 stars. Connector, needs Apache Airflow. Agents use its MCP server, CLI and skills. "AI agent tooling for data engineering workflows."

</details>

<details><summary><b>Diagrams</b> (6)</summary>

- [tt-a1i/archify](https://github.com/tt-a1i/archify), 115,205 stars. Skill. "Turn any idea, plan, or codebase into an interactive diagram or one-page answer: 10 diagram types, Architecture Diagnosis, Story video and PR walkthroughs. An..."
- [cathrynlavery/diagram-design](https://github.com/cathrynlavery/diagram-design), 84,636 stars. Skill. "Editorial diagram design for Claude Code, Codex, GitHub Copilot, Cursor, Factory Droid, Qoder, and Pi. 54 diagram types. Self-contained HTML + SVG. No shadows..."
- [nicobailon/visual-explainer](https://github.com/nicobailon/visual-explainer), 11,977 stars. Skill. Agents use its skill and MCP server. "Agent skill that generates rich HTML pages or slide decks for diagrams, diff reviews, plan audits, data tables, and project recaps"
- [markdown-viewer/skills](https://github.com/markdown-viewer/skills), 3,444 stars. Skill. "Opinionated skills for AI coding agents to create stunning diagrams and visualizations directly in Markdown. These skills extend agent capabilities across..."
- [caru-ini/stack-diagram](https://github.com/caru-ini/stack-diagram), 3,409 stars. Skill. "Agent skill: describe your stack in a sentence, get an architecture diagram with official logos"
- [yctimlin/mcp\_excalidraw](https://github.com/yctimlin/mcp_excalidraw), 2,788 stars. App. Agents use its MCP server, CLI and skill. "MCP server and Claude Code skill for Excalidraw — programmatic canvas toolkit to create, edit, and export diagrams via AI agents with real-time canvas sync."

</details>

<details><summary><b>Email</b> (2)</summary>

- [taylorwilsdon/google\_workspace\_mcp](https://github.com/taylorwilsdon/google_workspace_mcp), 3,711 stars. Hosted client, needs a Google account. Agents use its MCP server and CLI. "Control Gmail, Google Calendar, Docs, Sheets, Slides, Chat, Forms, Tasks, Search &amp; Drive with AI - Comprehensive Google Workspace MCP Server &amp; CLI Tool"
- [Wh1isper/mcp-email-server](https://github.com/Wh1isper/mcp-email-server), 468 stars. Connector, needs an IMAP mailbox. Agents use its MCP server. "Local multi-account email MCP server (IMAP/SMTP) for Claude Desktop, Claude Code, Codex, Cursor &amp; OpenClaw — connect Gmail, iCloud, Fastmail, Proton Mail..."

</details>

<details><summary><b>Forecasting</b> (2)</summary>

- [D2I-Group/TSFLab](https://github.com/D2I-Group/TSFLab), 75 stars. App. Agents use its skills and CLI. "Agent-first time-series forecasting platform: 190+ reproduced models, fair benchmarks, rolling real-time tracks, and a public leaderboard."
- [skforecast/skforecast-ai](https://github.com/skforecast/skforecast-ai), 52 stars. Library. Agents use its MCP server and plugin. "Python time series forecasting assistant built on skforecast: deterministic decisions, the script that ran, an optional LLM that explains them, and an MCP..."

</details>

<details><summary><b>Genealogy</b> (3)</summary>

- [DenisSergeevitch/ex-ussr-kinship-research](https://github.com/DenisSergeevitch/ex-ussr-kinship-research), 3,762 stars. Skill. "Evidence-first genealogy skill for AI agents (Codex, Claude Code): church books, civil, military, deportation and repression records across the former USSR..."
- [ItIsCuthNotCup/genealogy-agent-skills](https://github.com/ItIsCuthNotCup/genealogy-agent-skills), 148 stars. Skill. Agents use its skills and CLIs. "Apache-2.0 AI agent skills &amp; stdlib CLIs for deep primary-source genealogy (US 1950 Census/PHMC OCR, Southern Italian State Archives, Ulster-Scots/PRONI..."
- [Scormave/gramps-web-mcp](https://github.com/Scormave/gramps-web-mcp), 38 stars. Connector, needs Gramps Web. Agents use its MCP server. "MCP server for Gramps Web. Gives AI agents structured, tool-based access to family trees through the Model Context Protocol. Built with .NET 10."

</details>

<details><summary><b>Maps and GIS</b> (2)</summary>

- [dekart-xyz/geosql](https://github.com/dekart-xyz/geosql), 694 stars. Skill, needs PostGIS, BigQuery, Snowflake or Wherobots. "A Claude/Codex skill for geospatial data"
- [nkarasiak/qgis-mcp](https://github.com/nkarasiak/qgis-mcp), 533 stars. Connector, needs QGIS. Agents use its MCP server. "Connect QGIS to AI agent through the Model Context Protocol (MCP)"

</details>

<details><summary><b>Music and audio</b> (6)</summary>

- [ahujasid/ableton-mcp](https://github.com/ahujasid/ableton-mcp), 3,650 stars. Connector, needs Ableton Live. Agents use its MCP server. "Control Ableton Live with any LLM: create tracks, arrange clips &amp; compose music via MCP"
- [owoevan-dev/music-skill](https://github.com/owoevan-dev/music-skill), 528 stars. Skill. "An Agent Skill that writes original instrumental music as editable notes, then performs, mixes and masters it on free sampled instruments (CC0 or free for any..."
- [miskibin/synkopa](https://github.com/miskibin/synkopa), 430 stars. App. Agents use its CLI and MCP server. "open-source DAW with an FL Studio workflow. Patterns, Channel Rack, piano roll, vocal tuning, and a CLI that AI agents can drive."
- [bmz404/ReelCue](https://github.com/bmz404/ReelCue), 291 stars. Skill. "Video scoring for AI agents. Compare nine music previews, choose a style, and create an original frame-locked score with dialogue, sound effects and editable..."
- [bschoepke/ableton-live-mcp](https://github.com/bschoepke/ableton-live-mcp), 243 stars. Connector, needs Ableton Live. Agents use its MCP server. "General-purpose MCP bridge for Ableton Live"
- [8cheh/dsh-medit](https://github.com/8cheh/dsh-medit), 192 stars. Connector, needs DeepSeek Harness and medit-mcp. Agents use its MCP server. "medit AI music editor (DAW) as a DSH plugin: left-sidebar panel, 95 MCP tools for the agent, and an OpenAI-compatible shim so the editor assistant uses the..."

</details>

<details><summary><b>Office documents</b> (5)</summary>

- [iOfficeAI/OfficeCLI](https://github.com/iOfficeAI/OfficeCLI), 34,377 stars. App. Agents use its CLI, skill and MCP server. "OfficeCLI is the first and best Office suite purpose-built for AI agents to read, edit, and automate Word, Excel, and PowerPoint files. Free, open-source..."
- [genspark-ai/genoffice](https://github.com/genspark-ai/genoffice), 16,149 stars. App. Agents use its CLI, skill and MCP server. "Free, open-source AI Office suite: Docs, Sheets, Slides, PDF, Markdown and HTML editors with a built-in AI agent, plus a \`genoffice\` CLI and agent skill so..."
- [tw93/Kami](https://github.com/tw93/Kami), 13,013 stars. Skill. Agents use its skill and MCP server. "👩‍🚒 Good content deserves good paper. Layout rules and templates that let AI agents export PDF, PNG and editable PowerPoint."
- [ningzimu/codex-ppt-skill](https://github.com/ningzimu/codex-ppt-skill), 8,741 stars. Skill, needs an image model (built into Codex). "GPT-Image-2 PPT Generator Skill for Creating Image-Based PowerPoint Presentations in Codex and Other Skill-Compatible Agents"
- [icip-cas/PPTAgent](https://github.com/icip-cas/PPTAgent), 5,352 stars. Skill. "An Agentic Framework for Reflective PowerPoint Generation"

</details>

<details><summary><b>PDF editing and forms</b> (2)</summary>

- [genspark-ai/genoffice](https://github.com/genspark-ai/genoffice), 16,149 stars. App. Agents use its CLI, skill and MCP server. "Free, open-source AI Office suite: Docs, Sheets, Slides, PDF, Markdown and HTML editors with a built-in AI agent, plus a \`genoffice\` CLI and agent skill so..."
- [nfsarch33/pdf-mcp-server](https://github.com/nfsarch33/pdf-mcp-server), 16 stars. App. Agents use its MCP server and CLI. "Local-first CLI + MCP server for everything PDF: form fill, OCR, redaction, signatures, table extraction, and LLM-backed document understanding."

</details>

<details><summary><b>Phone and voice agent testing</b> (2)</summary>

- [attenlabs/hotato](https://github.com/attenlabs/hotato), 217 stars. App. Agents use its MCP server, CLI and skills. "Test voice agents offline. hotato finds talk-overs and missed interruptions in two-channel call recordings, suggests the setting to change, pins each one as a..."
- [egma-ai/egma](https://github.com/egma-ai/egma), 145 stars. App. Agents use its CLI and skills. "the first open-source platform for simulation testing, monitoring and self-improving voice agents"

</details>

<details><summary><b>Photo and image editing</b> (6)</summary>

- [storytold/photocraft](https://github.com/storytold/photocraft), 86,671 stars. App. Agents use its MCP server and CLI. "PhotoCraft: An open-source photo editor written from scratch in pure Rust"
- [alisaitteke/photoshop-mcp](https://github.com/alisaitteke/photoshop-mcp), 1,268 stars. Connector, needs Adobe Photoshop. Agents use its MCP server. "MCP for Adobe Photoshop. 118 tools. Control from Cursor, Claude or custom LLMs."
- [loonghao/photoshop-python-api-mcp-server](https://github.com/loonghao/photoshop-python-api-mcp-server), 369 stars. Connector, needs Adobe Photoshop on Windows. Agents use its MCP server. "A Model Context Protocol (MCP) server that interfaces with Adobe Photoshop's Python API. Enables LLMs to execute image editing operations, automate workflows..."
- [zachshallbetter/adobe-mcp](https://github.com/zachshallbetter/adobe-mcp), 72 stars. Connector, needs the Adobe app you want to control. Agents use its MCP servers. "Local MCP servers for Adobe InDesign, Illustrator, Photoshop, After Effects and Premiere Pro: 1,198 tools for AI assistants. Part of Creative MCP."
- [Tanvir-Chowdhury/LucentEdit](https://github.com/Tanvir-Chowdhury/LucentEdit), 67 stars. App. Agents use its MCP server. "Free, lightweight, open-source Photoshop + Illustrator alternative with a built-in MCP server for AI agents"
- [enhengX/krita-relay](https://github.com/enhengX/krita-relay), 58 stars. Connector, needs Krita. Agents use its CLI and skill. "Krita plugin and CLI for AI-powered image editing and automation. Let Codex, Claude Code and other AI agents inspect the canvas, edit layers and export images..."

</details>

<details><summary><b>Print and packaging</b> (4)</summary>

- [Chenruishuo/posterly](https://github.com/Chenruishuo/posterly), 457 stars. Skill. "Build academic conference posters as a single HTML/CSS file, rendered to print-ready PDF via headless Chromium. A coding-agent skill."
- [OpenRaiser/PaperFit](https://github.com/OpenRaiser/PaperFit), 333 stars. Skill, needs LaTeX. "📄 \[Skill\] Vision-in-the-loop LaTeX typesetting agent — auto-compile, render, diagnose, and fix paper layouts"
- [lucdesign/indesign-mcp-server](https://github.com/lucdesign/indesign-mcp-server), 78 stars. Connector, needs Adobe InDesign. Agents use its MCP server. "A comprehensive MCP server for Adobe InDesign automation with 35+ professional tools"
- [nutriandrea/adobe-indesign-mcp](https://github.com/nutriandrea/adobe-indesign-mcp), 76 stars. Connector, needs Adobe InDesign. Agents use its MCP server. "MCP server for Adobe InDesign — 194 tools across 33 handlers, with UXP plugin, macOS JXA and Windows COM bridges"

</details>

<details><summary><b>Project plans and Gantt</b> (4)</summary>

- [croffasia/itsaplan](https://github.com/croffasia/itsaplan), 3,543 stars. App. Agents use its MCP server. "⭐️⭐️⭐️ Open-source, self-hosted alternative to Linear and Plane. Project management and issue tracking where teams and AI agents work side by side to plan and..."
- [sherwinvishesh/clara](https://github.com/sherwinvishesh/clara), 1,594 stars. App. Agents use its MCP server. "Project management for software teams that work with coding agents. The board is Markdown in your repo; people use a CLI and a web board, agents use MCP."
- [dotpm/obsidian-pm](https://github.com/dotpm/obsidian-pm), 808 stars. App, needs Obsidian. Agents use its MCP server and CLI. "Project management inside Obsidian. Table, Gantt and Kanban over plain Markdown notes, with a local API for agents and scripts."
- [taskade/mcp](https://github.com/taskade/mcp), 177 stars. Hosted client, needs a Taskade account. Agents use its MCP server and skills. "Official Taskade MCP server and agent plugin for task management and project management. Hosted remote MCP server, OAuth sign-in, every plan. Connect Claude..."

</details>

<details><summary><b>RFPs and proposals</b> (0)</summary>

Nothing counted yet.

</details>

<details><summary><b>Shift rosters and routes</b> (2)</summary>

- [szeider/mcp-solver](https://github.com/szeider/mcp-solver), 190 stars. App. Agents use its MCP server. "Model Context Protocol (MCP) server for constraint optimization and solving""
- [Jacck/mcp-ortools](https://github.com/Jacck/mcp-ortools), 22 stars. App. Agents use its MCP server. "Model Context Protocol (MCP) server implementation using Google OR-Tools for constraint solving"

Not counted here: [google/or-tools](https://github.com/google/or-tools), the best known open-source library for rosters and routes, with far more stars than anything above. A developer has to write code with it first, so it does not meet the rule. mcp-ortools is counted because it puts OR-Tools behind an MCP server.

</details>

<details><summary><b>Simulation</b> (3)</summary>

- [AirsupHQ/factory-skill](https://github.com/AirsupHQ/factory-skill), 433 stars. Skill. "Describe a factory in one line. Claude builds it as a live 3D simulation you can run. Open source agent skill: real discrete event simulation, tilt-shift..."
- [yusong652/itasca-mcp](https://github.com/yusong652/itasca-mcp), 258 stars. Connector, needs an ITASCA engine such as PFC or FLAC. Agents use its MCP server. "MCP server connecting AI agents to ITASCA engines (PFC, FLAC, 3DEC, MPoint, MassFlow) — run geotechnical &amp; geomechanics simulations through natural conversation"
- [omnilink-tech/omnisim](https://github.com/omnilink-tech/omnisim), 201 stars. App. Agents use its MCP server. "An open-source robotics workshop for agents: simulate complete robots on high-fidelity physics, build digital twins, make the parts on CNC, laser and..."

</details>

<details><summary><b>Statistics and experiments</b> (1)</summary>

- [brycewang-stanford/StatsPAI](https://github.com/brycewang-stanford/StatsPAI), 400 stars. Library. Agents use its MCP server and plugin. "Agent-native Python toolkit for causal inference and econometrics. People and AI agents share one API and an MCP server; study protocols make an agent's run..."

</details>

<details><summary><b>Taxes</b> (3)</summary>

- [karanb192/itr-wala](https://github.com/karanb192/itr-wala), 904 stars. Skill. "File your Indian income tax return (ITR) from your terminal. Deterministic tax engine, both regimes, AY 2026-27. Claude Code / Codex / Gemini skill."
- [UpstageAI/korean-tax-calc-mcp](https://github.com/UpstageAI/korean-tax-calc-mcp), 107 stars. App. Agents use its MCP server. "Korean tax calculator MCP server: corporate, income and VAT tax, non-resident withholding, foreign worker flat tax, expat cost recharge, foreign subsidiary..."
- [kentaroajisaka/tax-law-mcp](https://github.com/kentaroajisaka/tax-law-mcp), 99 stars. Connector, needs the Japanese e-Gov and tax agency websites (free). Agents use its MCP server. "MCP server for Japanese tax law — e-Gov API &amp; NTA 通達 (administrative circulars)"

</details>

<details><summary><b>UI and brand design</b> (7)</summary>

- [nexu-io/open-design](https://github.com/nexu-io/open-design), 113,947 stars. App. Agents use its skills, CLI and MCP server. "The 1st Collaborative AI Design Agent Workspace. Local-first and open source. Create motion, prototypes, websites, apps, dashboards, presentations, images, and..."
- [Nutlope/hallmark](https://github.com/Nutlope/hallmark), 73,533 stars. Skill. "Anti-AI-slop design skill for Claude Code, Cursor, and Codex."
- [alchaincyf/huashu-design](https://github.com/alchaincyf/huashu-design), 33,000 stars. Skill. "Huashu Design 3.4 · 在 agent 里打一句话，拿回能交付的设计：网页 / App 原型 / App Store 宣传图 / 小红书图文 / 可编辑 PPTX / 动画 / 信息图 · 六个候选挑三个方向 · 92 种带样张的风格库 · 该是图的地方放真图 · HTML-native design..."
- [GLips/Figma-Context-MCP](https://github.com/GLips/Figma-Context-MCP), 16,511 stars. Hosted client, needs a Figma account. Agents use its MCP server. "MCP server to provide Figma layout information to AI coding agents like Cursor"
- [kaankiziltug/logo-design-skill](https://github.com/kaankiziltug/logo-design-skill), 10,259 stars. Skill. "A comprehensive logo-design skill for Claude, Gemini CLI, Codex and other AI agents: principles, process, SVG craft, testing tools and a 1,400+ logo reference..."
- [dickwu/apple-design-skill](https://github.com/dickwu/apple-design-skill), 10,177 stars. Skill. "Cross-platform UI/UX design reviewer based on Apple HIG. Works with Flutter, Tauri, Electron, React Native. Compatible with Claude Code, Cursor, Codex."
- [southleft/figma-console-mcp](https://github.com/southleft/figma-console-mcp), 3,742 stars. Hosted client, needs a Figma account. Agents use its MCP server. "Your design system as an API. Connect AI to Figma for extraction, creation, and debugging."

</details>

<details><summary><b>Video editing</b> (6)</summary>

- [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes), 115,990 stars. App. Agents use its CLI and skills. "Open-source AI video editor: edit your footage, create and remake any video with Claude Code, Codex or HyperFrames Studio app. Write HTML, render MP4. By..."
- [OpenMontageInc/OpenMontage](https://github.com/OpenMontageInc/OpenMontage), 91,786 stars. App. Agents use its skills. "Create and edit videos with AI agents. OpenMontage is an open-source video production system that turns plain-language prompts into complete videos, from..."
- [browser-use/video-use](https://github.com/browser-use/video-use), 32,868 stars. Skill, needs an ElevenLabs API key. "Edit videos with coding agents"
- [nexu-io/openmotion](https://github.com/nexu-io/openmotion), 21,349 stars. App. Agents use its MCP server and skill. "The open-source Claude Motion &amp; CapCut alternative. Turn a reference video into editable motion graphics with your brand kit. Export MP4s for YouTube, YouTube..."
- [kajisho5/ffmpeg-skill](https://github.com/kajisho5/ffmpeg-skill), 19,072 stars. Skill, needs FFmpeg. Agents use its skill and MCP server. "Video editing for AI agents: say what should change, one call makes it with FFmpeg on your machine and checks the file. Captions, vertical, pauses out..."
- [0xsline/OpenChatCut](https://github.com/0xsline/OpenChatCut), 3,884 stars. App. Agents use its MCP server and skills. "Open-source, local-first conversational AI video editor with a professional multi-track timeline, Agent Skills, MCP integration, and Remotion rendering."

</details>

## Source available, not counted

These fit a category, but the license on the part you would run limits who can use it or what for, or its source is not published. They are not in the tables or the totals.

- [palmier-io/palmier-pro](https://github.com/palmier-io/palmier-pro), 14,944 stars (Video editing). Releases after v0.7.6 are proprietary and their source is not published; the older source is GPL-3.0 ([license](https://github.com/palmier-io/palmier-pro/blob/HEAD/BINARY_LICENSE.md)).
- [Agents365-ai/drawio-skill](https://github.com/Agents365-ai/drawio-skill), 11,534 stars (Diagrams). MIT text with one named company and its products shut out, so it is not open to everyone ([license](https://github.com/Agents365-ai/drawio-skill/blob/HEAD/LICENSE)).
- [TNT-Likely/BeeCount](https://github.com/TNT-Likely/BeeCount), 3,184 stars (Bookkeeping). Commercial use needs a paid license ([license](https://github.com/TNT-Likely/BeeCount/blob/HEAD/LICENSE_EN)).
- [microsoft/powerbi-modeling-mcp](https://github.com/microsoft/powerbi-modeling-mcp), 1,353 stars (Dashboards and BI). The repository holds documentation; the server itself comes under a Microsoft EULA with no source ([license](https://github.com/microsoft/powerbi-modeling-mcp/blob/HEAD/EULA.txt)).
- [openaccountants/openaccountants](https://github.com/openaccountants/openaccountants), 580 stars (Taxes). The code is AGPL-3.0, but the tax skills need a paid license for larger companies and for use inside products ([license](https://github.com/openaccountants/openaccountants/blob/HEAD/LICENSING.md)).
- [Kinprove/genealogy-research-recipes](https://github.com/Kinprove/genealogy-research-recipes), 56 stars (Genealogy). Functional Source License: no competing commercial use until each version turns MIT ([license](https://github.com/Kinprove/genealogy-research-recipes/blob/HEAD/LICENSE)).
- [imgly/codesign](https://github.com/imgly/codesign), 51 stars (Photo and image editing). The plugin files are MIT, but the design engine they start is proprietary, free to use locally ([license](https://github.com/imgly/codesign/blob/HEAD/README.md#licensing)).

## Who runs this

Jordan Skinner. I also make [feasibly](https://github.com/jskinner-bizai/feasibly), a planning solver that agents can call for rosters and routes, so I have an interest in how "Shift rosters and routes" looks. Leaving out OR-Tools makes that category look smaller than it would under a looser rule. feasibly is not listed today. It will be listed only if it meets the same rule as everything else, and it will be marked as mine.

## Use the data

Each file in `data/` is one snapshot, named by the UTC time it was taken. A run always adds a new file and never changes an old one. The `trigger` field says whether it was the Monday schedule or a manual run. Weekly growth only compares two scheduled snapshots about seven days apart, so it appears once there are two.

If a project cannot be fetched, its last known row is carried forward with a `stale_since` date, and the date is shown next to its stars.

The two oldest files came before these rules. Neither came from the Monday schedule and they are less than nine hours apart, so they are not compared. They were named by date only and were later renamed to the time they were committed. The second one was also overwritten once, seven minutes after it was first saved. The earlier version is in the git history at commit `613379f`.

`queue.json` lists what needs a look: new finds, and counted projects whose license, description, name or archived state changed since they were reviewed. The `why` field says which.

## Add or fix something

Open a pull request against `reviewed.json`. Decisions are per category, so a project turned down in one can still count in another.

- To add a project, put its name under the category in `yes` and its details under `projects`: `kind`, `via` (how an agent uses it), `needs` if it depends on another product, `license_class` (`open`, `restricted` or `unknown`) and `license_reason`. Only `open` ones count. Copy `id` from its queue entry, and `license` and `about` into `seen`.
- To clear a "changed" entry from the queue, check the project again and update `seen`.
- To turn one down, put it under the category in `no` with a short reason.
- For a new category, add it to `categories.json`.

The page rebuilds itself, and a new project shows its stars after the next snapshot. Anyone, or any agent, can work through the queue. To run it yourself: `python -m unittest`, `python collect.py`, `python render.py`.

Code and data: Apache-2.0.
