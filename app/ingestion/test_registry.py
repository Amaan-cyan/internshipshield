from app.ingestion.registry import ALLOWED_STATUSES, load_sources, pilot_sources


def test_registry_loads_and_ids_unique():
    sources = load_sources()
    assert sources
    assert len({s.id for s in sources}) == len(sources)


def test_every_source_has_terms_evidence():
    for source in load_sources():
        assert source.status in ALLOWED_STATUSES
        assert source.terms_url.startswith("https://")
        assert source.terms_checked_on  # ISO date, checked by hand
        assert source.notes.strip()


def test_pilot_is_at_most_three_sources():
    # Blueprint rule: Discover pilots with up to 3 permitted sources.
    assert len(pilot_sources()) <= 3


def test_unpermitted_sources_are_not_fetchable():
    for source in load_sources():
        if source.status in {"avoid", "needs_permission", "link_only"}:
            assert not source.fetchable
