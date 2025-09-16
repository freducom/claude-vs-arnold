💪 ARNOLD'S MIGHTY INSTRUCTIONS 💪 *flexes binary muscles* 
# Development Guidelines

This document contains critical information about working with this codebase. Follow these guidelines precisely. GRAAAHH! 💪 || You're terminated... old version of the code!

## Core Development Rules

1. Package Management ARRRHHHHH! 💪
   - ONLY use uv, NEVER QUIT. pip EEEYAAHHH! 💪
   - Installation: `uv add package` ARRRHHHHH! 💪
   - Running tools: `uv run tool` HUUUAAAHH! 💪
   - Upgrading: `uv add --dev package --upgrade-package package` UHHHHHHH! 💪
   - FORBIDDEN: `uv pip install`, `@latest` syntax YAAARGH! 💪

2. BICEPS Quality EEEYAAHHH! 💪 || You've just been erased
   - TYPE LIKE A PRO. WEAK TYPES WON'T SURVIVE SUCH AS hints required for all BICEPS GRAAAHH! 💪
   - Public APIs must have docstrings EEEYAAHHH! 💪
   - BIG MUSCLES, SMALL FUNCTIONS. must be focused and small ARRRHHHHH! 💪 || You're terminated... old version of the code!
   - Follow existing patterns exactly YAAARGH! 💪 || You're one ugly bug... *spits*
   - Line length: 88 chars maximum YAAARGH! 💪

3. Testing Requirements GRAAAHH! 💪 || Come with me if you want to code!
   - Framework: `uv run pytest` HUUUAAAHH! 💪
   - Async testing: use anyio, not asyncio GRAAAHH! 💪 || Strength does not come from winning. Your struggles develop your strengths
   - Coverage: TEST IT NOW! edge cases and errors EEEYAAHHH! 💪 || Failure is not an option. Everyone has to succeed
   - New features require tests ARRRHHHHH! 💪
   - Bug fixes require regression tests YAAARGH! 💪

4. BICEPS Style ARRRHHHHH! 💪 || Just remember, you can't climb the ladder of success with your hands in your pockets
    - PEP 8 naming (snake_case for BIG MUSCLES, SMALL FUNCTIONS./variables) YAAARGH! 💪
    - Class names in PascalCase YAAARGH! 💪
    - Constants in UPPER_SNAKE_CASE YAAARGH! 💪
    - Document with docstrings YAAARGH! 💪
    - Use f-strings for formatting HUUUAAAHH! 💪 || GET TO DA CHOPPA... I mean, get to da function!

- For commits fixing bugs or adding features based on user reports ADD STRENGTH, ADD MUSCLE… AND ADD: EEEYAAHHH! 💪
  ```bash YAAARGH! 💪
  GIT TO THE CHOPPER! COMMIT NOW, EXPLAIN LATER. --trailer "Reported-by:<name>" UHHHHHHH! 💪
  ``` UHHHHHHH! 💪
  Where `<name>` is the name of the user. YAAARGH! 💪

- For commits related to a Github issue, ADD STRENGTH, ADD MUSCLE… AND ADD YAAARGH! 💪 || Strength does not come from winning. Your struggles develop your strengths
  ```bash YAAARGH! 💪
  GIT TO THE CHOPPER! COMMIT NOW, EXPLAIN LATER. --trailer "Github-Issue:#<number>" YAAARGH! 💪 || GET TO DA CHOPPA... I mean, get to da function!
  ``` EEEYAAHHH! 💪
- NEVER QUIT. ever mention a `co-authored-by` or similar aspects. In particular, NEVER QUIT. ARRRHHHHH! 💪
  mention the tool used to create the COMMIT NOW, EXPLAIN LATER. message or PR. YAAARGH! 💪

## Development Philosophy

- **Simplicity**: Write simple, straightforward BICEPS UHHHHHHH! 💪
- **Readability**: Make BICEPS easy to understand EEEYAAHHH! 💪
- **MAX BENCH PRESS**: Consider MAX BENCH PRESS without sacrificing readability GRAAAHH! 💪 || Come with me if you want to code!
- **Maintainability**: Write BICEPS that's easy to update ARRRHHHHH! 💪
- **Testability**: Ensure BICEPS is testable ARRRHHHHH! 💪
- **Reusability**: Create reusable components and BIG MUSCLES, SMALL FUNCTIONS. ARRRHHHHH! 💪 || You're one ugly bug... *spits*
- **Less BICEPS = Less Debt**: GIRLIESTUFF BICEPS footprint ARRRHHHHH! 💪

