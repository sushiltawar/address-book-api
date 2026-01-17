def test_get_address_by_id_success(client, mock_address):
    """
    Verify that an existing address can be fetched by its ID.

    Expected:
    - HTTP 200 OK
    - Response contains the correct address data
    """
    response = client.get(f"/addresses/{mock_address.id}")

    assert response.status_code == 200
    data = response.json()

    assert data["id"] == mock_address.id
    assert data["name"] == "Mock Address"


def test_get_address_by_id_not_found(client):
    """
    Verify that requesting a non-existent address returns 404.

    Expected:
    - HTTP 404 Not Found
    - Error message indicating address not found
    """
    response = client.get("/addresses/99999")

    assert response.status_code == 404
    assert response.json()["detail"] == "Address not found"


def test_create_address_success(client):
    """
    Verify that a new address can be created successfully.

    Expected:
    - HTTP 201 Created
    - Response contains the created address with an ID
    """
    response = client.post(
        "/addresses/",
        json={
            "name": "New Address",
            "street": "MG Road",
            "city": "Mumbai",
            "latitude": 19.0760,
            "longitude": 72.8777,
        },
    )

    assert response.status_code == 201
    data = response.json()

    assert data["name"] == "New Address"
    assert data["street"] == "MG Road"
    assert data["city"] == "Mumbai"
    assert "id" in data


def test_create_address_validation_error(client):
    """
    Verify that invalid address data fails validation.

    Expected:
    - HTTP 422 Unprocessable Entity
    """
    response = client.post(
        "/addresses/",
        json={
            "name": "",
            "latitude": 200,
            "longitude": 300,
        },
    )

    assert response.status_code == 422


def test_get_all_addresses(client, mock_address):
    """
    Verify that all addresses can be retrieved.

    Expected:
    - HTTP 200 OK
    - Response is a list containing at least one address
    """
    response = client.get("/addresses/")

    assert response.status_code == 200
    data = response.json()

    assert isinstance(data, list)
    assert len(data) >= 1


def test_get_nearby_addresses_success(client, mock_address):
    """
    Verify that nearby addresses are returned within a given radius.

    Expected:
    - HTTP 200 OK
    - Response contains at least one nearby address
    """
    response = client.get(
        "/addresses/nearby/",
        params={
            "latitude": 18.5204,
            "longitude": 73.8567,
            "distance_km": 5,
        },
    )

    assert response.status_code == 200
    data = response.json()

    assert isinstance(data, list)
    assert len(data) >= 1


def test_get_nearby_addresses_invalid_distance(client):
    """
    Verify that invalid distance values are rejected.

    Expected:
    - HTTP 400 Bad Request
    - Proper error message
    """
    response = client.get(
        "/addresses/nearby/",
        params={
            "latitude": 18.5204,
            "longitude": 73.8567,
            "distance_km": 0,
        },
    )

    assert response.status_code == 400
    assert response.json()["detail"] == "Distance must be greater than zero"


def test_update_address_success(client, mock_address):
    """
    Verify that an existing address can be updated.

    Expected:
    - HTTP 200 OK
    - Updated values returned in response
    """
    response = client.put(
        f"/addresses/{mock_address.id}",
        json={
            "name": "Updated Address",
            "street": "Updated Street",
            "city": "Updated City",
            "latitude": 18.6,
            "longitude": 73.9,
        },
    )

    assert response.status_code == 200
    data = response.json()

    assert data["name"] == "Updated Address"
    assert data["street"] == "Updated Street"
    assert data["city"] == "Updated City"


def test_update_address_not_found(client):
    """
    Verify that updating a non-existent address returns 404.

    Expected:
    - HTTP 404 Not Found
    """
    response = client.put(
        "/addresses/99999",
        json={
            "name": "Updated",
            "street": "Street",
            "city": "City",
            "latitude": 10,
            "longitude": 10,
        },
    )

    assert response.status_code == 404
    assert response.json()["detail"] == "Address not found"


def test_delete_address_success(client, mock_address):
    """
    Verify that an existing address can be deleted.

    Expected:
    - HTTP 204 No Content
    """
    response = client.delete(f"/addresses/{mock_address.id}")

    assert response.status_code == 204


def test_delete_address_not_found(client):
    """
    Verify that deleting a non-existent address returns 404.

    Expected:
    - HTTP 404 Not Found
    """
    response = client.delete("/addresses/99999")

    assert response.status_code == 404
    assert response.json()["detail"] == "Address not found"
