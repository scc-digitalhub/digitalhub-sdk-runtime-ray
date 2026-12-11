# SPDX-FileCopyrightText: © 2025 DSLab - Fondazione Bruno Kessler
#
# SPDX-License-Identifier: Apache-2.0

from digitalhub.plugins import (
    Action,
    ExecFamily,
    ExecutableActions,
    FunctionDef,
    RunDef,
    SourceBuilderMixin,
    TaskDef,
)
from digitalhub_runtime_python.entities.function.python.entity import FunctionPython
from digitalhub_runtime_python.entities.run._base.entity import RunBaseBuildRun, RunBaseRun
from digitalhub_runtime_python.entities.run._base.status import RunStatusBaseBuildRun, RunStatusBaseRun

from digitalhub_runtime_ray.entities._commons.enums import EntityKinds
from digitalhub_runtime_ray.entities.function.ray.spec import FunctionSpecRay
from digitalhub_runtime_ray.entities.run.ray_build.spec import RunSpecRayRunBuild
from digitalhub_runtime_ray.entities.run.ray_job.spec import RunSpecRayRunJob
from digitalhub_runtime_ray.entities.task.ray_build.spec import TaskSpecRayBuild
from digitalhub_runtime_ray.entities.task.ray_job.spec import TaskSpecRayJob

ray = ExecFamily(
    executable=FunctionDef(
        EntityKinds.FUNCTION_RAY, FunctionSpecRay, entity=FunctionPython, mixins=(SourceBuilderMixin,)
    ),
    actions={
        ExecutableActions.JOB: Action(
            task=TaskDef(EntityKinds.TASK_RAY_JOB, TaskSpecRayJob),
            run=RunDef(EntityKinds.RUN_RAY_JOB, RunSpecRayRunJob, entity=RunBaseRun, status=RunStatusBaseRun),
        ),
        ExecutableActions.BUILD: Action(
            task=TaskDef(EntityKinds.TASK_RAY_BUILD, TaskSpecRayBuild),
            run=RunDef(
                EntityKinds.RUN_RAY_BUILD, RunSpecRayRunBuild, entity=RunBaseBuildRun, status=RunStatusBaseBuildRun
            ),
        ),
    },
)

entity_plugins = (*ray.plugins(),)
