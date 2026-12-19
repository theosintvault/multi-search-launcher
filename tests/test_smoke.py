from multi_search_launcher import MultiSearchLauncher


def test_categories_and_engines():
    launcher = MultiSearchLauncher()
    assert {"general", "specialized", "archives", "social"} <= set(launcher.list_search_categories())
    assert "google" in launcher.list_engines_by_category("general")


def test_empty_history_stats():
    stats = MultiSearchLauncher().get_search_stats()
    assert stats["total_searches_executed"] == 0
    assert stats["failure_rate"] == 0
