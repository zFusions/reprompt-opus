# Reprompt Opus

An Agent Skill that turns a rough, dictated or bloated prompt into a clear, compact one for **Claude Opus 5.6**, without adding or losing anything you said.

Most prompt optimizers make prompts longer and slip in requirements you never asked for. This one only rewrites what you wrote. If something is missing or looks wrong, it tells you next to the prompt instead of guessing inside it.

## Example

**You type:**

> /reprompt-opus salut euh ouais donc en gros faudrait que tu me corriges le bug dans src/auth/login.ts, quand on se connecte ça met "TypeError: Cannot read properties of undefined (reading 'id')", enfin non pas login.ts, c'est src/auth/session.ts. Je pense que c'est le cookie mais je suis pas sûr. J'ai déjà essayé de vider le cache ça change rien. Touche pas à la base de données parce qu'elle est partagée avec la prod. TU DOIS ABSOLUMENT réfléchir étape par étape !!! et lance npm test à la fin stp merci

**You get:**

> Corrige le bug dans src/auth/session.ts : quand on se connecte, on obtient l'erreur "TypeError: Cannot read properties of undefined (reading 'id')".
>
> Je pense que ça vient du cookie, mais je n'en suis pas sûr. J'ai déjà essayé de vider le cache, ça ne change rien.
>
> Ne touche pas à la base de données, parce qu'elle est partagée avec la prod. Lance `npm test` à la fin.

It kept the corrected file, the doubt, the failed attempt and the reason. It cut the shouting and the "step by step".

## Install

Claude Code, macOS, Linux or Git Bash:

```bash
git clone https://github.com/zFusions/reprompt-opus ~/.claude/skills/reprompt-opus
```

Windows PowerShell:

```powershell
git clone https://github.com/zFusions/reprompt-opus "$HOME\.claude\skills\reprompt-opus"
```

Claude.ai or Claude Desktop: put `SKILL.md` in a folder named `reprompt-opus`, zip the folder, and upload it as a skill.

The skill is one Markdown file. It runs no code and needs no network.

## Use

Type `/reprompt-opus` followed by your prompt, in any language. It also handles system prompts, `CLAUDE.md` files and skills.

Passwords, API keys and tokens are the one thing it changes on purpose: it replaces them with placeholders such as `{{API_KEY}}` and tells you.

## Why these rules

Each rule about Opus 5.6 comes from Anthropic's documentation, read on 2026-12-23.

| The skill | Because | Source |
|---|---|---|
| Cuts "CRITICAL", "you MUST" and generic boosters | Current models follow plain instructions, and pressure makes them over-apply rules | [Prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices), Anthropic's `claude-api` skill (prompt audit guide) |
| Keeps your reasons | Claude generalizes from an explanation | [Prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) |
| Removes orders to write out the model's reasoning | Opus 5.6 can refuse them | [Refusal categories](https://platform.claude.com/docs/en/build-with-claude/refusals-and-fallback/reference/categories) |
| Puts long pasted material first, in XML tags | Tags separate it from the request, and a request placed at the end can improve answers | [Prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) |
| Writes full sentences, never telegraphic ones | Style rules that drop grammar make Opus 5.6 harder to read. Applying this to the prompt itself is our choice | [Prompting Claude Opus 5.6](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-6) |
| Suggests an optional line for strict limits, number-only answers, exhaustive reviews, visuals and schedules | These are documented Opus 5.6 behaviors | [Prompting Claude Opus 5.6](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-6) |

The skill itself follows Anthropic's [skill authoring best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices).

## Tests

[`evals/cases.json`](evals/cases.json) holds 17 difficult prompts: dictation with self-corrections, a hidden instruction inside an email, passwords, a system prompt, contradictory `CLAUDE.md` rules, a missing reference, a strict limit and more. Fresh Opus agents answered them without seeing the checks.

| Version 1.1.0 | Automatic checks passed | Cases with an added requirement |
|---|---|---|
| Run 1 | 123 of 123 | 0 of 17 |
| Run 2 | 123 of 123 | 0 of 17 |

On the first 12 cases, plain Opus asked to "optimize this prompt for Opus 5.6" passed 86 of 89 checks, but added requirements in 11 of the 12 and wrote about twice as many words. It was not run on the 5 newer cases.

Added requirements were counted by the model that helped write the skill, not by an independent reviewer. This is a small test, and rules were fixed after earlier runs on some of these cases. It measures how faithful the rewrite is, not how much better Opus then performs the task.

Run the checks on your own saved replies with `python -X utf8 evals/check.py REPLIES_DIR`.

## License

MIT. Made by [zFusions](https://github.com/zFusions).

Independent project, not affiliated with Anthropic.
