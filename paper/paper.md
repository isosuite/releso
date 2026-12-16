---
title: 'ReLeSO: A Python framework for simulation-based shape optimization with reinforcement learning'
tags:
  - Python
  - reinforcement learning
  - shape optimization
  - computational engineering
authors:
  - name: Clemens David Fricke
    affiliation: 1
  - name: Daniel Wolff
    affiliation: 2
affiliations:
  - name: Institute for Lightweight Design and Structural Biomechanics, TU Wien, Austria
    index: 1
  - name: Institute for Mathematics and Computer-Based Simulation, University of the Bundeswehr Munich, Germany
    index: 2
date: 28 November 2026
bibliography: paper.bib
---

<!-- Draft metadata. Confirm the full software author list, affiliations, and ORCIDs before submission. -->

# Summary

Engineers often use computer simulations to find shapes with desired properties.
For example, a channel's shape affects how evenly material flows through it, and
the shape of a flexible component affects how it deforms under load.
Reinforcement learning provides a way to train a computer program to propose
shapes by repeatedly changing a design and receiving feedback from a simulation.

ReLeSO is an open-source Python framework for building these experiments. It
connects a parameterized geometry, a simulation workflow, and a reinforcement
learning agent. Researchers specify which parts of the geometry can change, what
information the agent receives, and how to score the resulting design. ReLeSO
manages the interaction between these components during training and evaluation.

# Statement of need

Applying reinforcement learning to a new shape optimization problem requires
turning a simulation workflow into an environment that an agent can interact
with. Each proposed change must be translated into geometry or mesh updates,
passed to a solver, and evaluated against a design objective. The environment
must also define what the agent observes, how an episode starts and ends, and how
to handle unsuccessful evaluations. These decisions can affect what the agent
learns and which experiments can be compared.

ReLeSO gives researchers in computational engineering a common structure for
that work. A study can retain its existing solver and define its geometry,
observations, and reward for the task at hand. Within that setup, researchers can
change the learning algorithm or reward, or compare different ways for an agent
to act on the design. A new application can supply its own simulation and
scoring procedures while reusing the training workflow. This supports
experiments in which the formulation of the learning problem is itself a
research question [@fricke2023].

# State of the field

Gymnasium defines a standard interface for reinforcement learning environments,
and Stable-Baselines3 supplies implementations of learning algorithms for those
environments [@towers2024; @raffin2021]. Geometry tools such as pyGeo provide
design parameterizations, including free-form deformation, for multidisciplinary
optimization [@pygeo]. ReLeSO reuses the Gymnasium interface and Stable-Baselines3
agents. Its contribution is the engineering workflow that connects design
variables and simulation outputs to the agent's actions, observations, and
rewards. This workflow can accommodate geometry parameterizations and simulation
tools suited to different applications.

# Software design

ReLeSO separates the geometry, the evaluation workflow, and the learning
algorithm. The geometry component defines the design variables and their bounds.
It supports spline-based parameterizations and free-form deformation, in which
changes to a spline deform an existing mesh. Action settings allow discrete
adjustments or continuous values. This flexibility supports comparisons between
incremental design, where an agent refines a shape through successive decisions,
and direct design, where it proposes a configuration in one decision
[@fricke2023].

The evaluation workflow runs an ordered sequence of steps for simulation,
postprocessing, observation, and reward. A step can call a Python function or
an external command. Keeping the interface at the level of individual steps
allows existing solvers to be reused and lets researchers change how simulation
results are scored while holding the geometry and solver fixed. Application
developers supply the code that translates between solver inputs and outputs
and the information used by the agent. The
[documented mini example](https://releso.readthedocs.io/en/latest/mini_example.html)
illustrates this interface by computing a reward from the coordinates of
movable points.

# Research impact statement

ReLeSO supported two published studies on flow-channel design for profile
extrusion dies. @wolff2023 demonstrated a two-dimensional workflow in which an
agent modifies a channel mesh through spline-based free-form deformation to
improve outlet-flow uniformity. @fricke2023 used the framework to investigate
direct and incremental optimization and compare learning algorithms on
two-dimensional die geometries. Earlier work in @fricke2022 investigated
training with multiple environments and extracting features from flow fields
for the same design problem.

Two bachelor's theses reused the framework for structural mechanics.
@alsbach2024 investigated how changing the geometry of a beam representing a
simplified composite fiber could produce a target stiffness response. The study
used incremental shape changes and evaluated policies trained for prescribed
stiffness targets. @buchegger2026 used ReLeSO 0.2.3 with a finite-element workflow
to study how reward design affected learning in a simulated stent expansion
task. The effect of density regularization depended on the reward formulation,
illustrating how the framework supports comparisons of alternative rewards
within one simulation workflow.

Related work is ongoing in AutoStent, a research project developing a design
assistant for customized stent grafts for endovascular aneurysm repair
[@autostent2025]. A manuscript from the project is in preparation.

# AI usage disclosure

OpenAI Codex, based on GPT-6, assisted with source discovery, synthesis,
manuscript drafting, and conversion to JOSS format.

<!-- Before submission, document the authors' review and validation of AI-assisted
text and citations and disclose any use of AI in software or documentation. -->

# Acknowledgements

<!-- Add confirmed contributions and funding that supported ReLeSO development. -->

# References
