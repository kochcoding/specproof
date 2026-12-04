import pytest

from hilfen import GitRepo


@pytest.fixture
def git_repo(tmp_path):
    """Ein echtes, leeres Git-Repository im Testordner."""
    return GitRepo(tmp_path / "projekt")
