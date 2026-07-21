from fastapi.testclient import TestClient

from src.app import app, activities


client = TestClient(app)


def test_unregister_existing_participant():
    # Arrange
    activity_name = "Chess Club"
    email = "michael@mergington.edu"
    initial_participants = list(activities[activity_name]["participants"])

    # Act
    response = client.delete(
        f"/activities/{activity_name}/signup",
        params={"email": email},
    )

    # Assert
    assert response.status_code == 200
    assert response.json()["message"] == f"Removed {email} from {activity_name}"
    assert email not in activities[activity_name]["participants"]
    assert len(activities[activity_name]["participants"]) == len(initial_participants) - 1

    # Cleanup
    activities[activity_name]["participants"] = initial_participants
