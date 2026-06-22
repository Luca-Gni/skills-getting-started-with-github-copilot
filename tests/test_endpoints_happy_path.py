def test_root_redirects_to_static_index(client):
    # Arrange
    endpoint = "/"

    # Act
    response = client.get(endpoint, follow_redirects=False)

    # Assert
    assert response.status_code in (302, 307)
    assert response.headers["location"] == "/static/index.html"


def test_get_activities_returns_expected_shape(client):
    # Arrange
    endpoint = "/activities"

    # Act
    response = client.get(endpoint)
    payload = response.json()

    # Assert
    assert response.status_code == 200
    assert isinstance(payload, dict)
    assert "Chess Club" in payload

    chess = payload["Chess Club"]
    assert set(chess.keys()) == {
        "description",
        "schedule",
        "max_participants",
        "participants",
    }
    assert isinstance(chess["participants"], list)


def test_signup_success_persists_in_activities(client):
    # Arrange
    email = "new.student@mergington.edu"
    signup_endpoint = f"/activities/Chess Club/signup?email={email}"
    activities_endpoint = "/activities"

    # Act
    signup_response = client.post(signup_endpoint)
    activities_response = client.get(activities_endpoint)

    # Assert
    assert signup_response.status_code == 200
    assert signup_response.json()["message"] == f"Signed up {email} for Chess Club"
    assert email in activities_response.json()["Chess Club"]["participants"]


def test_unregister_success_removes_participant(client):
    # Arrange
    email = "daniel@mergington.edu"
    unregister_endpoint = f"/activities/Chess Club/unregister?email={email}"
    activities_endpoint = "/activities"

    # Act
    unregister_response = client.post(unregister_endpoint)
    activities_response = client.get(activities_endpoint)

    # Assert
    assert unregister_response.status_code == 200
    assert unregister_response.json()["message"] == f"Removed {email} from Chess Club"
    assert email not in activities_response.json()["Chess Club"]["participants"]
