"""The kill test against good, bad and odd workers. Everything stays on 127.0.0.1."""
import contextlib
import importlib.util
import io
import pathlib
import shlex
import sys
import tempfile

SCRIPTS = pathlib.Path(__file__).resolve().parent.parent / "skills/agent-runtime-engineer-agent/scripts"
spec = importlib.util.spec_from_file_location("kill_test", SCRIPTS / "kill_test.py")
kt = importlib.util.module_from_spec(spec)
spec.loader.exec_module(kt)
HEAD = ("import json, os, sys, urllib.request, uuid\n"
        "def send(path, body, **h):\n"
        "    r = urllib.request.Request(os.environ.get('OUTSIDE_URL', '') + path, json.dumps(body).encode(), h)\n"
        "    return json.load(urllib.request.urlopen(r, timeout=5))\n")


def run(worker, *extra):
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        code = kt.main(["--worker", worker, *extra])
    return code, out.getvalue()


def py(body, *extra):
    with tempfile.TemporaryDirectory() as d:
        f = pathlib.Path(d) / "my worker.py"
        f.write_text(HEAD + body, encoding="utf-8")
        return run(f"{shlex.quote(sys.executable)} {shlex.quote(str(f))}", *extra)


def sample(name):
    return f"{shlex.quote(sys.executable)} {shlex.quote(str(SCRIPTS / name))}"


def test_naive_worker_doubles():
    code, out = run(sample("naive_worker.py"), "--no-key", "/messages")
    assert code == 1 and "6 cuts, 5 went wrong" in out and "DOUBLE /charges x2" in out, out


def test_safe_worker_survives_every_cut():
    code, out = run(sample("once_worker.py"), "--no-key", "/messages")
    assert code == 0 and "6 cuts, 0 went wrong" in out and "Not seen" in out, out


def test_key_from_the_run_is_safe_and_key_from_the_attempt_is_not():
    safe = "send('/pay', {'amount': '1,234.50'}, **{'Idempotency-Key': os.environ['KILL_TEST_RUN']})\n"
    code, out = py(safe)
    assert code == 0 and "3 cuts, 0 went wrong" in out, out
    code, out = py(safe.replace("os.environ['KILL_TEST_RUN']", "uuid.uuid4().hex"))
    assert code == 1 and "DOUBLE /pay" in out, out


def test_a_service_that_ignores_keys_doubles_a_keyed_worker():
    code, out = py("send('/say', {'t': 1}, **{'Idempotency-Key': os.environ['KILL_TEST_RUN']})\n", "--no-key", "/say")
    assert code == 1 and "DOUBLE /say" in out, out


def test_same_key_with_another_body_is_a_clash():
    code, out = py("send('/pay', {'at': uuid.uuid4().hex}, **{'Idempotency-Key': os.environ['KILL_TEST_RUN']})\n")
    assert code == 1 and "KEY CLASH /pay" in out, out


def test_a_worker_that_swallows_the_lost_answer_loses_the_next_write():
    code, out = py("try:\n    send('/a', {})\nexcept OSError:\n    sys.exit(0)\nsend('/b', {})\n")
    assert code == 1 and "LOST /b x0 (should be 1)" in out, out


def test_key_in_the_body_counts():
    code, out = py("send('/sq', {'idempotency_key': os.environ['KILL_TEST_RUN']})\n")
    assert code == 0, out


def test_nothing_called_is_never_ok():
    code, out = py("pass\n")
    assert code == 2 and "NOT TESTED" in out and "OUTSIDE_URL" in out, out


def test_broken_missing_and_empty_worker():
    code, out = py("sys.exit('no such table: jobs')\n")
    assert code == 2 and "no such table" in out, out
    assert run("no-such-command-here")[0] == 2
    assert run("")[0] == 2


def test_a_worker_that_never_ends():
    code, out = py("import time\nsend('/a', {})\ntime.sleep(60)\n", "--timeout", "0.7")
    assert code == 2 and "still running" in out, out


def test_reply_file():
    with tempfile.TemporaryDirectory() as d:
        f = pathlib.Path(d) / "r.json"
        f.write_text('{"status": "succeeded, \\"ok\\""}', encoding="utf-8")
        code, out = py("assert send('/pay', {}, **{'Idempotency-Key': os.environ['KILL_TEST_RUN']})['status'].startswith('succ')\n",
                       "--reply", f"/pay={f}")
        assert code == 0, out
        f.write_text("[1]", encoding="utf-8")
        assert py("pass\n", "--reply", f"/pay={f}")[0] == 2
    assert py("pass\n", "--reply", "/pay=missing.json")[0] == 2
