# 4Brain V3 — Shared AI Memory & Personal Second Brain

[简体中文](README.md) · [English AI getting-started guide](AI-GETTING-STARTED.en.md)

**Build one knowledge base that you and your AI assistants can maintain together.**

AI conversations can be surprisingly valuable, yet the context, ideas and decisions often remain scattered across chats and providers. Switching models can mean introducing yourself again, restating project history and recreating collaboration rules. 4Brain aims to make those accumulated insights portable and durable.

Inspired by [Andrej Karpathy's LLM Wiki](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f), 4Brain adapts Markdown, Git versioning, knowledge linking and modular agent skills into a practical, user-owned second brain. It can also serve as a long-term knowledge and memory layer for multiple personal AI assistants.

## Two complementary knowledge domains

**Personal knowledge — help AI understand you.** Capture authorized personal thoughts, goals, learning progress, projects, decisions and lessons over time. When an authorized AI joins a project, it can consult the actual records and reuse the existing collaboration rules instead of starting from scratch. Personal records evolve; they are not a permanent personality profile.

**External knowledge — build a growing shared knowledge system.** Bring in authorized books, research papers, documentation, public information and other resources using 4Read. FAST extracts a traceable initial structure, DEEP examines selected passages, and SYNTHESIS links ideas across sources, including disagreements and open questions. The AI must read real available material, identify coverage, and distinguish author's claims, evidence, user views and its own analysis.

**Separate external information from personal thoughts.** For example, when you finish a book, its arguments, facts and source references belong in external knowledge (Wiki/02-外部); your own interpretations, agreement, disagreements and reflections belong in personal knowledge (Wiki/01-我); AI-generated reasoning is labeled separately as AI analysis (Wiki/03-AI). Topic pages can connect all three without mixing their authorship. Neither external claims nor AI-generated analysis should be attributed to you. Publicly available knowledge does not mean your own vault should be public.

The external domain also includes an initially blank [Tools & Skills Catalog](Wiki/02-外部/工具与Skill资源库/README.md) within the same default knowledge base. An assistant can retrieve verified tools, open-source projects, MCPs and skills by task, compare candidates, and maintain resource knowledge with authorization; catalog inclusion is not installation or permission to run code.

**You do not need to start from scratch.** On the first setup, you may provide authorized exports of past AI conversations, notes or documents you want to retain. The AI can use the [historical import workflow](Skills/fourbrain-import/SKILL.md) to process available records in batches, identify sources, deduplicate, classify and connect valuable knowledge in your private vault. It cannot automatically collect every account or imply it has read unavailable history.

**Knowledge can continually evolve, improve and connect.** New evidence may refine or overturn past conclusions; cross-domain links can generate better understanding while keeping source attributions and revision history.

These two domains connect through topic pages. The same knowledge and reusable rules can support many authorized AI assistants, independent of any single chat provider's built-in memory.

## How it works

- **Raw**: authorized source documents, excerpts or reliable source locations.
- **Wiki**: evolving knowledge, separated into personal knowledge, external knowledge, AI analysis and thematic synthesis.
- **INDEX**: shared navigation and retrieval entry point.
- **LOG**: meaningful, verified changes.
- **AGENTS**: common rules for retrieval, ingest, corrections, privacy and verification.
- **Skills**: modular workflows for daily maintenance, reasoning, dialogue, voice, reading, teaching and optional life management.

The optional [Luna Protocol V2.3.1](Skills/luna-protocol/SKILL.md) specifies general collaboration quality: truthfulness, independent judgment, accurate understanding, correction, continuity, and authorization boundaries. It is a general protocol text, without personal history or settings.

With user authorization, an AI can identify useful information during an ordinary conversation, retrieve related material, update knowledge pages, maintain links, preserve earlier interpretations, and verify the resulting files. A scheduled lint check may be configured where the host supports this capability and the owner authorizes it. This is a workflow, not a guarantee of autonomous background operation.

## Everyday usage

Speak naturally to a configured AI, for example:

- “Enable 4Brain” / “开启4Brain” — enable active maintenance within the authorized scope.
- “Disable 4Brain” / “关闭4Brain” — stop writes, retain read-only retrieval.
- “Save this to 4Brain” — a one-time authorized write.
- “Ingest this book using 4Read” — organize and connect external knowledge.
- “What did I decide before?” — retrieve actual prior decisions and sources.
- “Continue the previous project” — recover progress, constraints, failures and open tasks.

Set 4Brain as an AI's default knowledge source so relevant questions trigger retrieval without repeated reminders. Each assistant still needs an actual authorized connection and an entry instruction. No need to rebuild the knowledge or rules separately for each model.

## Getting started

1. Unzip the blank template. Read [AGENTS.md](AGENTS.md) and [INDEX.md](INDEX.md). The original filenames are preserved so that references and workflows remain consistent; the English guides explain their roles.
2. Use a **private storage location you choose and trust**: your own private cloud file space, private Git repository, or local folder. The storage and the AI must support authorized reading, writing and verification of the actual Markdown files. Git is useful for traceability, but not mandatory. Obsidian is an optional reader.
3. Tell your AI to follow the [English AI getting-started guide](AI-GETTING-STARTED.en.md). It should explain the author's instructions, help configure the same knowledge base, and verify access before claiming setup is complete.
4. Try a read and a one-time save using a fully fictional temporary test. Turn writing off again and verify read-only access. See [acceptance checklist](交付与验收.md).

No independently hosted server or vector database is required. Actual capability depends on the tools and permissions of the chosen AI client and storage.

## Privacy and sharing

The public distribution contains only blank templates and generic rules — no personal records, original chat messages, credentials or private Git history. Use a separate, independent private vault for real knowledge. Do not make a private vault public or reuse its history for a public template. Public source material does not automatically grant permission to reproduce it; retain only authorized excerpts, summaries or source references. Never store passwords, access tokens, verification codes or private keys in the vault.

4Brain is a knowledge and memory workflow, not a standalone model or a replacement for every personal-assistant feature. It cannot grant access to a tool or platform that does not support it. The public template does not claim that automatic ingestion, cross-client retrieval or scheduled tasks are already installed or verified for your environment.

## Share and discover

Search terms: second brain, shared AI memory, personal knowledge management, knowledge base, personal AI assistant, long-term memory, LLM Wiki, AI knowledge ingestion, agent skills, multi-agent shared context, Markdown, Obsidian.

See [publishing suggestions](发布建议.md) for suggested repository metadata and topics. References retain their original attribution and licenses; choose an appropriate license before public distribution.

If you find this idea useful, try it out, share feedback, or give the project a Star when it is published.
