# Vendored skill

This directory is a verbatim copy of `skills/human-voice/` from
[stephenoffer/human-voice](https://github.com/stephenoffer/human-voice), MIT
licensed. It is vendored rather than referenced so that installing this plugin
gives you the Phase 8 prose pass with no second install, and so a paper build in CI
does not depend on a repository resolved at run time.

| | |
|---|---|
| Upstream | https://github.com/stephenoffer/human-voice |
| Commit | `9bcba2fa4afc212906cf30a0bca366dd92962b2d` |
| Vendored | 2026-07-28 |
| License | MIT |

**Do not edit files in this directory.** Paper-specific rules that sit on top of
the skill live in
[`../research-paper/references/prose.md`](../research-paper/references/prose.md),
which is where the academic register, the paper invariant list, and the
section-specific notes belong. Anything genuinely general belongs upstream: open a
pull request there and re-sync.

To pull a newer upstream version:

```bash
make sync-human-voice          # clones upstream, replaces this directory, prints the commit
```

The upstream repository also carries an evaluation corpus, a detector harness, and
a stress-test suite that are not vendored here. Run those in the upstream repo when
changing the linter.
