# AntaresLegacyModels-to-GEMS-Converter

[![License: MPL v2](https://img.shields.io/badge/License-MPLv2-blue.svg)](https://www.mozilla.org/en-US/MPL/2.0/)
[![Python](https://img.shields.io/badge/python-3.x-blue.svg)](https://www.python.org/)

A Python tool that converts [Antares Simulator](https://antares-simulator.readthedocs.io/en/latest/) legacy studies into the [GEMS](https://gems-energy.readthedocs.io/en/latest/) format.

## Background

[Antares Simulator](https://antares-simulator.readthedocs.io/en/latest/) is an open-source power system simulator developed by RTE to assess the adequacy and economic performance of interconnected energy systems. Historically, the mathematical models of its components — thermal clusters, hydro units, short-term storage, and so on — were defined implicitly inside the solver's code.

[GEMS](https://gems-energy.readthedocs.io/en/latest/) (Generic Energy Modelling Scheme) is a high-level modelling language that brings these model definitions out of the codebase and into plain YAML files, where variables, parameters, and constraints are expressed using natural mathematical syntax. A GEMS model library can be used directly with [Antares Simulator's dynamic modeler](https://antares-simulator.readthedocs.io/en/latest/user-guide/modeler/01-overview-modeler/) or with the [GemsPy](https://github.com/AntaresSimulatorTeam/GemsPy) Python interpreter.

## Purpose

This tool automates the translation of Antares Simulator studies into valid GEMS system files (YAML), making it straightforward to migrate existing studies to the new modelling framework — with no manual rewriting required.

## Installation

Requires Python 3.11+.

**From PyPI:**

```bash
pip install antares-legacy-gems-converter
```

**From source (for development):**

Requires [uv](https://docs.astral.sh/uv/). Python library versions are pinned in `pyproject.toml` and locked in `uv.lock` (see [COMPATIBILITY.md](COMPATIBILITY.md#python-library-dependencies)).

```bash
git clone https://github.com/AntaresSimulatorTeam/AntaresLegacyModels-to-GEMS-Converter.git
cd AntaresLegacyModels-to-GEMS-Converter
uv sync --group dev
```

## Usage

First, fill in a configuration file (INI format):

```ini
[study]
study_path    = /path/to/your/antares-study
output_folder = /path/to/output
lib_paths     = /path/to/antares_legacy_models.yml
mode          = FULL
```

For **HYBRID** mode, also add:

```ini
[hybrid]
model_list = thermal, battery
```

Then run the converter:

```bash
antares-to-gems --conf path/to/config.ini --logging path/to/output.log
```

The `--conf` and `--logging` arguments are optional — they default to `data/config.ini` and `data/logging.log` respectively.

## Related projects

| Project | Description |
|---|---|
| [Antares Simulator](https://github.com/AntaresSimulatorTeam/Antares_Simulator) | Open-source power system simulator |
| [GEMS](https://gems-energy.readthedocs.io/en/latest/) | Graph-based algebraic modelling language |
| [GemsPy](https://github.com/AntaresSimulatorTeam/GemsPy) | Python interpreter for the GEMS modelling framework |
| [PyPSA-to-GEMS-Converter](https://github.com/AntaresSimulatorTeam/PyPSA-to-GEMS-Converter) | Converter from PyPSA models to GEMS format |

## License

[Mozilla Public License v2.0](LICENSE)

## Contributing

Contributions are welcome. This repository follows the [contribution guide](https://github.com/gems-ecosystem/GEMS/blob/main/CONTRIBUTING.md), the [code of conduct](https://github.com/gems-ecosystem/GEMS/blob/main/CODE_OF_CONDUCT.md), the [security policy](https://github.com/gems-ecosystem/GEMS/blob/main/SECURITY.md) and the [governance](https://github.com/gems-ecosystem/GEMS/blob/main/GOVERNANCE.md) of the GEMS project, kept in the GEMS repository.

## Support

Questions, bug reports and feature requests go to the [issue tracker](https://github.com/gems-ecosystem/AntaresLegacyModels-to-GEMS-Converter/issues) of this repository. Issues that concern the GEMS language or its documentation go to the [GEMS issue tracker](https://github.com/gems-ecosystem/GEMS/issues).

Mailing lists and communication channels: TO BE CONFIRMED BY THE MAINTAINERS.

Project meetings: TO BE CONFIRMED BY THE MAINTAINERS.

## Security

Do not report a security vulnerability in a public issue. Follow the [security policy](https://github.com/gems-ecosystem/GEMS/blob/main/SECURITY.md) of the GEMS project.

## Releases

Published versions are listed on the [releases page](https://github.com/gems-ecosystem/AntaresLegacyModels-to-GEMS-Converter/releases) and on [PyPI](https://pypi.org/project/antares-legacy-gems-converter/). [COMPATIBILITY.md](COMPATIBILITY.md) gives, for each version, the Antares Simulator, antares-craft and GemsPy versions it works with, and its main changes.
