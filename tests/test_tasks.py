
def test_home(client):
    response = client.get("/")

    assert response.status_code == 200
    assert response.json()["status"] == "running"


def test_health_check(client):
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_create_task(client):
    response = client.post(
        "/tasks",
        json={
            "title": "Learn Pytest",
            "description": "Write automated API tests"
        }
    )

    assert response.status_code == 200
    assert response.json()["task"]["title"] == "Learn Pytest"


def test_get_tasks(client):
    client.post(
        "/tasks",
        json={"title": "Learn Docker"}
    )

    response = client.get("/tasks")

    assert response.status_code == 200
    assert response.json()["total_tasks"] == 1
    assert response.json()["tasks"][0]["title"] == "Learn Docker"


def test_get_task_by_id(client):
    create_response = client.post(
        "/tasks",
        json={"title": "Learn SQL"}
    )

    task_id = create_response.json()["task"]["id"]

    response = client.get(f"/tasks/{task_id}")

    assert response.status_code == 200
    assert response.json()["title"] == "Learn SQL"


def test_get_nonexistent_task(client):
    response = client.get("/tasks/999")

    assert response.status_code == 404


def test_update_task(client):
    create_response = client.post(
        "/tasks",
        json={"title": "Old Title"}
    )

    task_id = create_response.json()["task"]["id"]

    response = client.put(
        f"/tasks/{task_id}",
        json={
            "title": "Updated Title",
            "description": "Updated description"
        }
    )

    assert response.status_code == 200
    assert response.json()["task"]["title"] == "Updated Title"


def test_delete_task(client):
    create_response = client.post(
        "/tasks",
        json={"title": "Task to Delete"}
    )

    task_id = create_response.json()["task"]["id"]

    response = client.delete(f"/tasks/{task_id}")

    assert response.status_code == 200

    get_response = client.get(f"/tasks/{task_id}")
    assert get_response.status_code == 404



def test_create_task_without_title(client):
    response = client.post(
        "/tasks",
        json={"description": "Task without a title"}
    )

    assert response.status_code == 422


def test_update_nonexistent_task(client):
    response = client.put(
        "/tasks/999",
        json={
            "title": "Updated Task",
            "description": "This task does not exist"
        }
    )

    assert response.status_code == 404


def test_delete_nonexistent_task(client):
    response = client.delete("/tasks/999")

    assert response.status_code == 404

