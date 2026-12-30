"""Check a 21st canvas write from stdin. This is not an HTML security check."""

from decimal import Decimal, InvalidOperation
from html.parser import HTMLParser
import json
import re
import sys


BOARD_NAME = re.compile(r"[A-Za-z0-9_-]+")
DOCTYPE = re.compile(
    r"doctype\s+html(?:\s+(?:public\s+(?:\"[^\"]*\"|'[^']*')"
    r"(?:\s+(?:\"[^\"]*\"|'[^']*'))?|system\s+(?:\"[^\"]*\"|'[^']*')))?\s*",
    re.IGNORECASE,
)
CANVAS_FIELDS = {"type", "title", "boards", "share", "context", "project", "variants"}
BOARD_FIELDS = {"name", "html", "title", "w", "h"}
HTML_ERROR = "board html requires an explicit doctype, html and body in document order"


class GuardError(Exception):
    pass


def require(condition, message):
    if not condition:
        raise GuardError(message)


class DocumentShell(HTMLParser):
    CDATA_CONTENT_ELEMENTS = (
        "script", "style", "title", "textarea", "xmp", "iframe", "noembed", "noframes", "noscript",
    )
    SHELL = ("doctype", "html", "body", "/body", "/html")
    HEAD = {"head", "base", "basefont", "bgsound", "link", "meta", "noframes",
            "script", "style", "title", "noscript", "template"}

    def __init__(self):
        super().__init__()
        self.step = 0
        self.templates = 0

    def advance(self, marker):
        require(self.step < len(self.SHELL) and self.SHELL[self.step] == marker, HTML_ERROR)
        self.step += 1

    def handle_decl(self, decl):
        if not self.templates:
            require(DOCTYPE.fullmatch(decl), HTML_ERROR)
            self.advance("doctype")

    def handle_starttag(self, tag, attrs):
        if self.templates:
            if tag == "template":
                self.templates += 1
        elif tag in ("html", "body"):
            self.advance(tag)
        else:
            require(self.step == 3 or self.step == 2 and tag in self.HEAD, HTML_ERROR)
            if tag == "template":
                self.templates = 1

    def handle_startendtag(self, tag, attrs):
        require(tag not in self.CDATA_CONTENT_ELEMENTS, HTML_ERROR)
        if not self.templates:
            require(tag not in ("html", "body", "template"), HTML_ERROR)
            self.handle_starttag(tag, attrs)

    def handle_endtag(self, tag):
        if self.templates:
            if tag == "template":
                self.templates -= 1
        elif tag in ("html", "body"):
            self.advance("/" + tag)
        else:
            require(self.step == 3 or self.step == 2 and tag in self.HEAD, HTML_ERROR)

    def handle_data(self, data):
        if data.strip():
            require(self.templates or self.step == 3 or self.step == 2 and self.cdata_elem,
                    HTML_ERROR)


def validate_html(document):
    require(isinstance(document, str), HTML_ERROR)
    parser = DocumentShell()
    try:
        parser.feed(document)
        parser.close()
    except AssertionError:
        raise GuardError(HTML_ERROR) from None
    require(parser.step == len(parser.SHELL), HTML_ERROR)


def valid_name(name):
    return isinstance(name, str) and BOARD_NAME.fullmatch(name) is not None


def validate_boards(boards, editing):
    require(isinstance(boards, list) and 1 <= len(boards) <= 12, "expected 1 to 12 boards")
    names = set()
    for board in boards:
        require(isinstance(board, dict), "board must be an object")
        require(board.keys() <= BOARD_FIELDS, "board has an unsupported field")
        name = board.get("name")
        require(valid_name(name), "board name must use letters, digits, hyphens or underscores")
        require(name not in names, "duplicate board name")
        names.add(name)
        require("title" not in board or isinstance(board["title"], str), "board title must be a string")
        for dimension in ("w", "h"):
            if dimension in board:
                value = board[dimension]
                require(type(value) is int and value > 0, "board w and h must be positive integers")
        document = board.get("html")
        require(isinstance(document, str) and document.strip(), "board html is missing")
        if not editing:
            validate_html(document)


