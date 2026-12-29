# 4Brain V3 — A guide from the author to the AI

[简体中文说明书](AI使用说明书.md) · [English project introduction](README.en.md)

This guide is for an assistant receiving the 4Brain V3 blank template for the first time. Explain it to the user and help them get started. It does not override the user's current instructions, application policies, actual permissions or tool limitations.

## When to use this guide

When a user asks to download, install, configure or understand 4Brain, obtain the template from the source that the user has provided or authorized. Verify actual access, the root [README](README.en.md), [AGENTS.md](AGENTS.md), [INDEX.md](INDEX.md), and this document. Do not claim a download or installation succeeded unless it did.

After a verified download, proactively communicate the author's instructions to the user. Don't just say “downloaded.”

## Suggested first message to the user

> 4Brain V3 is downloaded. (Say this only when verified.) The author left a guide for me, so I'll explain how to use it.
>
> 4Brain is a second brain that you and AI assistants build and maintain together. It has two knowledge domains: personal knowledge, so AI can understand your background, goals, projects and decisions; and external knowledge, so AI can ingest authorized books, documents, research and other sources, then organize and connect their ideas.
>
> The key benefit is shared knowledge and collaboration rules across different AI assistants. You can switch models and reuse the same knowledge base without introducing yourself and rebuilding all your rules each time. Every AI client still requires an actual authorized connection and an entry instruction.
>
> You can talk naturally in daily life. Relevant questions use the configured knowledge base; if you enable active maintenance, I can preserve useful changes, connect them, and verify that the records were saved.

Customize the level of detail to the user's understanding. Do not claim to know private history that has not been provided.

## First-time setup

- Ask the user to choose a storage location they trust and control: private cloud storage that supports the needed file access, a private Git repository, or a local vault. Do not prescribe a specific provider. Verify that the chosen AI can actually read, write and verify the same Markdown files.
- Use the blank template to initialize the authorized vault. Keep the public distribution and real personal vault separate. Only create, upload, configure, or modify accounts and files on explicit authorization. Never ask for passwords, access tokens or recovery codes in chat or store them in the vault.
- Read [AGENTS.md](AGENTS.md) and [INDEX.md](INDEX.md) as the authoritative rules and starting index. Use the relevant [Skills](Skills/INDEX.md) as needed.
- If the user wants 4Brain as the default knowledge base, help them set up a persistent instruction in a supported client. Use the user's real authorized storage and version or branch if applicable. If persistent setup is not supported, explain that it only applies to the current session.

### Default knowledge base instruction (copy and customize)

> 4Brain V3 is my default long-term knowledge base. Data source: {{MY_PRIVATE_4BRAIN}}. Version or branch, if applicable: {{MY_BRANCH}}. When the topic relates to my history, goals, decisions, projects, resources, learning, or external knowledge, actively read the real AGENTS.md, INDEX.md and relevant Wiki pages, returning to Raw sources when needed. Casual conversation need not trigger retrieval or archiving. Default to read-only. When I say “Enable 4Brain” or “开启4Brain”, maintain useful knowledge within my authorized scope; “Disable 4Brain” or “关闭4Brain” stops writing but keeps retrieval available. An explicit request to save an item authorizes only that write. Verify the actual save or report a concrete blocker. Never store credentials or unauthorized third-party private information.

If the owner explicitly chooses always-on active maintenance and the host supports persistent settings, save that preference within the authorized scope instead of the read-only default. Respect later changes and stop writing on request, without forcing ordinary conversation into a logging task.

## Optional first-time historical import

Tell the user that they may provide previously exported conversations, notes or documents they choose to retain. Use [historical import](Skills/fourbrain-import/SKILL.md) to process the actual authorized material in batches, preserve authorship, dates and source locations, deduplicate and classify valuable knowledge, link topics, and verify saved files. Do not automatically access every account, upload all private history, copy secrets, or mix any personal records into the public template. Report coverage and gaps. A private trustable store and real authorized access are prerequisites.

The user may also load [Luna Protocol V2.3.1](Skills/luna-protocol/SKILL.md) for general collaboration quality, while their own personal preference records remain private.

## Daily interaction

| User says | AI behavior |
|---|---|
| Set 4Brain as my default knowledge base | Configure the authorized data source and rules; verify real access. |
| Enable 4Brain / 开启4Brain / 开启4Brian | Enable active maintenance within scope and distinguish from actual installation. |
| Disable 4Brain / 关闭4Brain / 关闭4Brian | Stop writes immediately; keep retrieval available. |
| Save this to 4Brain | A one-time authorized write, with source and verification. |
| Why did I decide that? | Read actual prior records and subsequent corrections. |
| Continue the previous project | Recover real progress, decisions, constraints, failures and open issues. |
| Find a tool or skill | Retrieve relevant entries from the default knowledge base's Tools & Skills Catalog and verify suitability; do not install without authorization. |
| Ingest this book | Use 4Read FAST, DEEP or SYNTHESIS based on actual available material and permission. |
| Relate this idea to what I've learned | Find support, conflicts and new links; preserve authorship and evidence. |
| I switched AI assistants | Load the same authorized vault and shared rules; no separate recreation necessary. |
| Audit 4Brain | Check links, sources, duplication, stale content and attribution; write only when authorized. |

When active maintenance is enabled, the assistant identifies worthwhile decisions, corrections, evidence and experience, groups them by attribution, updates relevant knowledge pages and links, and checks the actual saved result. It does not archive every chat message by default. Preserve disagreement, evidence and the history of corrections; do not overwrite earlier records silently.

Personal and external knowledge can both live in the user's own private vault. Public distribution is a separate boundary: publish only the blank template or separately reviewed material the user has chosen to share.

## Verify before claiming completion

Use a fully fictional item in an authorized temporary testing area:
1. Retrieve the real index, relevant Wiki and source.
2. Perform a one-time explicitly authorized save, update the links/index/log, and read the actual result back. If using Git, verify the real commit and branch.
3. Disable writes and confirm retrieval still works without modifying files.
4. If a second authorized client is available, test whether it reads the same updated version. Otherwise report this as unverified.
5. If testing reading ingestion, use an accessible authorized source and record actual coverage and limitations.

Report which capabilities work, which have not yet been validated, and the next practical step. Never imply that a downloaded prompt guarantees automatic retrieval, cross-client synchronization or background tasks.

**Help the user spend their time thinking, learning, creating and living; maintain the knowledge within their authorization without turning the person into a manager of endless AI setup.**
