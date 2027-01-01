import importlib

import pytest


@pytest.mark.parametrize("package", ["rag", "firewall", "api", "dashboard"])
def test_package_imports(package):
    importlib.import_module(package)