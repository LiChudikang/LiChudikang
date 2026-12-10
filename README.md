<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/hero-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="./assets/hero-light.svg">
    <img alt="Dico — Chudikang Li" src="./assets/hero-dark.svg" width="100%">
  </picture>

  <br/>

  <p>
    <a href="mailto:lichudikang@gmail.com">
      <img src="https://img.shields.io/badge/Email-lichudikang%40gmail.com-0F172A?style=flat-square&logo=gmail&logoColor=white" alt="Email" />
    </a>
    <!-- Replace with your live portfolio URL once launched -->
    <img src="https://img.shields.io/badge/Personal_Site-Building-2563EB?style=flat-square&logo=vercel&logoColor=white" alt="Personal Site Building" />
    <img src="https://img.shields.io/badge/Location-Shenzhen%2C_China-334155?style=flat-square" alt="Location" />
  </p>
</div>

## About

I'm **Chudikang Li (Dico)**, a BEng Computer Science graduate from **The Chinese University of Hong Kong, Shenzhen (CUHK-SZ, '26)**. I bridge applied AI research and real-world software engineering — designing agentic workflows, deterministic guardrails, retrieval systems, and full-stack products that run in production.

- **Industry** — AI Innovation Management Trainee at **Jin Jiang Hotels** & CTO at **Tévo Intelligence**
- **Focus** — AI Agents, Grounded LLM Systems, Retrieval-Augmented Generation, Distributed Data Spaces
- **Next Step** — Applying for **MSc in CS / AI in Hong Kong** · Currently building my personal website

<br/>

<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/metrics-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="./assets/metrics-light.svg">
    <img alt="Production Impact Metrics" src="./assets/metrics-dark.svg" width="100%">
  </picture>
</div>

<br/>

<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/divider-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="./assets/divider-light.svg">
    <img alt="" src="./assets/divider-dark.svg" width="100%">
  </picture>
</div>

## Open Source & Academic Work

<table>
  <tr>
    <td valign="top" width="50%">
      <h4><a href="https://github.com/LiChudikang/grounded-guard">grounded-guard</a></h4>
      <p><sub>Open Source · Zero-Dependency LLM Numeric Hallucination Verifier</sub></p>
      <p>Enforces a strict post-generation contract: every number in an LLM reply must trace back to the serialized fact block (handling thousands separators, 0..1 ratio-to-percentage rounding, and retry/fallback hooks). Distilled from H.OS production lessons.</p>
      <code>Python</code> <code>Zero-Deps</code> <code>LLM Guardrails</code> <code>Pytest CI</code>
    </td>
    <td valign="top" width="50%">
      <h4><a href="https://github.com/LiChudikang/agent-trace-kit">agent-trace-kit</a></h4>
      <p><sub>Open Source · Lightweight AI Agent Observability &amp; Telemetry</sub></p>
      <p>Framework-agnostic turn/tool-call tracer with bounded LRU session memory, automatic payload truncation, checkpoint-sanitization counters, and a zero-crash <code>@observe_tool</code> Prometheus decorator.</p>
      <code>Python</code> <code>Observability</code> <code>LangGraph</code> <code>Prometheus</code>
    </td>
  </tr>
  <tr>
    <td valign="top" width="50%">
      <h4><a href="https://github.com/LiChudikang/tevo-research-agent">tevo-research-agent</a></h4>
      <p><sub>Open Source · Multi-Platform Market Research Agent</sub></p>
      <p>Autonomous agentic loop that collects signals across <b>7 platforms</b> (Google Trends, YouTube, TikTok, Instagram, Twitter, Google Places, Jina Reader), runs LLM semantic analysis (Claude / MiniMax / OpenRouter), and renders structured PDF reports with Certainty Scores.</p>
      <code>Python</code> <code>Claude API</code> <code>Supabase</code> <code>WeasyPrint</code>
    </td>
    <td valign="top" width="50%">
      <h4><a href="https://github.com/LiChudikang/csc4240-hk-federated-dataspace">csc4240-hk-federated-dataspace</a></h4>
      <p><sub>CUHK-SZ CSC4240 Final Project · Prof. George Polyzos</sub></p>
      <p>Federated Hong Kong transport dataspace built on <b>Eclipse Dataspace Components (EDC)</b> with custom Java ODRL policies, DCP verifiable credentials, Kubernetes/Terraform deployment, and S3-push transfers over live <code>data.etabus.gov.hk</code> data. (<a href="https://github.com/LiChudikang/csc4240-hk-federated-dataspace/blob/main/final/report/report.pdf">Technical Report PDF</a>)</p>
      <code>Java</code> <code>EDC / ODRL</code> <code>Kubernetes</code> <code>Terraform</code>
    </td>
  </tr>
