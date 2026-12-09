"""Pydantic models for the ``--extras`` CLI payload, discriminated on ``operation``."""

from typing import Literal

from pydantic import BaseModel, ConfigDict, Field


class CopyRawToVisualizedExtras(BaseModel):
    model_config = ConfigDict(populate_by_name=True, extra="forbid")

    operation: Literal["copy-raw-to-visualized"] = Field(
        description="Utility operation to run"
    )


# Grow into a tagged union once a second operation lands:
#     Extras = Annotated[
#         Union[CopyRawToVisualizedExtras, NewExtras],
#         Field(discriminator="operation"),
#     ]
Extras = CopyRawToVisualizedExtras
