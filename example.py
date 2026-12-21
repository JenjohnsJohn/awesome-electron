def title_request(message):
    if type(message) is not dict or set(message) != {"title"}:
        return None
    title = message["title"]
    if isinstance(title, str) and 1 <= len(title.strip()) <= 80:
        return title.strip()


if __name__ == "__main__":
    assert title_request({"title":" Tea "}) == "Tea"
    assert title_request({"title":23}) is None
    assert title_request({"title":"a","extra":1}) is None
    print("All examples passed")
