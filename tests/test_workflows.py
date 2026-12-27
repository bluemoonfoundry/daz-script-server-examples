"""Offline regression checks for workflows that normally sample or render a scene."""
import csv
import sys
from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest

from animation.foot_plant_review import foot_plant_review
from rendering.vn_render_workflow import vn_render_workflow


def test_plant_review_keeps_first_contact_across_requests(monkeypatch, capsys):
    client = MagicMock()
    calls = []

    def sample(frames, *, node, bones, vertices):
        calls.append((frames, node, bones, vertices))
        points = [(0.1 * frame, 20 + frame, 0) for frame in frames]
        return SimpleNamespace(bone=lambda name: points)

    client.__enter__.return_value.export_geometry_frames.side_effect = sample
    monkeypatch.setattr(foot_plant_review, "DazClient", lambda: client)
    monkeypatch.setattr(sys, "argv", ["review", "Hero", "l_foot", "0", "32", "--tolerance", "3.15"])
    assert foot_plant_review.main() == 1
    rows = list(csv.DictReader(capsys.readouterr().out.splitlines()))
    assert len(rows) == 33
    assert rows[31]["over_tolerance"] == "0"
    assert rows[32]["horizontal_drift_cm"] == "3.2"
    assert rows[32]["over_tolerance"] == "1"
    assert calls == [(list(range(32)), "Hero", ["l_foot"], False), ([32], "Hero", ["l_foot"], False)]


@pytest.mark.parametrize("fail_on_second", [False, True])
def test_fill_study_restores_the_light(monkeypatch, fail_on_second):
    light = SimpleNamespace(intensity=40)
    scene = SimpleNamespace(find_light_by_label=lambda label: light)
    levels = []

    def render(client, path, **options):
        levels.append(light.intensity)
        if fail_on_second and len(levels) == 2:
            raise RuntimeError("render interrupted")
        return SimpleNamespace(success=True, file_size_bytes=0, output_path=path, duration_ms=1)

    monkeypatch.setattr(vn_render_workflow, "DazScene", lambda client: scene)
    monkeypatch.setattr(vn_render_workflow, "render", render)
    if fail_on_second:
        with pytest.raises(RuntimeError, match="render interrupted"):
            vn_render_workflow.pattern_b_interleaved(None, ".", "Fill", 320, 180)
        assert levels == [40, 12]
    else:
        vn_render_workflow.pattern_b_interleaved(None, ".", "Fill", 320, 180)
        assert levels == [40, 12, 2]
    assert light.intensity == 40
