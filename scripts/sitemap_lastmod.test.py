#!/usr/bin/env python3
"""lastmod stays put unless the page itself changed."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from apply_seo_geo import choose_lastmod  # noqa: E402

TODAY = "2026-12-15"


def test_unchanged_page_keeps_previous_date():
    assert choose_lastmod(None, None, "2026-12-12", TODAY) == "2026-12-12"


def test_git_date_beats_a_sync_day_stamp():
    # A Centris sync had written 2026-12-14 on every URL. The file's own
    # commit is older, so the generator returns that date, not today.
    assert choose_lastmod(None, "2026-12-13", "2026-12-14", TODAY) == "2026-12-13"


def test_article_date_beats_a_later_link_commit():
    assert choose_lastmod("2026-12-12", "2026-12-15", "2026-12-14", TODAY) == "2026-12-12"


def test_today_only_when_the_url_is_new():
    assert choose_lastmod(None, None, None, TODAY) == TODAY


if __name__ == "__main__":
    test_unchanged_page_keeps_previous_date()
    test_git_date_beats_a_sync_day_stamp()
    test_article_date_beats_a_later_link_commit()
    test_today_only_when_the_url_is_new()
    print("sitemap lastmod tests ok")
