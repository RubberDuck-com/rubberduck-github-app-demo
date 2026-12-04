# RubberDuck GitHub App demo

Sample repo showing the RubberDuck GitHub App in action.

See how RubberDuck reviews a pull request, traces a change across a codebase, and checks a fix. The examples use a small Python delivery calculator. You can read the PRs and bot replies on GitHub without installing anything.

| Example pull request | What to look for |
| --- | --- |
| [1. Review a checkout refactor](https://github.com/RubberDuck-com/rubberduck-github-app-demo/pulls?q=is%3Apr+head%3Ademo%2Freview-rush-checkout) | Start here. The existing tests are green. Read the automatic review to see whether RubberDuck spotted a change in what rush customers pay. |
| [2. Trace an express fee change](https://github.com/RubberDuck-com/rubberduck-github-app-demo/pulls?q=is%3Apr+head%3Ademo%2Fimpact-express-fee) | Follow the impact reply from one fee constant to the quote and checkout paths. |
| [3. Check a surcharge fix](https://github.com/RubberDuck-com/rubberduck-github-app-demo/pulls?q=is%3Apr+head%3Ademo%2Fconfirm-surcharge-fix) | Read the original finding, compare the failing and passing checks, and open the confirmation reply after the correction. |

## Try it on your own PR

Fork the repository, install the RubberDuck GitHub App on the fork, and open a PR against the fork’s default branch. Use the app’s help command to see which commands are available. The example PRs contain the exact comments used in this demo.

Run the local tests with `python3 -m unittest -v quote test_checkout`.
