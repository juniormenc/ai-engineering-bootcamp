def analyze_team_metrics(
    resolution_times: list[float]
) -> dict[str, int | float]:
    """
        Calculate key team time metrics.

        Args:
            resolution_times: A list of task resolution times.

        Returns:
            A dictionary containing time team metrics.

        Raises:
            ValueError: If the input list is empty.
    """

    if not resolution_times:
        raise ValueError("At least one value is required")

    total_tasks = len(resolution_times)
    average = sum(resolution_times) / total_tasks
    minimum = min(resolution_times)
    maximum = max(resolution_times)

    metrics = {
        "total_tasks": total_tasks,
        "average": average,
        "minimum": minimum,
        "maximum": maximum
    }

    return metrics

def analyze_sprint_velocity(
    velocities: list[float]
) -> dict[str, int | float]:
    """
    Calculate key sprint velocity metrics.

    Args:
        velocities: Story points completed per sprint.

    Returns:
        A dictionary containing sprint velocity metrics.

    Raises:
        ValueError: If the input list is empty.
    """

    if not velocities:
        raise ValueError("At least one value is required")

    total_sprints = len(velocities)
    total_points = sum(velocities)
    average_velocity = total_points / total_sprints
    highest_velocity = max(velocities)
    lowest_velocity = min(velocities)

    metrics = {
        "total_sprints": total_sprints,
        "average_velocity": average_velocity,
        "highest_velocity": highest_velocity,
        "lowest_velocity": lowest_velocity,
        "total_points": total_points
    }
    return metrics

def get_completed_stories(
    stories: list[dict[str, int | float]]
) -> dict[str, int | float]:
    """Backlog of stories done

    Args:
        stories: backlog of stories.

    Returns:
        A dictionary containing stories information.
    
    Raises:
        ValueError: If the input list is empty.
    """

    if not stories:
        raise ValueError("At least one value is required")
    
    # Dictionary Comprehension
    stories_done = {
        story["id"]: {
            "title": story["title"],
            "points": story["points"],
        }
        for story in stories if story["status"] == "Done"
    }

    return stories_done

def get_story_titles(
    stories: list[dict[str, int | float]]
) -> list[str]:
    """Name of stories

    Args:
        stories: backlog of stories.

    Returns:
        A list containing name of stories.
    
    Raises:
        ValueError: If the input list is empty.
    """

    if not stories:
        raise ValueError("At least one value is required")
    
    # List Comprehension
    stories_title = {
        story["title"] for story in stories
    }

    return stories_title

