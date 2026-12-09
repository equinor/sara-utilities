import pytest
from azure.storage.blob import BlobClient, BlobServiceClient
from sara_workflows.blob_storage_location import BlobStorageLocation
from sara_workflows.workflow import WorkflowArguments

import main
from sara_utilities.config.settings import settings
from sara_utilities.models.extras import Extras
from tests.conftest import (
    AZURITE_ACCOUNT,
    BLOB_CONTAINER,
    SOURCE_BLOB_BYTES,
    SOURCE_BLOB_NAME,
    AzuriteFixture,
)


def test_main_copies_blob_byte_for_byte(
    source_azurite: AzuriteFixture,
    destination_azurite: AzuriteFixture,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setattr(settings, "SOURCE_STORAGE_ACCOUNT", "")
    monkeypatch.setattr(
        settings,
        "SOURCE_STORAGE_CONNECTION_STRING",
        source_azurite.connection_string,
    )
    monkeypatch.setattr(settings, "DESTINATION_STORAGE_ACCOUNT", "")
    monkeypatch.setattr(
        settings,
        "DESTINATION_STORAGE_CONNECTION_STRING",
        destination_azurite.connection_string,
    )

    input_loc = BlobStorageLocation(
        storageAccount=AZURITE_ACCOUNT,
        blobContainer=BLOB_CONTAINER,
        blobName=SOURCE_BLOB_NAME,
    )
    output_loc = BlobStorageLocation(
        storageAccount=AZURITE_ACCOUNT,
        blobContainer=BLOB_CONTAINER,
        blobName="visualized/output.mp4",
    )
    result = main.handle(
        WorkflowArguments(
            input_locations=[input_loc],
            output_location=output_loc,
            extras=Extras.model_validate({"operation": "copy-raw-to-visualized"}),
        )
    )

    dst_client: BlobServiceClient = BlobServiceClient.from_connection_string(
        destination_azurite.connection_string
    )
    dst_blob: BlobClient = dst_client.get_blob_client(
        container=BLOB_CONTAINER, blob="visualized/output.mp4"
    )
    downloaded = dst_blob.download_blob()
    downloaded_bytes: bytes = downloaded.readall()

    assert result == {"outputBlobStorageLocation": output_loc}
    assert downloaded_bytes == SOURCE_BLOB_BYTES
    assert downloaded.properties.content_settings.content_type == "video/mp4"
