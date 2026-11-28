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
| `pip install "releso[all]"` | All optional runtime features, including spline geometry, image observations, and visualization |
| `pip install "releso[build]"` or `pip install "releso[docs]"` | Documentation build tools |
| `pip install "releso[test]"` | All optional runtime features and test tools |
| `pip install "releso[visualize]"` | Plotting and figure export dependencies |
| `pip install "releso[dev]"` | All optional runtime features, test tools, and documentation build tools |

Development
-----------

From the repository root, install ReLeSO in editable mode and set up the
pre-commit hooks for your checkout.

```console
pip install -e ".[dev]"
pip install pre-commit
pre-commit install
```

Documentation generation
========================

To build the documentation from a local checkout, run these commands from the
repository root.

```console
pip install ".[build]"
cd docs
make html
```

The generated documentation is in [`docs/build/html/`](docs/build/html).
