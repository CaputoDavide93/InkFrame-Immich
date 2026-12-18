"""Two ways a request could leave the renderer with nothing to draw.

`/source?mode=album&album=` used to save an empty album name, which the pool
reads as "no album, use the whole library". And random mode excluded every
recently shown photo with no way back, so a library no bigger than the recent
list failed every render.
"""
from __future__ import annotations

import pathlib
import sys
from unittest import mock

import pytest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "src"))

import app  # noqa: E402


def test_an_empty_album_is_refused_and_the_saved_one_kept(tmp_path):
    source = app.Source(str(tmp_path / "state.json"))
    source.set("album", album="Holidays")
    for empty in ("", "   "):
        with pytest.raises(ValueError):
            source.set("album", album=empty)
    assert (source.mode, source.album) == ("album", "Holidays")


def test_an_album_needs_a_name_when_none_was_ever_saved(tmp_path):
    source = app.Source(str(tmp_path / "state.json"))
    with pytest.raises(ValueError):
        source.set("album", album="")
    with pytest.raises(ValueError):
        source.set("album")


def test_the_saved_album_is_reused_when_none_is_given(tmp_path):
    source = app.Source(str(tmp_path / "state.json"))
    source.set("album", album="Holidays")
    source.set("random")
    source.set("album")
    assert (source.mode, source.album) == ("album", "Holidays")


def test_random_mode_repeats_when_every_photo_was_shown_recently(tmp_path):
    library = [{"id": f"a{i}"} for i in range(5)]

    def candidates(want, exclude, require_camera, landscape_only):
        return [a for a in library if a["id"] not in exclude]

    store = app.FrameStore.__new__(app.FrameStore)
    store.client = mock.Mock()
    store.client.candidates.side_effect = candidates
    store.source = app.Source(str(tmp_path / "state.json"))
    store.recent = list(a["id"] for a in library)

    pool = store._random_pool(True)

    assert {a["id"] for a in pool} == {a["id"] for a in library}
    assert store.client.candidates.call_count == 2


def test_random_mode_keeps_its_exclusions_while_something_is_left(tmp_path):
    library = [{"id": f"a{i}"} for i in range(5)]
    store = app.FrameStore.__new__(app.FrameStore)
    store.client = mock.Mock()
    store.client.candidates.side_effect = (
        lambda want, exclude, require_camera, landscape_only:
        [a for a in library if a["id"] not in exclude])
    store.source = app.Source(str(tmp_path / "state.json"))
    store.recent = ["a0", "a1"]

    pool = store._random_pool(True)

    assert {a["id"] for a in pool} == {"a2", "a3", "a4"}
    assert store.client.candidates.call_count == 1
