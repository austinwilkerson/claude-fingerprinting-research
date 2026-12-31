![Claude fingerprinting research](banner.png)

# How many Claude accounts did device checks reach?

**The combined count is unknown.** [Anthropic](https://support.claude.com/en/articles/19289096-removing-a-fraud-prevention-test-from-claude) reports a limited desktop test and related mobile activity. The desktop percentage cannot tell us how many people used multiple clients or how many accounts sent reports.

## What the arithmetic shows

Hypothetical account equivalents in millions, rounded half up. These scenarios have no assigned probabilities. Neither column measures collection.

|Scenario|Restrictive|Broad|
|---|---:|---:|
|Low|12.19|178.71|
|Moderate|41.13|293.72|
|High|86.87|387.42|

The restrictive moderate worksheet reported 44.4M. Its assumptions yield 41.1255M. The broad moderate model falls from 293.721M to 249.279M when assumed mobile overlap rises from 35% to 65%. Neither overlap rate is measured.

Run `python model.py` and `python -m unittest -v` with Python 3.10+ from this directory. Compare [inputs](assumptions.csv) and [exact outputs](results.csv). No dependencies.

Read the [evidence](RESEARCH.md), [sources](SOURCES.md), [calculation audit](METHODOLOGY.md) and [limits](LIMITATIONS.md). [Contribute](CONTRIBUTING.md) or review the [change log](CHANGELOG.md). Independent project, unaffiliated with Anthropic.

[MIT license](LICENSE) for code and documentation. Supplied artwork and third-party sources excluded.
