# SPDX-FileCopyrightText: © 2025 DSLab - Fondazione Bruno Kessler
#
# SPDX-License-Identifier: Apache-2.0

from __future__ import annotations

from digitalhub_runtime_python.plugins import RunSpecPython

from digitalhub_runtime_ray.entities._mixin.execution.spec import RayJobSpecMixin


class RunSpecRayRunJob(RunSpecPython, RayJobSpecMixin):
    """RunSpecRayRunJob specifications."""
