# SPDX-FileCopyrightText: © 2025 DSLab - Fondazione Bruno Kessler
#
# SPDX-License-Identifier: Apache-2.0

from __future__ import annotations

from typing import ClassVar

from digitalhub.plugins import HandlerSourceCode


class RaySourceCode(HandlerSourceCode):
    """Source code model for Ray functions."""

    DEFAULT_LANG: ClassVar[str | None] = "python"
    LANGS: ClassVar[tuple[str, ...] | None] = ("python",)
