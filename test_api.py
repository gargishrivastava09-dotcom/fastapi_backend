"""Command-line test. Start the server first, then run: python test_api.py"""
import json
import sys
import urllib.error
import urllib.request

BASE = "http://127.0.0.1:8000"


def call(method, path, body=None):
    data = json.dumps(body).encode() if body is not None else None
    request = urllib.request.Request(
        BASE + path, data=data, method=method,
        headers={"Content-Type": "application/json"},
    )
    try:
        with urllib.request.urlopen(request) as response:
            return response.status, json.load(response)
    except urllib.error.HTTPError as error:
        return error.code, json.load(error)


def check(name, expected, result):
    status, body = result
    passed = status == expected
    print(f"{'PASS' if passed else 'FAIL'} | {name} | expected {expected}, got {status}")
    print(f"       {body}")
    return passed


def main():
    created = call("POST", "/quests", {"title": "Find the key", "hearts": 2})
    results = [check("Create valid quest", 201, created)]

    if created[0] == 201:
        quest_id = created[1]["quest"]["id"]
        results.append(check("Get existing quest", 200, call("GET", f"/quests/{quest_id}")))

    results.append(check("Reject hearts = 0", 422,
                         call("POST", "/quests", {"title": "Too few", "hearts": 0})))
    results.append(check("Reject hearts = 4", 422,
                         call("POST", "/quests", {"title": "Too many", "hearts": 4})))
    results.append(check("Unknown ID", 404, call("GET", "/quests/9999")))

    print(f"\n{sum(results)}/{len(results)} tests passed")
    sys.exit(0 if all(results) else 1)


if __name__ == "__main__":
    try:
        main()
    except urllib.error.URLError:
        print("Server is not running. Start it with: python -m uvicorn main:app --reload")
        sys.exit(1)