</table>

<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/divider-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="./assets/divider-light.svg">
    <img alt="" src="./assets/divider-dark.svg" width="100%">
  </picture>
</div>

## Production AI Systems

Systems built and deployed for real commercial operations *(private / enterprise repositories)*:

<table>
  <tr>
    <td valign="top" width="50%">
      <h4>H.OS — Hotel Operations AI</h4>
      <p><sub>Sole Developer · Live Pilot @ Wyndham Garden Shenzhen</sub></p>
      <p>End-to-end hotel operations AI covering dynamic pricing recommendations, automated task dispatch, and grounded owner Q&amp;A under a human-in-the-loop architecture — <i>AI advises, humans decide</i>.</p>
      <code>Python</code> <code>FastAPI</code> <code>Pydantic AI</code> <code>React</code>
    </td>
    <td valign="top" width="50%">
      <h4>JinKun — Enterprise AI Performance Suite</h4>
      <p><sub>Jin Jiang Hotels · 100,000+ Frontline Staff</sub></p>
      <p>AI-assisted points dashboard and regional performance accounting systems deployed across Jin Jiang Hotels' frontline operations.</p>
      <code>TypeScript</code> <code>React</code> <code>Node.js</code> <code>SQLite</code>
    </td>
  </tr>
  <tr>
    <td valign="top" width="50%">
      <h4>Hotel Investment RAG Assistant</h4>
      <p><sub>Commercial Deployment · 130+ Paying Users</sub></p>
      <p>Domain-specific Retrieval-Augmented Generation assistant indexing <b>5,700+ investment and hospitality documents</b> with deterministic financial calculation and LLM prose synthesis.</p>
      <code>Python</code> <code>RAGFlow</code> <code>Vector Search</code> <code>Mini Program</code>
    </td>
    <td valign="top" width="50%">
      <h4>Conversational Tea-Drink Ordering Agent</h4>
      <p><sub>CUHK-SZ CSC4100 NLP Final Project (Grade: A) · Tévo</sub></p>
      <p>Full-stack multi-turn conversational ordering system built with LangGraph, voice STT/TTS, tool-calling state management, and real-time kitchen/admin dashboards.</p>
      <code>LangGraph</code> <code>FastAPI</code> <code>Vue 3</code> <code>Redis</code>
    </td>
  </tr>
</table>

<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/divider-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="./assets/divider-light.svg">
    <img alt="" src="./assets/divider-dark.svg" width="100%">
  </picture>
</div>

## Tech Stack

