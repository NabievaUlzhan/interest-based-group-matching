"""AT-07: ranking methods. Expected values come from docs/evaluation-plan.md, Section 8.4."""
import pytest

from app.matching import METHODS, GroupDoc, jaccard_scores, suggest, tfidf_tag_scores

USER = frozenset({"board games", "hiking", "photography"})
TAGS = [
    {"board games", "strategy"}, {"hiking", "photography", "travel", "nature"}, {"photography"},
    {"board games", "hiking", "movies", "music", "cooking"}, {"football", "fitness"},
    {"hiking", "fitness"}, {"music", "movies"}, {"board games", "movies"},
]
GROUPS = [GroupDoc(i, frozenset(tags)) for i, tags in enumerate(TAGS, start=1)]


def test_jaccard_matches_worked_example():
    assert jaccard_scores(USER, GROUPS) == pytest.approx([.25, .4, 1/3, 1/3, 0, .25, 0, .25])
    assert [s.group_id for s in suggest(USER, GROUPS, "jaccard")] == [2, 3, 4, 1, 6]


def test_tfidf_matches_worked_example():
    assert tfidf_tag_scores(USER, GROUPS) == pytest.approx([.321, .516, .634, .437, 0, .357, 0, .387], abs=.001)
    assert [s.group_id for s in suggest(USER, GROUPS, "tfidf_tags")] == [3, 2, 4, 8, 6]


@pytest.mark.parametrize("method", METHODS)
def test_common_rules(method):
    assert suggest(frozenset(), GROUPS, method) == []
    assert suggest(USER, [], method) == []
    assert suggest(frozenset({"unknown tag"}), GROUPS, method) == []
    result = suggest(USER, GROUPS, method)
    assert len(result) == 5 and result == suggest(USER, list(reversed(GROUPS)), method)
    assert all(s.score > 0 for s in result)


def test_reason_lists_shared_interests():
    assert suggest(USER, GROUPS, "jaccard")[0].shared == ("hiking", "photography")
