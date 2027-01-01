from importlib.metadata import distribution
from pathlib import Path

import clausegraph


def test_editable_install_imports_local_package():
    package = Path(__file__).resolve().parents[1] / "src" / "clausegraph"
    assert Path(clausegraph.__file__).resolve() == package / "__init__.py"
    assert distribution("clausegraph").metadata["Name"] == "clausegraph"
