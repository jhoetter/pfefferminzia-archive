from __future__ import annotations

import pytest

from pfefferminzia import upstream


def test_present_dataset_needs_no_fetch(monkeypatch, tmp_path):
    manifest = tmp_path / "dataset" / "data" / "manifest_S.json"
    manifest.parent.mkdir(parents=True)
    manifest.write_text("{}", encoding="utf-8")
    monkeypatch.setattr(upstream, "MANIFEST_PATH", manifest)
    assert upstream.ensure_falk_submodule() is False


def test_missing_dataset_has_actionable_message(monkeypatch, tmp_path):
    monkeypatch.setattr(upstream, "MANIFEST_PATH", tmp_path / "missing-manifest.json")
    with pytest.raises(RuntimeError, match="uv run pfefferminzia setup"):
        upstream.ensure_falk_submodule()
