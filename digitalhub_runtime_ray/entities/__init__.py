# SPDX-FileCopyrightText: © 2025 DSLab - Fondazione Bruno Kessler
#
# SPDX-License-Identifier: Apache-2.0

from digitalhub.plugins import (
    Action,
    BuilderDef,
    CrudPlugin,
    ExecFamily,
    ExecutableActions,
    FunctionBuilder,
    RunBuilder,
    SourceBuilderMixin,
    Status,
    Task,
    TaskBuilder,
)
from digitalhub_runtime_python.entities.function.python.entity import FunctionPython
from digitalhub_runtime_python.entities.run._base.entity import RunBaseBuildRun, RunBaseRun
from digitalhub_runtime_python.entities.run._base.status import RunStatusBaseBuildRun, RunStatusBaseRun

from digitalhub_runtime_ray.entities._commons.enums import Actions, EntityKinds
from digitalhub_runtime_ray.entities.function.ray.crud import new_function_ray
from digitalhub_runtime_ray.entities.function.ray.spec import FunctionSpecRay
from digitalhub_runtime_ray.entities.run.ray_build.spec import RunSpecRayRunBuild
from digitalhub_runtime_ray.entities.run.ray_job.spec import RunSpecRayRunJob
from digitalhub_runtime_ray.entities.task.ray_build.spec import TaskSpecRayBuild
from digitalhub_runtime_ray.entities.task.ray_job.spec import TaskSpecRayJob

ray = ExecFamily(
    executable=BuilderDef(
        EntityKinds.FUNCTION_RAY,
        FunctionPython,
        FunctionSpecRay,
        Status,
        base=FunctionBuilder,
        mixins=(SourceBuilderMixin,),
        shortcuts=(CrudPlugin(new_function_ray),),
    ),
    actions={
        Actions.JOB: Action(
            task=BuilderDef(EntityKinds.TASK_RAY_JOB, Task, TaskSpecRayJob, Status, base=TaskBuilder),
            run=BuilderDef(EntityKinds.RUN_RAY_JOB, RunBaseRun, RunSpecRayRunJob, RunStatusBaseRun, base=RunBuilder),
        ),
        ExecutableActions.BUILD: Action(
            task=BuilderDef(EntityKinds.TASK_RAY_BUILD, Task, TaskSpecRayBuild, Status, base=TaskBuilder),
            run=BuilderDef(
                EntityKinds.RUN_RAY_BUILD, RunBaseBuildRun, RunSpecRayRunBuild, RunStatusBaseBuildRun, base=RunBuilder
            ),
        ),
    },
)

entity_plugins = (*ray.plugins(),)
