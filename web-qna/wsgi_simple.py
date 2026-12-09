from urllib.parse import parse_qs


def application(environ, start_response):
    query_string = environ.get("QUERY_STRING", "")
    get_params = parse_qs(query_string)


    try:
        content_length = int(environ.get("CONTENT_LENGTH") or 0)
    except ValueError:
        content_length = 0

    body = environ["wsgi.input"].read(content_length).decode("utf-8") if content_length > 0 else ""
    post_params = parse_qs(body)    


    lines = ["=== GET PARAMETERS ==="]
    if get_params:
        for k, v in get_params.items():
            lines.append(f"{k}: {v}")
    else:
        lines.append("None")

    lines.append("\n=== POST PARAMETERS ===")
    if post_params:
        for k, v in post_params.items():
            lines.append(f"{k}: {v}")
    else:
        lines.append("None")

    response_body = "\n".join(lines).encode("utf-8")

    status = "200 OK"
    headers = [
        ("Content-Type", "text/plain; charset=utf-8"),
        ("Content-Length", str(len(response_body))),
    ]
    start_response(status, headers)
    return [response_body]