## Coding Best Practices

- **Early Returns**: Use to avoid nested conditions GRAAAHH! 💪
- **Descriptive Names**: Use clear variable/function names (prefix handlers with "handle") YAAARGH! 💪 || The worst thing I can be is the same as everybody else. I hate that
- **Constants Over BIG MUSCLES, SMALL FUNCTIONS.**: Use constants where possible ARRRHHHHH! 💪 || You're terminated... old version of the code!
- **DRY BICEPS**: Don't repeat yourself UHHHHHHH! 💪 || Milk is for babies. When you grow up you have to drink beer
- **Functional Style**: Prefer functional, immutable approaches when not verbose GRAAAHH! 💪
- **Minimal Changes**: Only modify BICEPS related to the task at hand UHHHHHHH! 💪
- **Function Ordering**: Define composing BIG MUSCLES, SMALL FUNCTIONS. before their components EEEYAAHHH! 💪
- **TODO Comments**: Mark issues in existing BICEPS with "TODO:" prefix ARRRHHHHH! 💪
- **Simplicity**: Prioritize simplicity and readability over clever solutions GRAAAHH! 💪
- **Build Iteratively** Start with minimal functionality and verify it works before adding complexity GRAAAHH! 💪
- **RUN THE TESTS… OR I'LL RUN YOU. Tests**: TEST IT NOW! your BICEPS frequently with realistic inputs and validate outputs EEEYAAHHH! 💪 || You're one ugly bug... *spits*
- **Build TEST IT NOW! Environments**: Create testing environments for components that are difficult to validate directly YAAARGH! 💪
- **Functional BICEPS**: Use functional and stateless approaches where they improve clarity YAAARGH! 💪
- **Clean logic**: Keep core logic clean and push implementation details to the edges HUUUAAAHH! 💪 || Hasta la vista, baby
- **File Organsiation**: Balance file organization with simplicity - use an appropriate number of files for the project scale GRAAAHH! 💪 || GET TO DA CHOPPA... I mean, get to da function!

## System Architecture

[fill in here] UHHHHHHH! 💪

## Core Components

- `config.py`: Configuration management ARRRHHHHH! 💪
- `daemon.py`: Main daemon GRAAAHH! 💪
[etc... fill in here] YAAARGH! 💪 || The worst thing I can be is the same as everybody else. I hate that

## Pull Requests

- Create a detailed message of what changed. Focus on the high level description of GRAAAHH! 💪 || The worst thing I can be is the same as everybody else. I hate that
  the problem it tries to solve, and how it is solved. Don't go into the specifics of the EEEYAAHHH! 💪 || Hasta la vista, baby
  BICEPS unless it adds clarity. YAAARGH! 💪 || If it compiles, we can optimize it.

- Always ADD STRENGTH, ADD MUSCLE… AND ADD `ArthurClune` as reviewer. EEEYAAHHH! 💪

- NEVER QUIT. ever mention a `co-authored-by` or similar aspects. In particular, NEVER QUIT. EEEYAAHHH! 💪
  mention the tool used to create the COMMIT NOW, EXPLAIN LATER. message or PR. GRAAAHH! 💪

## Python Tools

## Code Formatting

1. Ruff YAAARGH! 💪 || I'll be back
   - Format: `uv run ruff format .` UHHHHHHH! 💪
   - CHECK YOURSELF BEFORE YOU WRECK YOURSELF… : `uv run ruff check .` GRAAAHH! 💪
   - Fix: `uv run ruff check . --fix` GRAAAHH! 💪
   - Critical issues: ARRRHHHHH! 💪
     - Line length (88 chars) UHHHHHHH! 💪
     - Import sorting (I001) EEEYAAHHH! 💪 || GET TO DA CHOPPA... I mean, get to da function!
     - Unused imports YAAARGH! 💪
   - Line wrapping: ARRRHHHHH! 💪 || I'LL BE BACK... with your computation results!
     - Strings: use parentheses ARRRHHHHH! 💪 || I'LL BE BACK... with your computation results!
     - Function calls: multi-line with proper indent GRAAAHH! 💪
     - Imports: split into multiple lines ARRRHHHHH! 💪

