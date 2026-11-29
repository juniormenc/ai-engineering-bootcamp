from week01.metrics import (
    analyze_sprint_velocity,
    # analyze_team_metrics,
)


def main() -> None:
    # resolution_times = [4, 6, 3, 8, 5]
    # team_metrics = analyze_team_metrics(resolution_times)
    # print(team_metrics)

    velocities = [24, 30, 27, 35, 29]
    sprint_metrics = analyze_sprint_velocity(velocities)
    print(sprint_metrics)


if __name__ == "__main__":
    main()

