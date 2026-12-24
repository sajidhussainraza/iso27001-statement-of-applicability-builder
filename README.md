<p align="center">
  <img src="assets/logo.png" alt="Cyber Legends official logo" width="220">
</p>

<h1 align="center">ISO 27001 Statement of Applicability Builder</h1>

<p align="center">Check Statement of Applicability completeness: applicable controls, implementation status and unjustified exclusions (Clause 6.1.3).</p>

<p align="center"><strong>Cyber Legends, Lahore</strong> | Imagin The Possibility | <a href="https://cyberlegends.org">cyberlegends.org</a></p>

![Example output overview](assets/overview.svg)

## Why this exists

The SoA is the document auditors test first. This tool checks that every applicable control has a status and every excluded control has a justification, and reports implementation coverage.

## Features

- Coverage percentage for applicable controls
- Lists applicable controls not yet implemented
- Flags exclusions with no justification
- Breakdown by Annex A theme (organisational, people, physical, technological)
- Pure Python standard library, no network calls, no data leaves your machine
- Library API (`analyze`) plus a command line interface
- Bundled sample data and a runnable example

## Mapping

ISO/IEC 27001:2022 Clause 6.1.3 d) (Statement of Applicability) and Annex A controls A.5 to A.8.

## Install

```bash
git clone <this-repository>
cd iso27001-statement-of-applicability-builder
pip install -e .
```

Python 3.9 or newer. No third party dependencies.

## Usage

```bash
PYTHONPATH=src python -m iso27001_soa examples/sample.json
# or, after install:
iso27001-statement-of-applicability-builder examples/sample.json --output results.json
# or run the bundled example:
python examples/run_example.py
```

Library use:

```python
import json
from iso27001_soa import analyze

data = json.load(open("examples/sample.json"))
print(analyze(data))
```

## Input format

`{"controls": [{"id": "A.5.1", "title": "Policies", "applicable": true, "status": "implemented", "justification": "Required"}]}`. Status is implemented, partial or not_implemented.

See `examples/sample.json` for a complete worked example.

## Output

JSON with totals, coverage percent, gaps, unjustified exclusions, and per-theme counts.

## Tests

```bash
python -m unittest discover -s tests -v
# or, if pytest is installed:
python -m pytest
```

## Security

See [SECURITY.md](SECURITY.md). Report vulnerabilities privately to
info@cyberlegends.org.

## License

MIT. See [LICENSE](LICENSE).

## About Cyber Legends

Built by Cyber Legends, Lahore, a cybersecurity training, services and
solutions provider. Explore trainings and services at
[cyberlegends.org](https://cyberlegends.org). #CyberLegends
