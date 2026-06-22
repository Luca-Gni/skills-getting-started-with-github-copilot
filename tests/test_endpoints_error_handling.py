def test_signup_fails_when_activity_does_not_exist(client):
    # Arrange
    endpoint = "/activities/Not A Real Activity/signup?email=test@mergington.edu"

    # Act
    response = client.post(endpoint)

    # Assert
    assert response.status_code == 404
    assert response.json()["detail"] == "Activity not found"


def test_signup_fails_for_duplicate_participant(client):
    # Arrange
    endpoint = "/activities/Chess Club/signup?email=michael@mergington.edu"

    # Act
    response = client.post(endpoint)

    # Assert
    assert response.status_code == 400
    assert response.json()["detail"] == "Student already signed up"


def test_unregister_fails_when_activity_does_not_exist(client):
    # Arrange
    endpoint = "/activities/Not A Real Activity/unregister?email=test@mergington.edu"

    # Act
    response = client.post(endpoint)

    # Assert
    assert response.status_code == 404
    assert response.json()["detail"] == "Activity not found"


def test_unregister_fails_when_student_not_in_activity(client):
    # Arrange
    endpoint = "/activities/Chess Club/unregister?email=ghost@mergington.edu"

    # Act
    response = client.post(endpoint)

    # Assert
    assert response.status_code == 404
    assert response.json()["detail"] == "Student not found in this activity"
