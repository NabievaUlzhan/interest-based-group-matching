"""Group ranking methods behind one interface (FR-06, ADR-003).

Rules shared by all methods: sort by score, break ties by group ID, never
suggest a group with score 0, return at most five groups.
"""
from dataclasses import dataclass

from sklearn.feature_extraction.text import ENGLISH_STOP_WORDS, TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

import re


@dataclass(frozen=True)
class GroupDoc:
    id: int
    tags: frozenset[str]
    description: str = ""


@dataclass(frozen=True)
class Suggestion:
    group_id: int
    score: float
    shared: tuple[str, ...]


def jaccard_scores(interests: frozenset[str], groups: list[GroupDoc]) -> list[float]:
    return [len(interests & g.tags) / len(interests | g.tags) if interests and g.tags else 0.0 for g in groups]


def _tag_tokens(tags: frozenset[str]) -> list[str]:
    return [t.lower().replace(" ", "_") for t in sorted(tags)]


def _words(text: str) -> list[str]:
    return [w for w in re.findall(r"[a-z]{2,}", text.lower()) if w not in ENGLISH_STOP_WORDS]


def _tfidf(user_tokens: list[str], group_tokens: list[list[str]]) -> list[float]:
    if not user_tokens or not any(group_tokens):
        return [0.0] * len(group_tokens)
    vectorizer = TfidfVectorizer(analyzer=lambda tokens: tokens)
    matrix = vectorizer.fit_transform(group_tokens)  # IDF comes from the group catalogue only
    return cosine_similarity(vectorizer.transform([user_tokens]), matrix)[0].tolist()


def tfidf_tag_scores(interests: frozenset[str], groups: list[GroupDoc]) -> list[float]:
    return _tfidf(_tag_tokens(interests), [_tag_tokens(g.tags) for g in groups])


def tfidf_text_scores(interests: frozenset[str], groups: list[GroupDoc]) -> list[float]:
    user = _tag_tokens(interests) + _words(" ".join(sorted(interests)))
    return _tfidf(user, [_tag_tokens(g.tags) + _words(g.description) for g in groups])


METHODS = {"jaccard": jaccard_scores, "tfidf_tags": tfidf_tag_scores, "tfidf_text": tfidf_text_scores}


def suggest(interests: frozenset[str], groups: list[GroupDoc], method: str, limit: int = 5) -> list[Suggestion]:
    scores = METHODS[method](interests, groups)
    ranked = sorted(zip(groups, scores), key=lambda pair: (-round(pair[1], 9), pair[0].id))
    return [
        Suggestion(g.id, round(score, 4), tuple(sorted(interests & g.tags)))
        for g, score in ranked if score > 1e-9
    ][:limit]
