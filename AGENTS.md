# Agent instructions

Follow [CONTRIBUTING.md](CONTRIBUTING.md). In addition:

- Leave unrelated changes in the working tree untouched.
- Keep changes minimal and consistent with neighboring code.
- Update `src/channels_extensions/.agents/skills/channels-extensions/SKILL.md` whenever a
  change affects how users integrate or use the library, including public APIs,
  configuration, and recommended usage.
- Run the focused test file first. Before finishing, run `hatch test --all` and every
  check in CONTRIBUTING.md, and report any failure instead of declaring the work done.
- Before committing, have the `code-reviewer` subagent (`.agents/agents/code-reviewer.md`)
  review the change, and fix or report what it finds.
- Release a new version following `.agents/skills/release/SKILL.md`.
- Prefix commit messages with the emoji for the type of change, e.g.
  `🐛 report the alias of a missing channel layer`:

  | Emoji | Type |
  |:--|:--|
  | ✨ | feat |
  | 🐛 | fix |
  | 📝 | docs |
  | 🎨 | style |
  | ♻️ | refactor |
  | ⚡ | perf |
  | ✅ | test |
  | 📦 | build |
  | 👷 | ci |
  | 🔧 | chore |
