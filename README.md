# Awesome Electron

Separate document commands from generic IPC messages.

## Decision

An explicit method for each document action makes payloads predictable. A generic message bus needs additional routing rules. Keep the exposed surface narrow and validate within the receiving process.

## Reading path

1. [Map IPC flows](https://www.electronjs.org/docs/latest/tutorial/ipc)
2. [Study isolated contexts](https://www.electronjs.org/docs/latest/tutorial/context-isolation)
3. [Define the exposed API](https://www.electronjs.org/docs/latest/api/context-bridge)

## Reproduce the example

Run `python3 example.py` with Python 3.11 or later. Each assertion below runs offline. A successful run prints `All examples passed`.

```python
def title_request(message):
    if type(message) is not dict or set(message) != {"title"}:
        return None
    title = message["title"]
    if isinstance(title, str) and 1 <= len(title.strip()) <= 80:
        return title.strip()

assert title_request({"title":" Tea "}) == "Tea"
assert title_request({"title":23}) is None
assert title_request({"title":"a","extra":1}) is None
```

## Limitations

Models only a message shape. A real application must also verify the sender and enforce access rules. CI checks the Python reference behavior only. External pages and framework integrations require separate verification.

[Contribute](CONTRIBUTING.md) · [Security](SECURITY.md) · [MIT](LICENSE)
