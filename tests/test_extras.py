import json

import pytest
from sara_workflows.cli_inputs import parse_extras

from sara_utilities.models.extras import CopyRawToVisualizedExtras, Extras


def test_parses_copy_raw_to_visualized_payload() -> None:
    result = parse_extras(json.dumps({"operation": "copy-raw-to-visualized"}), Extras)

    assert isinstance(result, CopyRawToVisualizedExtras)
    assert result.operation == "copy-raw-to-visualized"


@pytest.mark.parametrize(
    "payload",
    [
        {},
        {"operation": "unknown-op"},
        {"operation": "copy-raw-to-visualized", "extra": "field"},
    ],
    ids=[
        "missing-operation",
        "unknown-operation",
        "extra-field-forbidden",
    ],
)
def test_invalid_payload_rejected(payload: dict) -> None:
    with pytest.raises(ValueError, match="--extras is invalid"):
        parse_extras(json.dumps(payload), Extras)
