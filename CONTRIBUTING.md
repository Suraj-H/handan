# Contributing

## Report a problem

Open an issue with the exact prompt, the agent and the model. A real failure is more useful than an idea for an improvement.

## Change a skill

1. Add your prompt to `evals/routing.json` if the wrong skill loaded, or to a case in `evals/` if the answer was bad.
2. Make the smallest edit that fixes it.
3. Raise `version` in `.claude-plugin/plugin.json`. Plugin users do not get your change without this.
4. Run the check:

   ```bash
   pip install -r requirements-dev.txt
   python3 scripts/check.py
   python3 -m unittest discover -s tests
   ```

## Add a skill

Open an issue first. A new skill must pass three tests:

- Someone has needed it more than once in real work.
- No skill here already does the job.
- You have three prompts that must load it.

Add one skill in each pull request:

1. Add `skills/<name>/` and a row in the README.
2. Add the three prompts to `evals/routing.json`. Give a prompt that is there with `null` the new skill name, if the new skill must load for it.
3. Add one hard, real task with checks in `evals/<name>/`. Write the checks before you run it.
4. Raise the middle number of the version, for example from 0.1.0 to 0.2.0.

## Rules for skill files

- Put every skill at `skills/<name>/SKILL.md`. Keep a draft in `drafts/<name>/` or on a branch, because installers copy what they find in `skills/`.
- Keep every file that a skill needs inside its own folder. Do not use symlinks.
- Use only these top-level keys: `name`, `description`, `license`, `compatibility`, `metadata`, `allowed-tools`.
- Put quotation marks around the description if it contains a colon and a space.
- Say in the description when to use the skill, and when to skip it.
- Write the text and the examples yourself. Do not copy text or examples from an article or a book.
