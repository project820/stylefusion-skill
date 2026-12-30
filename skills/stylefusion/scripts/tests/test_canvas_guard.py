import copy
import json
from pathlib import Path
import subprocess
import sys
import unittest


GUARD = Path(__file__).resolve().parents[1] / "canvas_guard.py"
PRIVATE = "synthetic-private-8492"


def html(text):
    return f"<!doctype html><html><body><p>{text}</p></body></html>"


def create():
    return {"payload": {"title": PRIVATE, "boards": [
        {"name": "home_1", "html": html(PRIVATE), "w": 390, "h": 844},
        {"name": "details-2", "html": html("Details"), "title": "Details"},
    ]}}


def edit():
    before = {"id": PRIVATE, "version": 7, "boards": create()["payload"]["boards"]}
    payload = copy.deepcopy(before)
    payload["boards"][0]["html"] = html("Updated")
    return {"before": before, "inventory": ["home_1", "details-2"], "edit": ["home_1"], "payload": payload}


class CanvasGuardTest(unittest.TestCase):
    def run_cli(self, request, *args):
        if isinstance(request, dict):
            request = json.dumps(request).encode()
        result = subprocess.run(
            [sys.executable, str(GUARD), *args], input=request,
            capture_output=True, timeout=5,
        )
        for forbidden in (PRIVATE.encode(), b"<!doctype", b"Traceback"):
            self.assertNotIn(forbidden, result.stdout + result.stderr)
        return result

    def accepts(self, request, summary, *args):
        result = self.run_cli(request, *args)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertFalse(result.stderr)
        self.assertIn(summary, result.stdout)

    def rejects(self, request, reason, *args):
        result = self.run_cli(request, *args)
        self.assertNotEqual(result.returncode, 0)
        self.assertFalse(result.stdout)
        self.assertIn(reason, result.stderr.lower())

    def test_create_accepts_default_type_and_optional_dimensions(self):
        self.accepts(create(), b"2 board")

    def test_create_accepts_twelve_boards_and_explicit_team_sharing(self):
        request = create()
        request["payload"].update(type="canvas", share="team", boards=[
            {"name": f"screen-{index}", "html": html("Content")} for index in range(12)
        ])
        self.accepts(request, b"12 board")

    def test_create_rejects_invalid_envelope_title_and_non_canvas_operations(self):
        for raw, reason in (
            (b"[]", b"envelope"), (b'{"payload":null}', b"payload"),
            (b'{"payload":{},"edit":[]}', b"envelope"),
        ):
            self.rejects(raw, reason)
        for key, value in (
            ("title", " "), ("title", 4), ("type", "component"), ("type", "video"),
            ("id", PRIVATE), ("version", 7), ("prompt", PRIVATE), ("html", True),
        ):
            with self.subTest(key=key):
                request = create()
                request["payload"][key] = value
                reason = b"field" if key not in ("title", "type") else key.encode()
                self.rejects(request, reason)
        request = create()
        del request["payload"]["title"]
        self.rejects(request, b"title")

    def test_create_requires_approval_for_link_sharing(self):
        request = create()
        request["payload"]["share"] = "link"
        self.rejects(request, b"--allow-link")
        self.accepts(request, b"2 board", "--allow-link")
        request["payload"]["share"] = ["team"]
        self.rejects(request, b"share", "--allow-link")

    def test_rejects_bad_json_without_echoing_input(self):
        for raw, reason in (
            (b'not JSON "' + PRIVATE.encode() + b'"', b"json"),
            (b"\xff", b"json"),
            (b'{"payload":{},"payload":{}}', b"duplicate"),
            (b'{"payload":{"boards":[{"name":"a","name":"b"}]}}', b"duplicate"),
            (b'{"payload":{"context":{"x":NaN}}}', b"json"),
            (b"[" * 1500 + b"]" * 1500, b"json"),
        ):
            with self.subTest(reason=reason, size=len(raw)):
                self.rejects(raw, reason)
        self.rejects(create(), b"argument", PRIVATE)

    def test_rejects_malformed_boards(self):
        for boards in ([], {}, [{}] * 13, [None]):
            with self.subTest(boards=boards):
                request = create()
                request["payload"]["boards"] = boards
                self.rejects(request, b"board")
        for key, value in (
            ("name", ""), ("name", "two words"), ("name", "unicode-한"),
            ("name", "details-2"), ("w", True), ("w", 0), ("h", -1), ("h", 1.0),
            ("title", []), ("html", None), (PRIVATE, "unknown field"),
        ):
            with self.subTest(key=key, value=value):
                request = create()
                request["payload"]["boards"][0][key] = value
                self.rejects(request, b"board")

    def test_requires_explicit_ordered_html_shell(self):
        for document in (
            "<p>Fragment</p>", html("x").replace("<!doctype html>", ""),
            html("x").replace("</body>", ""), html("x").replace("</html>", ""),
            "<!doctype html><html><script>'<body></body>'</script></html>",
            "<!doctype html><html><!-- <body></body> --></html>",
            "<!doctype html><html><title><body></body></title></html>",
            "<!doctype html><html><template><body></body></template></html>",
            "<!doctype html><html><body/></html>", html("x") + "trailing text",
            "<!doctype html><html><body></html></body>",
        ):
            with self.subTest(document=document):
                request = create()
                request["payload"]["boards"][0]["html"] = document
                self.rejects(request, b"html")

    def test_accepts_document_with_head_and_inline_css_and_js(self):
        request = create()
        request["payload"]["boards"][0]["html"] = (
            ' \n<!-- written locally -->\n<!DOCTYPE HTML>\n<HTML lang="en">'
            '<head><title>Preview</title><style>body { color: red; }</style></head>'
            '<BODY><script>const value = "</body>";</script></BODY></HTML>\n'
        )
        self.accepts(request, b"2 board")

    def test_edit_does_not_reformat_legacy_html(self):
        request = edit()
        for index in (0, 1):
            request["before"]["boards"][index]["html"] = "<!doctype html><html><body>Old"
        request["payload"]["boards"][1] = copy.deepcopy(request["before"]["boards"][1])
        self.accepts(request, b"1 changed")
        request["payload"]["boards"][0]["html"] = "<!doctype html><html><body>partial"
        self.rejects(request, b"html")
        for invalid in ("", " ", None, 4):
            with self.subTest(invalid=invalid):
                for side in ("before", "payload"):
                    request[side]["boards"][1]["html"] = invalid
                request["payload"]["boards"][0]["html"] = html("Replacement")
                self.rejects(request, b"html")

    def test_rejects_self_closing_raw_text_elements(self):
        for tag in ("style", "script", "textarea", "title"):
            with self.subTest(tag=tag):
                request = edit()
                request["payload"]["boards"][0]["html"] = (
                    f"<!doctype html><html><head><{tag}/></head><body>Ready</body></html>"
                )
                self.rejects(request, b"html")

    def test_edit_requires_separately_verified_inventory(self):
        request = edit()
        del request["inventory"]
        self.rejects(request, b"inventory")

    def test_independent_inventory_catches_joint_omission(self):
        request = edit()
        request["inventory"] = ["home_1","details-2"]
        self.accepts(request, b"1 changed")
        for side in ("before","payload"):
            request[side]["boards"] = request[side]["boards"][:1]
        self.rejects(request,b"inventory")
        for inventory in (None, 1, [], ["details-2","home_1"]):
            request = edit()
            request["inventory"] = inventory
            self.rejects(request, b"inventory")

    def test_edit_preserves_scope_and_allows_unchanged_link_sharing(self):
        request = edit()
        request["before"]["share"] = request["payload"]["share"] = "link"
        self.accepts(request, b"1 changed")

    def test_edit_rejects_identifier_or_version_mismatch(self):
        for key, value in (("id", "different"), ("id", ""), ("version", 8), ("version", 7.0)):
            with self.subTest(key=key, value=value):
                request = edit()
                request["payload"][key] = value
                self.rejects(request, key.encode())
        request = edit()
        for side in ("before", "payload"):
            request[side]["version"] = True
        self.rejects(request, b"version")

    def test_edit_rejects_lost_added_renamed_and_reordered_boards(self):
        first, second = edit()["payload"]["boards"]
        for boards in ([first], [first, second, {**second, "name": "third"}],
                       [first, {**second, "name": "renamed"}], [second, first]):
            with self.subTest(names=[board["name"] for board in boards]):
                request = edit()
                request["payload"]["boards"] = boards
                self.rejects(request, b"board")

    def test_edit_rejects_invalid_selection_or_non_target_html_change(self):
        for selection in ([], ["missing"], ["home_1", "home_1"], "home_1", [None]):
            with self.subTest(selection=selection):
                request = edit()
                request["edit"] = selection
                self.rejects(request, b"edit")
        request = edit()
        request["payload"]["boards"][1]["html"] += "\n"
        self.rejects(request, b"html")

    def test_edit_rejects_board_and_canvas_metadata_changes(self):
        for index, key, value in ((0, "w", 400), (0, "title", "Added"), (1, "title", "New")):
            with self.subTest(index=index, key=key):
                request = edit()
                request["payload"]["boards"][index][key] = value
                self.rejects(request, b"metadata")
        for key in ("w", "h"):
            request = edit()
            del request["payload"]["boards"][0][key]
            self.rejects(request, b"metadata")
        for key, value in (("title", PRIVATE), ("share", "link"), ("type", "canvas")):
            with self.subTest(key=key):
                request = edit()
                request["payload"][key] = value
                self.rejects(request, b"metadata", "--allow-link")
        request = edit()
        request["before"]["share"] = "team"
        self.rejects(request, b"metadata")

    def test_edit_rejects_metadata_changes_hidden_by_python_numeric_equality(self):
        for left, right in (("true", "1"), ("9007199254740992.0", "9007199254740993.0")):
            with self.subTest(left=left, right=right):
                request = edit()
                request["before"]["context"] = {"nested": ["value-before"]}
                request["payload"]["context"] = {"nested": ["value-after"]}
                raw = json.dumps(request).replace('"value-before"', left)
                raw = raw.replace('"value-after"', right)
                self.rejects(raw.encode(), b"metadata")


if __name__ == "__main__":
    unittest.main()
