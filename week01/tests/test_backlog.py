import pytest

from week01.backlog import (
    UserStory,
    get_completed_stories,
    get_story_points_mapping,
    get_story_titles,
    get_total_completed_points,
    get_unique_statuses,
)


@pytest.fixture
def sample_stories() -> list[UserStory]:
    return [
                {
                    "id": "US-001",
                    "title": "User login",
                    "points": 5,
                    "status": "Done"
                },
                {
                    "id": "US-002",
                    "title": "Password recovery",
                    "points": 3,
                    "status": "In Progress"
                },
                {
                    "id": "US-003",
                    "title": "User registration",
                    "points": 8,
                    "status": "Done"
                },
                {
                    "id": "US-004",
                    "title": "Payment integration",
                    "points": 13,
                    "status": "To Do"
                }
            ]

def test_get_completed_stories(sample_stories):
    assert get_completed_stories(sample_stories) == [
        {
            'id': 'US-001',
            'title': 'User login',
            'points': 5,
            'status': 'Done'
        },
        {
            'id': 'US-003',
            'title': 'User registration',
            'points': 8,
            'status': 'Done'
        }
    ]

def test_get_completed_stories_with_empty_list():
    assert get_completed_stories([]) == []

def test_get_story_points_mapping(sample_stories):
    assert get_story_points_mapping(sample_stories) == {
        'US-001': 5,
        'US-002': 3,
        'US-003': 8,
        'US-004': 13,
    }

def test_get_story_points_mapping_with_empty_list():
    assert get_story_points_mapping([]) == {}

def test_get_story_titles(sample_stories):
    assert get_story_titles(sample_stories) == [
        'User login',
        'Password recovery',
        'User registration',
        'Payment integration'
    ]

def test_get_story_titles_with_empty_list():
    assert get_story_titles([]) == []

def test_get_total_completed_points(sample_stories):
    assert get_total_completed_points(sample_stories) == 13

def test_get_total_completed_points_with_empty_list():
    assert get_total_completed_points([]) == 0

def test_get_unique_statuses(sample_stories):
    assert get_unique_statuses(sample_stories) == {
        'Done',
        'To Do',
        'In Progress'
    }

def test_get_unique_statuses_with_empty_list():
    assert get_unique_statuses([]) == set()



