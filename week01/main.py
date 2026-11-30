from week01.backlog import (
    get_completed_stories,
    get_story_points_mapping,
    get_story_titles,
    get_total_completed_points,
    get_unique_statuses,
)
from week01.metrics import (
    analyze_sprint_velocity,
    analyze_team_metrics,
)


def main() -> None:
    resolution_times = [4, 6, 3, 8, 5]
    team_metrics = analyze_team_metrics(resolution_times)
    print(team_metrics)

    velocities = [24, 30, 27, 35, 29]
    sprint_metrics = analyze_sprint_velocity(velocities)
    print(sprint_metrics)

    stories = [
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
    completed_stories = get_completed_stories(stories)
    print(completed_stories)

    story_titles = get_story_titles(stories)
    print(story_titles)

    total_completed_points = get_total_completed_points(stories)
    print(total_completed_points)

    unique_statuses = get_unique_statuses(stories)
    print(unique_statuses)

    story_points_mapping = get_story_points_mapping(stories)
    print(story_points_mapping)


if __name__ == "__main__":
    main()

