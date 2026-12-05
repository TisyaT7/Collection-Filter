import time

import requests

URL = "http://127.0.0.1:5002/filter"

results = []

def check(label, passed):
    results.append(passed)
    print(f"{'PASS' if passed else 'FAIL'} - {label}\n")


def makeItems(counts):
    items = []
    for category, count in counts.items():
        for i in range(count):
            items.append({"name": f"{category}{i + 1}", "category": category})
    return items

def sendRequest(items, categories):
    response = requests.post(URL, json={"items": items, "categories": categories})
    returned = response.json()["items"]

    print(f"request: POST {URL} with {len(items)} items, categories {categories}")
    if len(returned) <= 12:
        print(f"recieved: {response.status_code} {[item['name'] for item in returned]}")
    else:
        print(f"recieved: {response.status_code} {len(returned)} items")

    return response

def storyOne():
    print("Filter By Category")
    items = makeItems({"Animals": 5, "Plants": 5})
    r = sendRequest(items, ["Animals"])
    returned = r.json()["items"]
    check("10 items where 5 are Animals returns 200 and only those 5 items",
          r.status_code == 200 and len(returned) == 5
          and all(item["category"] == "Animals" for item in returned))

    bigList = makeItems({"Animals": 500, "Plants": 500})
    start = time.time()
    r = sendRequest(bigList, ["Animals"])
    milliseconds = (time.time() - start) * 1000
    check(f"Filtering 1000 items responds in under 500 ms ({milliseconds:.0f} ms)",
        r.status_code == 200 and milliseconds < 500)


def storyTwo():
    print("Filter By Several Categories")
    items = makeItems({"A": 2, "B": 2, "C": 2})
    r = sendRequest(items, ["A", "B"])
    returned = r.json()["items"]
    check("Items in A, B, C filtered by A and B returns only items in A or B",
          r.status_code == 200 and len(returned) == 4
          and {item["category"] for item in returned} == {"A", "B"})

    upper = sendRequest(items, ["A"]).json()["items"]
    lower = sendRequest(items, ["a"]).json()["items"]
    check("Capitalization is ignored: 'A' and 'a' return the same items",
          upper == lower and len(upper) == 2)



def main():
    storyOne()
    storyTwo()

    print(f"{sum(results)} of {len(results)} Checks Passed")


if __name__ == "__main__":
    try:
        main()
    except requests.ConnectionError:
        print("Could not reach service. Start it first with: python app.py")
        exit()