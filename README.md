# RubberDuck GitHub App demo

Sample repo showing the RubberDuck GitHub App in action.

See how RubberDuck reviews a pull request, traces a change across a codebase, and checks a fix. The examples use a small Python delivery calculator. You can read the PRs and bot replies on GitHub without installing anything.

| Example pull request | What to look for |
| --- | --- |
| [1. Review a checkout refactor](https://github.com/RubberDuck-com/rubberduck-github-app-demo/pull/1) | Start here. [CI passes](https://github.com/RubberDuck-com/rubberduck-github-app-demo/actions/runs/47813438626/job/146609437248?pr=1), and [RubberDuck's automatic review](https://github.com/RubberDuck-com/rubberduck-github-app-demo/pull/1#issuecomment-7481059679) identifies why a standard rush order misses express pricing and the surcharge. On a $20 order, the receipt drops from $31.00 to $24.50. |
| [2. Trace an express fee change](https://github.com/RubberDuck-com/rubberduck-github-app-demo/pull/2) | [Fee impact reply](https://github.com/RubberDuck-com/rubberduck-github-app-demo/pull/2#issuecomment-7481222216) and [checkout impact reply](https://github.com/RubberDuck-com/rubberduck-github-app-demo/pull/2#issuecomment-7481288629). A full fee-to-checkout trace is still pending. |
| [3. Check a surcharge fix](https://github.com/RubberDuck-com/rubberduck-github-app-demo/pull/3) | Compare [the two failing tests at `d4cba08`](https://github.com/RubberDuck-com/rubberduck-github-app-demo/actions/runs/47813507070/job/146609667318?pr=3#step:3:24) with [all nine passing at `16b9642`](https://github.com/RubberDuck-com/rubberduck-github-app-demo/actions/runs/47815134390/job/146615256367?pr=3#step:3:16). The [RubberDuck review](https://github.com/RubberDuck-com/rubberduck-github-app-demo/pull/3#issuecomment-7481067053) describes the correction. Open **edited → created** on that comment to read the original review of the missing $2 surcharge. The [`confirm` reply](https://github.com/RubberDuck-com/rubberduck-github-app-demo/pull/3#issuecomment-7481302720) reports that the review had no tracked finding to confirm. |

## Try it on your own PR

Fork the repository, install the RubberDuck GitHub App on the fork, and open a PR against the fork’s default branch. Use the app’s help command to see which commands are available. The example PRs contain the exact comments used in this demo.

Run the local tests with `python3 -m unittest -v quote test_checkout`.
