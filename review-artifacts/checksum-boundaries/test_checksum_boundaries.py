# SPDX-FileCopyrightText: 2026 Joshua Seyi Ibitoye
# SPDX-License-Identifier: Apache-2.0

"""Regression cases for complete checksum tokens in SPDX tag-value input."""

import pytest

from spdx_tools.spdx.parser.error import SPDXParsingError
from spdx_tools.spdx.parser.tagvalue.parser import Parser
from spdx_tools.spdx.validation.checksum_validator import validate_checksum
from tests.spdx.parser.tagvalue.test_creation_info_parser import DOCUMENT_STR

VALID_SHA1 = "d6a770ba38583ed4bb4525bd96e50461655d2758"


def parse_checksum(scope, value, ending=""):
    if scope == "file":
        fields = ["FileName: f", "SPDXID: SPDXRef-File", f"FileChecksum: SHA1: {value}"]
    else:
        fields = [
            "PackageName: example",
            "SPDXID: SPDXRef-Package",
            "PackageDownloadLocation: NOASSERTION",
            f"PackageChecksum: SHA1: {value}",
        ]
    document = Parser().parse("\n".join([DOCUMENT_STR, *fields]) + ending)
    element = document.files[0] if scope == "file" else document.packages[0]
    assert len(element.checksums) == 1
    return element.checksums[0]


@pytest.mark.parametrize("scope", ["file", "package"])
@pytest.mark.parametrize(
    "value",
    [
        "26A770BA38583ED4BB4525BD96E50461655D2758",
        "d6A770BA38583ED4BB4525BD96E50461655D2758",
        VALID_SHA1 + "A1",
        VALID_SHA1 + "G0",
    ],
)
def test_reject_partial_checksum(scope, value):
    with pytest.raises(SPDXParsingError):
        parse_checksum(scope, value)


@pytest.mark.parametrize("scope", ["file", "package"])
@pytest.mark.parametrize("ending", ["", "\n"])
def test_valid_lowercase_checksum_preserved(scope, ending):
    checksum = parse_checksum(scope, VALID_SHA1, ending)
    assert checksum.value == VALID_SHA1
    assert validate_checksum(checksum, "SPDXRef-Test", "SPDX-2.3") == []


@pytest.mark.parametrize("scope", ["file", "package"])
def test_reject_uppercase_starting_with_letter(scope):
    with pytest.raises(SPDXParsingError):
        parse_checksum(scope, VALID_SHA1.upper())
