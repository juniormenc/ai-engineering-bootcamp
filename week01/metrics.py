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