def validate_canvas(canvas, editing):
    require(isinstance(canvas, dict), "canvas payload and snapshot must be objects")
    fields = CANVAS_FIELDS | {"id", "version"} if editing else CANVAS_FIELDS
    require(canvas.keys() <= fields, "canvas has an unsupported field")
    require(canvas.get("type", "canvas") == "canvas", "type must be canvas")
    require(canvas.get("share", "team") in ("team", "link"), "share must be team or link")
    for key, expected in (("title", str), ("context", dict), ("project", str), ("variants", bool)):
        require(key not in canvas or isinstance(canvas[key], expected), "invalid canvas " + key)
    if editing:
        identifier = canvas.get("id")
        require(isinstance(identifier, str) and identifier.strip(), "id must be a nonblank string")
        require(type(canvas.get("version")) is int, "version must be an integer")
    else:
        require(canvas.get("title", "").strip(), "new canvas requires a nonblank title")
    validate_boards(canvas.get("boards"), editing)


def same_json(left, right):
    if type(left) is not type(right):
        return False
    if isinstance(left, dict):
        return left.keys() == right.keys() and all(same_json(value, right[key]) for key, value in left.items())
    if isinstance(left, list):
        return len(left) == len(right) and all(same_json(a, b) for a, b in zip(left, right))
    return left == right


def without(obj, key):
    return {name: value for name, value in obj.items() if name != key}


def validate_edit(before, names, payload):
    validate_canvas(before, editing=True)
    for key in ("id", "version"):
        require(before[key] == payload[key], "canvas " + key + " changed")
    require(same_json(without(before, "boards"), without(payload, "boards")), "canvas metadata changed")
    previous_boards = before["boards"]
    current_boards = payload["boards"]
    previous_names = [board["name"] for board in previous_boards]
    require(previous_names == [board["name"] for board in current_boards], "board names or order changed")
    require(isinstance(names, list) and 1 <= len(names) <= len(previous_names), "invalid edit selection")
    require(all(valid_name(name) for name in names), "invalid edit name")
    allowed = set(names)
    require(len(allowed) == len(names) and allowed <= set(previous_names), "duplicate or unknown edit name")
    changed = 0
    for previous, current in zip(previous_boards, current_boards):
        require(without(previous, "html") == without(current, "html"), "board metadata changed")
        if previous["html"] != current["html"]:
            require(current["name"] in allowed, "board html changed outside the edit selection")
            validate_html(current["html"])
            changed += 1
    return f"Canvas edit valid: {len(current_boards)} board(s), {changed} changed"


def validate(request, allow_link):
    require(isinstance(request, dict), "expected a canvas request envelope")
    editing = "before" in request
    if editing:
        require("inventory" in request, "edit requires a separately verified board inventory")
    fields = {"before", "edit", "payload", "inventory"} if editing else {"payload"}
    require(request.keys() == fields, "invalid canvas request envelope fields")
    payload = request["payload"]
    validate_canvas(payload, editing)
    if editing:
        require(request["inventory"] == [b["name"] for b in payload["boards"]],
                "board names or order differ from the independent inventory")
        return validate_edit(request["before"], request["edit"], payload)
    require(payload.get("share") != "link" or allow_link, "new link sharing requires --allow-link")
    return f"Canvas creation valid: {len(payload['boards'])} board(s)"


def unique_object(pairs):
    result = {}
    for key, value in pairs:
        require(key not in result, "duplicate JSON key")
        result[key] = value
    return result


def invalid_constant(_):
    raise GuardError("invalid JSON number")


def main(args):
    try:
        require(args in ([], ["--allow-link"]), "invalid arguments; only --allow-link is accepted")
        try:
            request = json.loads(sys.stdin.buffer.read().decode("utf-8"), object_pairs_hook=unique_object,
                                 parse_float=Decimal, parse_constant=invalid_constant)
        except (OSError, ValueError, InvalidOperation, RecursionError):
            raise GuardError("invalid or excessively nested JSON input") from None
        print(validate(request, allow_link=bool(args)))
        return 0
    except RecursionError:
        print("Error: excessively nested JSON input", file=sys.stderr)
    except GuardError as error:
        print(f"Error: {error}", file=sys.stderr)
    return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
