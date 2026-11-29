import pytest

from week01.metrics import (
    analyze_sprint_velocity,
    analyze_team_metrics,
)


def test_analyze_team_metrics():
    team_metrics = analyze_team_metrics([4, 6, 3, 8, 5])

    assert team_metrics["total_tasks"] == 5
    assert team_metrics["average"] == 5.2
    assert team_metrics["minimum"] == 3
    assert team_metrics["maximum"] == 8

@pytest.mark.parametrize(
    "velocities, expected",
    [
        ([24, 30, 27, 35, 29], {"total_sprints": 5,
                                "average_velocity": 29.0,
                                "highest_velocity": 35,
                                "lowest_velocity": 24,
                                "total_points": 145}),
        ([34, 30, 27, 35, 29], {"total_sprints": 5,
                                "average_velocity": 31.0,
                                "highest_velocity": 35,
                                "lowest_velocity": 27,
                                "total_points": 155}),
        ([20, 24, 30, 27, 35, 29], {"total_sprints": 6,
                                "average_velocity": 27.5,
                                "highest_velocity": 35,
                                "lowest_velocity": 20,
                                "total_points": 165}),
        ([34], {"total_sprints": 1,
                "average_velocity": 34.0,
                "highest_velocity": 34,
                "lowest_velocity": 34,
                "total_points": 34}),
    ],
)
def test_analyze_sprint_velocity(velocities, expected):
    assert analyze_sprint_velocity(velocities) == expected

def test_analyze_sprint_velocity_with_empty_list():
    with pytest.raises(ValueError, match="At least one value is required"):
        analyze_sprint_velocity([])

