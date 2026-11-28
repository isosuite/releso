# Reinforcement Learning based Shape Optimization (ReLeSO)

[![Read the docs](https://readthedocs.org/projects/releso/badge/?version=latest)](https://app.readthedocs.org/projects/releso/badge/?version=latest)
[![PyPI - Version](https://img.shields.io/pypi/v/releso)](https://pypi.org/project/releso/)
[![Python Versions](https://img.shields.io/pypi/pyversions/releso)](https://pypi.org/project/releso/)
[![PyPI - License](https://img.shields.io/pypi/l/releso)](https://github.com/isosuite/releso/blob/main/LICENSE)

Releso is a Library/Framework for
Reinforcement Learning based Shape Optimization. Please look into the
Documentation for information on how it works. The instruction on how the
documentation can be built is given below as well as the instruction on how the
package can be installed.


Installation
============

Install ReLeSO from PyPI in your active Python environment.

```console
pip install releso
```

Choose the extra that matches what you need.

| Command | Includes |
| --- | --- |
| `pip install "releso[all]"` | Spline-based geometry and image observation dependencies |
| `pip install "releso[docs]"` | Tools for building the documentation |
| `pip install "releso[test]"` | Dependencies for running the test suite |
| `pip install "releso[visualize]"` | Plotting and figure export dependencies |
| `pip install "releso[dev]"` | Development, testing, documentation, and visualization tools |

Combine extras with commas, for example `pip install "releso[all,visualize]"`.

For an editable install from a local checkout, run this from the repository root.

```console
pip install -e ".[dev]"
```

Documentation generation
========================

To build the documentation from a local checkout, run these commands from the
repository root.

```console
pip install ".[docs]"
cd docs
make html
```

The generated documentation is in [`docs/build/html/`](docs/build/html).
