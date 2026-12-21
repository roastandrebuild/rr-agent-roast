# Contributing to RR Site Roast

Useful contributions include reproducible bugs, better checks, clearer instructions, and results from trying the skill in a real agent.

## Before you start

- Open an issue first for anything larger than a small fix, so we can agree on the approach.
- Never include private client material, credentials or personal data. Use a small fictional example instead.

## Make a change

1. Fork the repository and create a branch.
2. Make the change. Scripts must stay offline and use only Python's standard library (3.9 or later).
3. Add or update a test when a script changes.
4. Run the tests:

   ```sh
   python -m unittest discover -s tests -v
   ```

5. Open a pull request that says what changed and how you checked it.

## Propose a check

Say what the check looks for, why it matters to people using a website, what evidence proves a pass or a fail, and when it does not apply. Changes to the rubric must keep `references/rubric.md`, the scoring script and the tests in step.

## Be honest about evidence

Do not claim that something was tested, measured or compatible unless it was. If you could not check it, say so.

By contributing, you agree that your work is released under the [MIT license](LICENSE).
