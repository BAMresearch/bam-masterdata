import pytest

from tools.scripts.generate_datamodel_imports import render_imports


def test_duplicate_public_name(tmp_path):
    """Report both modules instead of silently shadowing an object type."""
    v1 = tmp_path / "v1"
    v1.mkdir()

    for module in ("first", "second"):
        (v1 / f"{module}.py").write_text(
            "class Sample:\n    defs = ObjectTypeDef()\n",
            encoding="utf-8",
        )

    with pytest.raises(ValueError, match=r"Sample.*v1\.first.*v1\.second"):
        render_imports(tmp_path)