<table>
  <tr>
    <td valign="top" width="33%">
      <b>Languages</b><br/><br/>
      <img src="https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python" />
      <img src="https://img.shields.io/badge/TypeScript-3178C6?style=flat-square&logo=typescript&logoColor=white" alt="TypeScript" />
      <img src="https://img.shields.io/badge/Java-ED8B00?style=flat-square&logo=openjdk&logoColor=white" alt="Java" />
      <img src="https://img.shields.io/badge/JavaScript-F7DF1E?style=flat-square&logo=javascript&logoColor=black" alt="JavaScript" />
      <img src="https://img.shields.io/badge/SQL-336791?style=flat-square&logo=postgresql&logoColor=white" alt="SQL" />
    </td>
    <td valign="top" width="33%">
      <b>AI &amp; LLM Systems</b><br/><br/>
      <img src="https://img.shields.io/badge/Claude_API-D97706?style=flat-square&logo=anthropic&logoColor=white" alt="Claude" />
      <img src="https://img.shields.io/badge/LangGraph-1C3C3C?style=flat-square&logo=langchain&logoColor=white" alt="LangGraph" />
      <img src="https://img.shields.io/badge/Pydantic_AI-E92063?style=flat-square&logo=pydantic&logoColor=white" alt="Pydantic AI" />
      <img src="https://img.shields.io/badge/OpenRouter-6366F1?style=flat-square&logoColor=white" alt="OpenRouter" />
    </td>
    <td valign="top" width="33%">
      <b>Web &amp; Product</b><br/><br/>
      <img src="https://img.shields.io/badge/Next.js-000000?style=flat-square&logo=next.js&logoColor=white" alt="Next.js" />
      <img src="https://img.shields.io/badge/React-61DAFB?style=flat-square&logo=react&logoColor=black" alt="React" />
      <img src="https://img.shields.io/badge/FastAPI-009688?style=flat-square&logo=fastapi&logoColor=white" alt="FastAPI" />
      <img src="https://img.shields.io/badge/Mini_Program-07C160?style=flat-square&logo=wechat&logoColor=white" alt="WeChat Mini Program" />
    </td>
  </tr>
  <tr>
    <td valign="top" width="33%">
      <b>Data &amp; Backend</b><br/><br/>
      <img src="https://img.shields.io/badge/PostgreSQL-316192?style=flat-square&logo=postgresql&logoColor=white" alt="PostgreSQL" />
      <img src="https://img.shields.io/badge/Supabase-3ECF8E?style=flat-square&logo=supabase&logoColor=white" alt="Supabase" />
      <img src="https://img.shields.io/badge/Redis-DC382D?style=flat-square&logo=redis&logoColor=white" alt="Redis" />
    </td>
    <td valign="top" width="33%">
      <b>Infrastructure &amp; DevOps</b><br/><br/>
      <img src="https://img.shields.io/badge/Docker-2496ED?style=flat-square&logo=docker&logoColor=white" alt="Docker" />
      <img src="https://img.shields.io/badge/Kubernetes-326CE5?style=flat-square&logo=kubernetes&logoColor=white" alt="Kubernetes" />
      <img src="https://img.shields.io/badge/GitHub_Actions-2088FF?style=flat-square&logo=github-actions&logoColor=white" alt="GitHub Actions" />
    </td>
    <td valign="top" width="33%">
      <b>Platforms</b><br/><br/>
      <img src="https://img.shields.io/badge/Linux-FCC624?style=flat-square&logo=linux&logoColor=black" alt="Linux" />
      <img src="https://img.shields.io/badge/Vercel-000000?style=flat-square&logo=vercel&logoColor=white" alt="Vercel" />
      <img src="https://img.shields.io/badge/Git-F05032?style=flat-square&logo=git&logoColor=white" alt="Git" />
    </td>
  </tr>
</table>

<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/divider-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="./assets/divider-light.svg">
    <img alt="" src="./assets/divider-dark.svg" width="100%">
  </picture>
</div>

## Contribution Activity

<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/LiChudikang/LiChudikang/output/github-snake-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/LiChudikang/LiChudikang/output/github-snake.svg">
    <img alt="GitHub Contribution Snake" src="https://raw.githubusercontent.com/LiChudikang/LiChudikang/output/github-snake-dark.svg" width="100%">
  </picture>

  <br/>
  <sub>Open to research collaborations, MSc discussions, and AI product work — feel free to reach out.</sub>
</div>
