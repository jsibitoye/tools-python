These cases review the checksum token boundary in spdx/tools-python#904 at commit `024b9d59013b02b9a31d6e3ff0c3b1da3a56f4a4`.

Run from the repository root after installing the development dependencies:

```sh
python -m pytest review-artifacts/checksum-boundaries/test_checksum_boundaries.py -q
```

On Python 3.12.16 on Windows, eight rejection cases fail and six controls pass at the proposed head. At its parent, `cef432adee09dbff2eedf7e33e4aa8be7c11ccfd`, ten cases fail and four pass. The two additional passes at the proposed head confirm the intended improvement for uppercase values beginning with a letter.

The remaining failures cover file and package values beginning with digits before uppercase characters, mixed-case values, and valid-length lowercase SHA1 prefixes followed by invalid suffixes. For example, `26A770BA38583ED4BB4525BD96E50461655D2758` parses to `26`. Appending `A1` or `G0` to `d6a770ba38583ed4bb4525bd96e50461655d2758` drops the suffix and leaves that 40-character prefix; the resulting checksum also passes `validate_checksum()` for SPDX 2.3.

The four valid lowercase controls check exact value preservation at end of input and before a final LF. The two uppercase-leading-letter controls check the behavior addressed by the existing proposal. These tests exercise the parser and checksum validator, not full-document semantic validation or any downstream consumer.

The existing tag-value parser and checksum-validator tests also pass at the proposed head:

```sh
python -m pytest tests/spdx/parser/tagvalue tests/spdx/validation/test_checksum_validator.py -q
```

That command passes 113 tests. This artifact contains additional tests only; it does not change the proposed production code.
