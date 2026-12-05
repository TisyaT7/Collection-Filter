# Collection-Filter

## Description

Takes a list of items and categories (1 or more) and returns only the items within those categories

## Running the Service
```bash
pip install -r requirements.txt
python app.py
```

The service runs at http://127.0.0.1:5002 (same address as `localhost`).
**It must be running before any requests are sent**

## Requesting Data

Sent an HTTP POST request to http://127.0.0.1:5002/filter with a JSON body

| Field       | Required | Description                                                            |
|-------------|----------|------------------------------------------------------------------------|
| `items`     |  yes     | 	List of objects to filter. Items without a text category are left out |
| `categories`|  yes     | Subject within a category                                              |

Capitalization and extra spaces around categories are ignored.

**Example Call: Keep Only Reptiles**
```python
import requests

items = [
    {"species": "Arctic Fox", "category": "Mammal"},
    {"species": "Leopard Gecko", "category": "Reptile"}
]

response = requests.post("http://127.0.0.1:5002/filter", json={"items": items, "categories": ["Reptile"]})
```

## Receiving Data

The service replies over the same HTTP request with JSON and a status code

| Status Code | Description                         | Example                                                          |
|-------------|-------------------------------------|------------------------------------------------------------------|
| 200         |  The list was filtered              | {"items": [{"species": "Leopard Gecko", "category": "Reptile"}]} |
| 200         |  Nothing matched                    | {"items": []}                                                    |
| 400         |  `items` or `categories` is invalid | {"error": "items and categories must be provided as lists"}      |

**Example Call**

```python
if response.status_code == 200:
    for item in response.json()["items"]:
        print(item["species"])
else:
    print(response.json()["error"])
```

## Test Program

`test.py` sends requests to the service (`app.py`) and checks the responses.

Start the service in one terminal and run the program in a second terminal:

```bash
python test.py
```