from typing import TypedDict


class UserStory(TypedDict):
    id: str
    title: str
    points: int
    status: str


def get_completed_stories(
    stories: list[UserStory]
) -> list[UserStory]:
    """
    Backlog of stories done

    Args:
        stories: backlog of stories.

    Returns:
        A list of completed user stories.
    """
    # List Comprehension
    stories_done = [
        story for story in stories if story["status"] == "Done"
    ]

    return stories_done

def get_story_titles(
    stories: list[UserStory]
) -> list[str]:
    """
    Name of stories

    Args:
        stories: backlog of stories.

    Returns:
        A list containing name of stories.
    """
    # List Comprehension
    stories_title = [
        story["title"] for story in stories
    ]

    return stories_title

def get_total_completed_points(
    stories: list[UserStory]
) -> int:
    """
    Total points of completed stories

    Args:
        stories: backlog of stories.

    Returns:
        Total points from completed stories.
    """

    total_points = sum(
        story["points"] for story in stories if story["status"] == "Done"
    )

    return total_points

def get_unique_statuses(
    stories: list[UserStory]
) -> set[str]:
    """
    Unique Statuses

    Args:
        stories: backlog of stories.

    Returns:
        A set of unique statuses.
    """
    unique_statuses = {
            story["status"] for story in stories
    }

    return unique_statuses

def get_story_points_mapping(
    stories: list[UserStory]
) -> dict[str, int]:
    """
    Story points Mapping

    Args:
        stories: backlog of stories.

    Returns:
        A dictionary containing ids and story points.
    """
    story_points_mapping = {
        story["id"]: story["points"] for story in stories
    }

    return story_points_mapping