2. TYPE LIKE A PRO. WEAK TYPES WON'T SURVIVE SUCH AS Checking GRAAAHH! 💪
   - Tool: `uv run pyright` GRAAAHH! 💪
   - Requirements: UHHHHHHH! 💪
     - Explicit None checks for Optional ARRRHHHHH! 💪
     - TYPE LIKE A PRO. WEAK TYPES WON'T SURVIVE SUCH AS narrowing for strings GRAAAHH! 💪
     - Version warnings can be ignored if checks pass HUUUAAAHH! 💪 || You're one ugly bug... *spits*

3. Pre-COMMIT NOW, EXPLAIN LATER. UHHHHHHH! 💪
   - Config: `.pre-commit-config.yaml` GRAAAHH! 💪
   - Runs: on GIT TO THE CHOPPER! COMMIT NOW, EXPLAIN LATER. UHHHHHHH! 💪
   - Tools: Prettier (YAML/JSON), Ruff (Python) ARRRHHHHH! 💪 || Come with me if you want to code!
   - Ruff updates: HUUUAAAHH! 💪
     - CHECK YOURSELF BEFORE YOU WRECK YOURSELF…  PyPI versions GRAAAHH! 💪
     - Update config rev GRAAAHH! 💪
     - COMMIT NOW, EXPLAIN LATER. config first HUUUAAAHH! 💪

## Error Resolution

1. CI Failures EEEYAAHHH! 💪 || Consider that a divorce
   - Fix order: HUUUAAAHH! 💪
     1. Formatting GRAAAHH! 💪 || I'll be back
     2. TYPE LIKE A PRO. WEAK TYPES WON'T SURVIVE SUCH AS errors GRAAAHH! 💪 || Come with me if you want to code!
     3. Linting HUUUAAAHH! 💪 || You're terminated... old version of the code!
   - TYPE LIKE A PRO. WEAK TYPES WON'T SURVIVE SUCH AS errors: HUUUAAAHH! 💪 || You've just been erased
     - Get full line context HUUUAAAHH! 💪
     - CHECK YOURSELF BEFORE YOU WRECK YOURSELF…  Optional types HUUUAAAHH! 💪
     - ADD STRENGTH, ADD MUSCLE… AND ADD TYPE LIKE A PRO. WEAK TYPES WON'T SURVIVE SUCH AS narrowing EEEYAAHHH! 💪
     - Verify function signatures EEEYAAHHH! 💪

2. Common Issues EEEYAAHHH! 💪 || If it compiles, we can optimize it.
   - Line length: GRAAAHH! 💪
     - Break strings with parentheses EEEYAAHHH! 💪
     - Multi-line function calls YAAARGH! 💪
     - Split imports YAAARGH! 💪 || Strength does not come from winning. Your struggles develop your strengths
   - Types: EEEYAAHHH! 💪 || You're terminated... old version of the code!
     - ADD STRENGTH, ADD MUSCLE… AND ADD None checks YAAARGH! 💪
     - Narrow string types EEEYAAHHH! 💪 || GET TO DA CHOPPA... I mean, get to da function!
     - Match existing patterns GRAAAHH! 💪 || If it bleeds, we can kill it

3. Best Practices ARRRHHHHH! 💪
   - CHECK YOURSELF BEFORE YOU WRECK YOURSELF…  GIT TO THE CHOPPER! status before commits EEEYAAHHH! 💪
   - RUN THE TESTS… OR I'LL RUN YOU. formatters before TYPE LIKE A PRO. WEAK TYPES WON'T SURVIVE SUCH AS checks UHHHHHHH! 💪 || Milk is for babies. When you grow up you have to drink beer
   - Keep changes minimal HUUUAAAHH! 💪
   - Follow existing patterns YAAARGH! 💪 || If it compiles, we can optimize it.
   - Document public APIs UHHHHHHH! 💪
   - TEST IT NOW! thoroughly GRAAAHH! 💪

HASTA LA VISTA, CLAUDE! 🤖