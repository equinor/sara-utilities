import logging

from sara_workflows.workflow import WorkflowArguments, run_workflow

from sara_utilities import operations  # noqa: F401  -- registers handlers
from sara_utilities import main_workflow
from sara_utilities.config.settings import settings
from sara_utilities.models.extras import Extras

logger = logging.getLogger(__name__)


def handle(arguments: WorkflowArguments[Extras]) -> dict[str, object]:
    logger.info(
        f"Parsed operation={arguments.extras.operation} "
        f"inputs={arguments.input_locations} output={arguments.output_location}"
    )
    main_workflow.run(
        arguments.input_locations, arguments.output_location, arguments.extras
    )
    return {"outputBlobStorageLocation": arguments.output_location}


if __name__ == "__main__":
    run_workflow(
        handle,
        description="SARA utility analyzer",
        settings=settings,
        extras_model=Extras,
    )
