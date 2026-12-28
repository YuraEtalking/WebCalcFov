import pytest

from backend.models.specs.camera_spec import SpecCamera
from backend.models.enums import SensorFormat


@pytest.fixture
def sensor() -> SpecCamera:
    return SpecCamera(
        sensor_width_mm=36.0,
        sensor_height_mm=24.0,
        sensor_format=SensorFormat.FULL_FRAME,
    )