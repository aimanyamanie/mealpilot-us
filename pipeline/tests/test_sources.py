import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from load_recipe import amount_source, check_sources, check_written_url  # noqa

URL = "https://www.joshuaweissman.com/post/perfect-fettuccine-alfredo"


def line(basis, **kw):
    return {"text": "x", "basis": basis, **kw}


def test_defaults_follow_basis():
    assert amount_source(line("stated"))[0] == "transcript"
    assert amount_source(line("estimated"))[0] == "our_estimate"
    assert amount_source(line("to_taste"))[0] is None
    assert check_sources([line("stated"), line("estimated"), line("to_taste")]) == []


def test_creator_recipe_with_url_and_note_passes():
    ln = line("estimated", amount_source="creator_recipe", amount_url=URL, amount_note="scaled 8/7")
    assert check_sources([ln]) == []


def test_creator_recipe_needs_url_and_note():
    assert check_sources([line("estimated", amount_source="creator_recipe", amount_note="n")])
    assert check_sources([line("estimated", amount_source="creator_recipe", amount_url=URL)])


def test_url_only_with_creator_recipe():
    assert check_sources([line("estimated", amount_url=URL)])


def test_source_must_fit_basis():
    assert check_sources([line("stated", amount_source="our_estimate")])
    assert check_sources([line("estimated", amount_source="transcript")])
    assert check_sources([line("to_taste", amount_source="transcript")])


def rec(url="__missing__", *lines):
    r = {"ingredients": list(lines)}
    if url != "__missing__":
        r["written_recipe_url"] = url
    return r


def test_written_url_key_is_required():
    assert check_written_url(rec())
    assert check_written_url(rec(None)) == []
    assert check_written_url(rec(URL)) == []


def test_written_url_must_be_http():
    assert check_written_url(rec("joshuaweissman.com/post/x"))


def test_written_url_needed_when_lines_use_a_page():
    ln = line("estimated", amount_source="creator_recipe", amount_url=URL, amount_note="n")
    assert check_written_url(rec(None, ln))
    assert check_written_url(rec(URL, ln)) == []


def test_every_recipe_file_has_a_valid_written_url():
    files = sorted((Path(__file__).resolve().parent.parent / "recipes").glob("*.json"))
    assert files
    for f in files:
        assert check_written_url(json.loads(f.read_text(encoding="utf-8"))) == [], f.name
