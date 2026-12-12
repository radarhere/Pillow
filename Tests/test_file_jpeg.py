from __future__ import annotations

import os
import re
import struct
import warnings
from io import BytesIO
from typing import Any, cast

import pytest

from PIL import (
    ExifTags,
    Image,
    ImageFile,
    ImageOps,
    JpegImagePlugin,
    UnidentifiedImageError,
    _binary,
    features,
)

from .helper import (
    assert_image,
    assert_image_equal,
    assert_image_equal_tofile,
    assert_image_similar,
    assert_image_similar_tofile,
    djpeg_available,
    hopper,
    is_win32,
    skip_unless_feature,
    timeout_unless_slower_valgrind,
)

TYPE_CHECKING = False
if TYPE_CHECKING:
    from pathlib import Path
    from types import ModuleType

ElementTree: ModuleType | None
try:
    from defusedxml import ElementTree
except ImportError:
    ElementTree = None

TEST_FILE = "Tests/images/hopper.jpg"


@skip_unless_feature("jpg")
class TestFileJpeg:

    def test_draft_lossless(self) -> None:
        with Image.open("Tests/images/lossless.jpg") as im:
            im.draft("L", (16, 16))
            im.load()
            assert im.size == (64, 64)
