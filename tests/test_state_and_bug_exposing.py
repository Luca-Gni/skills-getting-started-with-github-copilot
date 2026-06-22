import pytest


def test_state_is_reset_between_tests_by_fixture(client):
    # Arrange
    email = "isolation.one@mergington.edu"
    signup_endpoint = f"/activities/Chess Club/signup?email={email}"
    activities_endpoint = "/activities"

    # Act
    response = client.post(signup_endpoint)
    payload = client.get(activities_endpoint).json()

    # Assert
    assert response.status_code == 200
    assert email in payload["Chess Club"]["participants"]


def test_state_starts_clean_for_each_test(client):
    # Arrange
    endpoint = "/activities"

    # Act
    payload = client.get(endpoint).json()

    # Assert
    assert payload["Chess Club"]["participants"] == [
        "michael@mergington.edu",
        "daniel@mergington.edu",
    ]


@pytest.mark.xfail(
    reason="Backend does not enforce max_participants yet",
    strict=True,
)
def test_signup_should_fail_when_activity_is_full(client):
    # Arrange
    base_email = "capacity{index}@mergington.edu"
    signup_endpoint_template = "/activities/Basketball Team/signup?email={email}"
    overflow_endpoint = "/activities/Basketball Team/signup?email=overflow@mergington.edu"

    # Act
    # Basketball Team starts with 1 participant and max 15.
    for index in range(2, 16):
        email = base_email.format(index=index)
        response = client.post(signup_endpoint_template.format(email=email))
        assert response.status_code == 200

    overflow_response = client.post(overflow_endpoint)

    # Assert
    assert overflow_response.status_code == 400
    assert overflow_response.json()["detail"] == "Activity is full"


@pytest.mark.xfail(
    reason="Backend accepts empty email and should validate input",
    strict=True,
)
def test_signup_should_fail_with_empty_email(client):
    # Arrange
    endpoint = "/activities/Chess Club/signup?email="

    # Act
    response = client.post(endpoint)

    # Assert
    assert response.status_code == 400
