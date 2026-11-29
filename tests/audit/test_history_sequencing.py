"""History-entry sequencing: pending entries, shared lock, landing, CI gate.

Operator rule (2026-11-26, HISTORY#709): entries written during work never
collide across worktrees or branches. Work records unnumbered pending files;
one landing step before the PR assigns numbers continuing from main under a
lock shared by every worktree; required CI and the push gate refuse unlanded
or non-contiguous history.
"""
from __future__ import annotations

import fcntl
import os
import subprocess
from pathlib import Path

import pytest

from tools.history import history_lib

REPO_ROOT = Path(__file__).resolve().parents[2]


def _git(cwd: Path, *args: str) -> str:
    result = subprocess.run(
        ["git", *args], cwd=cwd, capture_output=True, text=True, check=True
    )
    return result.stdout.strip()


def _entry(entry_id: int, body: str, supersedes: str = "none") -> str:
    return history_lib.format_entry(
        id=entry_id,
        date="2026-11-01T00:00:00Z",
        agent="test",
        status="done",
        topics=["history"],
        commits="none",
        refs="none",
        supersedes=supersedes,
        tokens=1,
        body=body,
    )


@pytest.fixture()
def repo(tmp_path: Path) -> Path:
    root = tmp_path / "repo"
    root.mkdir()
    _git(root, "init", "-q", "-b", "main")
    _git(root, "config", "user.email", "t@example.invalid")
    _git(root, "config", "user.name", "t")
    _git(root, "config", "commit.gpgsign", "false")
    (root / "HISTORY.md").write_text(_entry(1, "first") + "\n" + _entry(2, "second"))
    history_lib_rebuild(root)
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "base")
    _git(root, "update-ref", "refs/remotes/origin/main", "HEAD")
    return root


def history_lib_rebuild(root: Path) -> None:
    from tools.history.rebuild_index import rebuild

    rebuild(root / "HISTORY.md", root / "HISTORY_INDEX.md")


def _pending_kwargs(**overrides):
    values = dict(
        agent="test-agent",
        status="changed",
        topics=["history"],
        commits="none",
        refs="none",
        supersedes="none",
        body="body text",
    )
    values.update(overrides)
    return values


# --- shared lock -----------------------------------------------------------


def test_history_lock_path_is_shared_by_primary_and_linked_worktrees(repo: Path) -> None:
    from tools.history.new_entry import history_lock_path

    linked = repo.parent / "linked"
    _git(repo, "worktree", "add", "-q", "-b", "side", str(linked))
    common = Path(_git(repo, "rev-parse", "--path-format=absolute", "--git-common-dir"))
    assert history_lock_path(repo) == common / "seam-history.lock"
    assert history_lock_path(linked) == common / "seam-history.lock"


def test_history_lock_excludes_a_second_holder_from_another_worktree(repo: Path) -> None:
    from tools.history.new_entry import history_lock, history_lock_path

    linked = repo.parent / "linked"
    _git(repo, "worktree", "add", "-q", "-b", "side", str(linked))
    with history_lock(repo):
        fd = os.open(str(history_lock_path(linked)), os.O_RDWR | os.O_CREAT)
        try:
            with pytest.raises(BlockingIOError):
                fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
        finally:
            os.close(fd)


# --- pending entries ---------------------------------------------------------


def test_pending_entries_from_two_worktrees_merge_without_conflict(repo: Path) -> None:
    from tools.history.pending import write_pending

    history_before = (repo / "HISTORY.md").read_bytes()
    index_before = (repo / "HISTORY_INDEX.md").read_bytes()
    for name in ("a", "b"):
        tree = repo.parent / f"wt-{name}"
        _git(repo, "worktree", "add", "-q", "-b", f"work-{name}", str(tree))
        write_pending(tree, slug="same", completed_at="2026-11-26T10:00:00Z",
                      **_pending_kwargs(body=f"work {name}"))
        _git(tree, "add", "-A")
        _git(tree, "commit", "-q", "-m", f"work {name}")
    _git(repo, "merge", "-q", "--no-edit", "work-a")
    _git(repo, "merge", "-q", "--no-edit", "work-b")  # raises on conflict
    assert (repo / "HISTORY.md").read_bytes() == history_before
    assert (repo / "HISTORY_INDEX.md").read_bytes() == index_before
    from tools.history.pending import list_pending

    assert sorted(p.body for p in list_pending(repo)) == ["work a", "work b"]


def test_write_pending_rejects_invalid_status_and_unknown_supersedes(repo: Path) -> None:
    from tools.history.pending import PendingError, write_pending

    with pytest.raises(PendingError):
        write_pending(repo, slug="bad", **_pending_kwargs(status="finished"))
    with pytest.raises(PendingError):
        write_pending(repo, slug="bad", **_pending_kwargs(supersedes="99"))
    with pytest.raises(PendingError):
        write_pending(repo, slug="bad", **_pending_kwargs(supersedes="pending:nope"))


# --- landing -----------------------------------------------------------------


def _land(repo: Path, **kwargs):
    from tools.history.land import land_pending

    kwargs.setdefault("now", "2026-11-26T20:00:00Z")
    kwargs.setdefault("derived", lambda root, last_id: None)
    return land_pending(repo, **kwargs)


def test_land_numbers_pending_entries_after_main_in_completion_order(repo: Path) -> None:
    from tools.history.pending import list_pending, write_pending

    write_pending(repo, slug="later", completed_at="2026-11-26T12:00:00Z",
                  observed_at="2026-11-26T09:00:00Z", **_pending_kwargs(body="later"))
    write_pending(repo, slug="earlier", completed_at="2026-11-25T12:00:00Z",
                  **_pending_kwargs(body="earlier"))
    base = (repo / "HISTORY.md").read_bytes()
    assert _land(repo) == [3, 4]
    data = (repo / "HISTORY.md").read_bytes()
    assert data.startswith(base)
    entries = history_lib.parse_entries(data)
    assert [(e.id, e.body) for e in entries[2:]] == [(3, "earlier"), (4, "later")]
    assert entries[3].date == "2026-11-26T20:00:00Z"
    raw = entries[3].raw.decode()
    assert "completed_at: 2026-11-26T12:00:00Z" in raw
    assert "observed_at: 2026-11-26T09:00:00Z" in raw
    assert list_pending(repo) == []
    assert "latest_id: 004" in (repo / "HISTORY_INDEX.md").read_text()


def test_land_resolves_pending_supersedes_and_handoff_references(repo: Path) -> None:
    from tools.history.pending import write_pending

    first = write_pending(repo, slug="first", completed_at="2026-11-26T10:00:00Z",
                          **_pending_kwargs(supersedes="2", body="first"))
    key = first.stem
    write_pending(repo, slug="second", completed_at="2026-11-26T11:00:00Z",
                  **_pending_kwargs(supersedes=f"pending:{key}", body="second"))
    handoffs = repo / "docs" / "handoffs"
    handoffs.mkdir(parents=True)
    (handoffs / "note.md").write_text(f"history: HISTORY#pending:{key}\n")
    assert _land(repo) == [3, 4]
    entries = history_lib.parse_entries((repo / "HISTORY.md").read_bytes())
    assert entries[2].supersedes == "002"
    assert entries[3].supersedes == "003"
    assert (handoffs / "note.md").read_text() == "history: HISTORY#003\n"


def test_land_relands_a_hand_appended_tail_with_completion_time(repo: Path) -> None:
    from tools.history.verify_pending import verify_pending

    with (repo / "HISTORY.md").open("a") as handle:
        handle.write("\n" + _entry(3, "appended directly on the branch"))
    assert any("completed_at" in e for e in verify_pending(repo, base_ref="origin/main"))
    assert _land(repo) == [3]
    entry = history_lib.parse_entries((repo / "HISTORY.md").read_bytes())[2]
    assert entry.body == "appended directly on the branch"
    assert "completed_at: 2026-11-01T00:00:00Z" in entry.raw.decode()
    assert verify_pending(repo, base_ref="origin/main") == []


def test_land_refuses_when_branch_is_behind_base(repo: Path) -> None:
    from tools.history.land import LandError
    from tools.history.pending import write_pending

    _git(repo, "checkout", "-q", "-b", "work")
    _git(repo, "checkout", "-q", "main")
    with (repo / "HISTORY.md").open("a") as handle:
        handle.write("\n" + _entry(3, "landed on main meanwhile"))
    history_lib_rebuild(repo)
    _git(repo, "commit", "-q", "-am", "main moved")
    _git(repo, "update-ref", "refs/remotes/origin/main", "HEAD")
    _git(repo, "checkout", "-q", "work")
    write_pending(repo, slug="x", **_pending_kwargs())
    with pytest.raises(LandError, match="does not contain"):
        _land(repo)
    from tools.history.pending import list_pending

    assert len(list_pending(repo)) == 1


def test_land_refuses_when_main_moved_without_touching_history(repo: Path) -> None:
    from tools.history.land import LandError
    from tools.history.pending import write_pending

    _git(repo, "checkout", "-q", "-b", "work")
    _git(repo, "checkout", "-q", "main")
    (repo / "other.txt").write_text("x")
    _git(repo, "add", "other.txt")
    _git(repo, "commit", "-q", "-m", "unrelated main change")
    _git(repo, "update-ref", "refs/remotes/origin/main", "HEAD")
    _git(repo, "checkout", "-q", "work")
    write_pending(repo, slug="x", **_pending_kwargs())
    with pytest.raises(LandError, match="does not contain"):
        _land(repo)


def test_land_refuses_with_nothing_pending(repo: Path) -> None:
    from tools.history.land import LandError

    with pytest.raises(LandError):
        _land(repo)


# --- CI / push gate ------------------------------------------------------------


def test_verify_pending_rejects_unlanded_entries_and_passes_after_landing(repo: Path) -> None:
    from tools.history.pending import write_pending
    from tools.history.verify_pending import verify_pending

    write_pending(repo, slug="x", **_pending_kwargs())
    errors = verify_pending(repo, base_ref="origin/main")
    assert any("pending" in error for error in errors)
    _land(repo)
    assert verify_pending(repo, base_ref="origin/main") == []


def test_verify_pending_rejects_rewritten_or_gapped_history(repo: Path) -> None:
    from tools.history.verify_pending import verify_pending

    history = repo / "HISTORY.md"
    history.write_text(history.read_text().replace("first", "rewritten"))
    assert any("prefix" in error for error in verify_pending(repo, base_ref="origin/main"))
    _git(repo, "checkout", "-q", "--", "HISTORY.md")
    with history.open("a") as handle:
        handle.write("\n" + _entry(5, "gap"))
    assert any("contiguous" in error for error in verify_pending(repo, base_ref="origin/main"))


def test_required_ci_and_pre_push_enforce_landed_history() -> None:
    import yaml

    workflow = yaml.safe_load((REPO_ROOT / ".github" / "workflows" / "ci.yml").read_text())
    steps = workflow["jobs"]["repo-hygiene"]["steps"]
    runs = [str(step.get("run", "")) for step in steps if not step.get("continue-on-error")]
    assert any("python -m tools.history.verify_pending --base" in run for run in runs)
    assert any("tests/audit/test_history_sequencing.py" in run for run in runs)
    pre_push = (REPO_ROOT / "tools" / "git-hooks" / "pre-push").read_text()
    live = [line for line in pre_push.splitlines() if not line.lstrip().startswith("#")]
    gate = next(i for i, line in enumerate(live) if "-m tools.history.verify_pending" in line)
    assert '--rev "$LOCAL_SHA"' in live[gate + 1]
    assert "exit 1" in "\n".join(live[gate + 1 : gate + 5])


def test_closeout_records_a_pending_entry_instead_of_appending(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    from tools.history import closeout

    body = tmp_path / "body.md"
    body.write_text("work done")
    calls: list[tuple[str, tuple[str, ...]]] = []
    monkeypatch.setattr(closeout, "_run", lambda label, args: calls.append((label, tuple(args))))
    monkeypatch.setattr(closeout, "_roadmap_changed", lambda: False)
    monkeypatch.setattr(closeout, "_latest_entry_id", lambda: 709)
    monkeypatch.setattr(closeout, "_latest_entry_ids", lambda count: "709")
    rc = closeout.main([
        "--agent", "a", "--status", "changed", "--topics", "history",
        "--body-file", str(body),
    ])
    assert rc == 0
    modules = [args[0] for _, args in calls]
    assert "tools.history.new_entry" not in modules
    assert "tools.history.pending" in modules


def test_closeout_failure_after_pending_record_names_the_resume_path(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    from tools.history import closeout

    body = tmp_path / "body.md"
    body.write_text("work done")

    def run(label, args):
        if label == "verify_continuity":
            raise closeout.CloseoutStepError(label, 1)

    monkeypatch.setattr(closeout, "_run", run)
    monkeypatch.setattr(closeout, "_roadmap_changed", lambda: False)
    monkeypatch.setattr(closeout, "_latest_entry_id", lambda: 709)
    monkeypatch.setattr(closeout, "_latest_entry_ids", lambda count: "709")
    rc = closeout.main(["--agent", "a", "--status", "changed", "--topics", "history",
                        "--body-file", str(body)])
    err = capsys.readouterr().err
    assert rc == 1
    assert "do not record it again" in err and "--resume-entry 709" in err
    assert "already appended" not in err


# --- recovery, ordering, atomicity (independent review findings) ------------


def _commit_all(tree: Path, message: str) -> None:
    _git(tree, "add", "-A")
    _git(tree, "commit", "-q", "-m", message)


def test_two_branches_landing_the_same_number_recover_by_relanding(repo: Path) -> None:
    from tools.history.land import LandError
    from tools.history.pending import list_pending, write_pending
    from tools.history.verify_pending import verify_pending

    trees = {}
    for name in ("a", "b"):
        tree = repo.parent / f"wt-{name}"
        _git(repo, "worktree", "add", "-q", "-b", name, str(tree))
        write_pending(tree, slug=name, **_pending_kwargs(body=f"work {name}"))
        assert _land(tree) == [3]
        _commit_all(tree, f"land {name}")
        trees[name] = tree
    _git(repo, "merge", "-q", "--no-ff", "--no-edit", "a")
    _git(repo, "update-ref", "refs/remotes/origin/main", "HEAD")
    loser = trees["b"]
    with pytest.raises(LandError, match="does not contain"):
        _land(loser)
    assert [p.body for p in list_pending(loser)] == ["work b"]
    _commit_all(loser, "unland before update")
    _git(loser, "merge", "-q", "--no-edit", "origin/main")  # clean: no history conflict
    assert _land(loser) == [4]
    entries = history_lib.parse_entries((loser / "HISTORY.md").read_bytes())
    assert [(e.id, e.body) for e in entries[2:]] == [(3, "work a"), (4, "work b")]
    assert verify_pending(loser, base_ref="origin/main") == []


def test_land_can_repeat_after_a_review_fix(repo: Path) -> None:
    from tools.history.pending import write_pending
    from tools.history.verify_pending import verify_pending

    write_pending(repo, slug="work", completed_at="2026-11-26T10:00:00Z",
                  observed_at="2026-11-26T08:00:00Z", **_pending_kwargs(body="work"))
    assert _land(repo) == [3]
    write_pending(repo, slug="fix", completed_at="2026-11-26T11:00:00Z",
                  **_pending_kwargs(supersedes="3", body="review fix"))
    assert _land(repo) == [3, 4]
    entries = history_lib.parse_entries((repo / "HISTORY.md").read_bytes())
    assert [(e.id, e.body, e.supersedes) for e in entries[2:]] == [
        (3, "work", "none"), (4, "review fix", "003")]
    assert "observed_at: 2026-11-26T08:00:00Z" in entries[2].raw.decode()
    assert verify_pending(repo, base_ref="origin/main") == []


def test_land_orders_a_superseding_entry_after_its_target_on_ties(repo: Path) -> None:
    from tools.history.pending import write_pending

    target = write_pending(repo, slug="zzz", completed_at="2026-11-26T10:00:00Z",
                           **_pending_kwargs(body="target"))
    write_pending(repo, slug="aaa", completed_at="2026-11-26T10:00:00Z",
                  **_pending_kwargs(supersedes=f"pending:{target.stem}", body="follow-up"))
    _land(repo)
    entries = history_lib.parse_entries((repo / "HISTORY.md").read_bytes())
    assert [(e.id, e.body, e.supersedes) for e in entries[2:]] == [
        (3, "target", "none"), (4, "follow-up", "003")]


def test_land_rolls_back_completely_when_a_late_step_fails(
    repo: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    from tools.history import land
    from tools.history.pending import list_pending, write_pending

    first = write_pending(repo, slug="a", **_pending_kwargs(body="a"))
    doc = repo / "docs" / "note.md"
    doc.parent.mkdir()
    doc.write_bytes(b"\xff\xfe not utf-8 HISTORY#pending:" + first.stem.encode() + b"\n")
    history_before = (repo / "HISTORY.md").read_bytes()
    doc_before = doc.read_bytes()
    monkeypatch.setattr(land, "rebuild", lambda *a, **k: (_ for _ in ()).throw(OSError("disk")))
    with pytest.raises(land.LandError, match="rolled back"):
        _land(repo)
    assert (repo / "HISTORY.md").read_bytes() == history_before
    assert doc.read_bytes() == doc_before
    assert len(list_pending(repo)) == 1


def test_land_resolves_body_references_without_touching_base_bytes(repo: Path) -> None:
    from tools.history.pending import write_pending

    crlf = (repo / "HISTORY.md").read_bytes().replace(b"\n", b"\r\n")
    (repo / "HISTORY.md").write_bytes(crlf)
    history_lib_rebuild(repo)
    _commit_all(repo, "crlf base")
    _git(repo, "update-ref", "refs/remotes/origin/main", "HEAD")
    first = write_pending(repo, slug="a", completed_at="2026-11-26T10:00:00Z",
                          **_pending_kwargs(body="a"))
    write_pending(repo, slug="b", completed_at="2026-11-26T11:00:00Z",
                  **_pending_kwargs(body=f"follows HISTORY#pending:{first.stem}"))
    _land(repo)
    data = (repo / "HISTORY.md").read_bytes()
    assert data.startswith(crlf)
    assert history_lib.parse_entries(data)[-1].body == "follows HISTORY#003"


def test_verify_pending_rejects_unresolved_pending_references(repo: Path) -> None:
    from tools.history.verify_pending import verify_pending

    note = repo / "sub" / "note.md"
    note.parent.mkdir()
    note.write_text("see HISTORY#pending:20261126T100000Z-x-0123abcd\n")
    assert any("unresolved" in e for e in verify_pending(repo, base_ref="origin/main"))
    note.write_text("the HISTORY#pending:<key> placeholder form is prose\n")
    assert verify_pending(repo, base_ref="origin/main") == []


def test_verify_pending_checks_the_given_commit_not_the_working_tree(repo: Path) -> None:
    from tools.history.pending import write_pending
    from tools.history.verify_pending import verify_pending

    write_pending(repo, slug="x", **_pending_kwargs())
    _commit_all(repo, "pending committed")
    _land(repo)  # landed in the tree but not committed
    assert verify_pending(repo, base_ref="origin/main") == []
    errors = verify_pending(repo, base_ref="origin/main", rev="HEAD")
    assert any("unlanded" in e for e in errors)


def test_land_uses_the_closeout_chain_by_default(
    repo: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    from tools.history import land
    from tools.history.pending import write_pending

    calls = []
    monkeypatch.setattr(land, "_default_derived",
                        lambda agent: lambda root, last_id: calls.append((agent, last_id)))
    write_pending(repo, slug="x", **_pending_kwargs())
    land.land_pending(repo, now="2026-11-26T20:00:00Z", agent="tester")
    assert calls == [("tester", 3)]


def test_default_derived_runs_closeout_resume_for_the_last_landed_entry(
    repo: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    from tools.history import land

    recorded = []
    monkeypatch.setattr(
        land.subprocess, "run",
        lambda args, cwd: recorded.append((args, cwd)) or subprocess.CompletedProcess(args, 0),
    )
    land._default_derived("tester")(repo, 3)
    assert recorded == [([land.sys.executable, "-m", "tools.history.closeout", "--agent",
                          "tester", "--resume-entry", "3"], repo)]
    monkeypatch.setattr(land.subprocess, "run",
                        lambda args, cwd: subprocess.CompletedProcess(args, 1))
    with pytest.raises(land.LandError, match="--resume-entry 3"):
        land._default_derived("tester")(repo, 3)


def test_land_waits_for_the_shared_lock_held_by_another_process(repo: Path) -> None:
    import sys
    import time

    from tools.history.pending import write_pending

    linked = repo.parent / "linked"
    _git(repo, "worktree", "add", "-q", "-b", "side", str(linked))
    holder = subprocess.Popen(
        [sys.executable, "-c",
         "import sys,time\nfrom pathlib import Path\nfrom tools.history.new_entry import history_lock\n"
         "with history_lock(Path(sys.argv[1])):\n    print('locked', flush=True)\n    time.sleep(1.5)\n",
         str(repo)],
        cwd=REPO_ROOT, stdout=subprocess.PIPE, text=True,
    )
    try:
        assert holder.stdout.readline().strip() == "locked"
        write_pending(linked, slug="x", **_pending_kwargs())
        started = time.monotonic()
        assert _land(linked) == [3]
        assert time.monotonic() - started >= 1.0
    finally:
        holder.wait(timeout=10)


# --- second independent review: re-landing and remaining paths --------------


def test_relanding_renumbers_references_that_were_already_resolved(repo: Path) -> None:
    from tools.history.pending import write_pending

    _git(repo, "checkout", "-q", "-b", "work")
    first = write_pending(repo, slug="a", completed_at="2026-11-26T10:00:00Z",
                          **_pending_kwargs(body="work"))
    write_pending(repo, slug="b", completed_at="2026-11-26T11:00:00Z",
                  **_pending_kwargs(body=f"follow-up to HISTORY#pending:{first.stem}"))
    doc = repo / "docs" / "note.md"
    doc.parent.mkdir()
    doc.write_text(f"see HISTORY#pending:{first.stem}\n")
    assert _land(repo) == [3, 4]
    assert doc.read_text() == "see HISTORY#003\n"
    _commit_all(repo, "landed")
    _git(repo, "checkout", "-q", "main")
    with (repo / "HISTORY.md").open("a") as handle:
        handle.write("\n" + _entry(3, "other PR merged first"))
    history_lib_rebuild(repo)
    _commit_all(repo, "main moved")
    _git(repo, "update-ref", "refs/remotes/origin/main", "HEAD")
    _git(repo, "checkout", "-q", "work")
    from tools.history.land import LandError

    with pytest.raises(LandError, match="does not contain"):
        _land(repo)
    _commit_all(repo, "unlanded")
    _git(repo, "merge", "-q", "--no-edit", "origin/main")
    assert _land(repo) == [4, 5]
    entries = history_lib.parse_entries((repo / "HISTORY.md").read_bytes())
    assert entries[4].body == "follow-up to HISTORY#004"
    assert doc.read_text() == "see HISTORY#004\n"


def test_failed_unland_keeps_no_partial_pending_files(
    repo: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    from tools.history import land
    from tools.history.pending import list_pending

    history = repo / "HISTORY.md"
    with history.open("a") as handle:
        handle.write("\n" + _entry(3, "good") + "\n" + _entry(4, "second"))
    before = history.read_bytes()
    real = land.write_pending
    calls = {"n": 0}

    def flaky(*args, **kwargs):
        calls["n"] += 1
        if calls["n"] % 2 == 0:
            raise land.PendingError("boom")
        return real(*args, **kwargs)

    monkeypatch.setattr(land, "write_pending", flaky)
    for _ in range(2):
        with pytest.raises(land.LandError, match="no change kept"):
            _land(repo)
        assert list_pending(repo) == []
        assert history.read_bytes() == before


def test_land_reports_unparseable_history_as_a_land_error(repo: Path) -> None:
    from tools.history.land import LandError

    with (repo / "HISTORY.md").open("a") as handle:
        handle.write("\n" + _entry(2, "duplicate id after a bad hand merge"))
    with pytest.raises(LandError):
        _land(repo)


def test_unland_normalizes_a_non_utc_z_date(repo: Path) -> None:
    with (repo / "HISTORY.md").open("a") as handle:
        handle.write("\n" + _entry(3, "x").replace(
            "date: 2026-11-01T00:00:00Z", "date: 2026-11-01T02:00:00+02:00"))
    assert _land(repo) == [3]
    raw = history_lib.parse_entries((repo / "HISTORY.md").read_bytes())[2].raw.decode()
    assert "completed_at: 2026-11-01T00:00:00Z" in raw


def test_unland_rekeys_supersedes_inside_the_tail(repo: Path) -> None:
    with (repo / "HISTORY.md").open("a") as handle:
        handle.write("\n" + _entry(3, "x") + "\n" + _entry(4, "y", supersedes="003"))
    assert _land(repo) == [3, 4]
    entries = history_lib.parse_entries((repo / "HISTORY.md").read_bytes())
    assert entries[3].supersedes == "003"


def test_unland_refuses_a_rewritten_base(repo: Path) -> None:
    from tools.history.land import LandError, unland_tail

    history = repo / "HISTORY.md"
    history.write_text(history.read_text().replace("first", "rewritten"))
    with pytest.raises(LandError, match="append-only"):
        unland_tail(repo, "origin/main")


def test_unland_restores_the_cross_index_archive_from_the_merge_base(repo: Path) -> None:
    archive = repo / ".seam" / "cross_index_archive"
    archive.mkdir(parents=True)
    (archive / "0001-0002.cross.md").write_text("base\n")
    _commit_all(repo, "archive at base")
    _git(repo, "update-ref", "refs/remotes/origin/main", "HEAD")
    (archive / "0001-0002.cross.md").unlink()
    (archive / "0001-0003.cross.md").write_text("branch\n")
    with (repo / "HISTORY.md").open("a") as handle:
        handle.write("\n" + _entry(3, "x"))
    _land(repo)
    assert sorted(p.name for p in archive.iterdir()) == ["0001-0002.cross.md"]


def test_land_rollback_restores_the_index_bytes(repo: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    from tools.history import land
    from tools.history.pending import write_pending

    write_pending(repo, slug="a", **_pending_kwargs())
    index = repo / "HISTORY_INDEX.md"
    before = index.read_bytes()

    def half_rebuild(history_path, index_path):
        index_path.write_text("corrupt")
        raise OSError("disk")

    monkeypatch.setattr(land, "rebuild", half_rebuild)
    with pytest.raises(land.LandError):
        _land(repo)
    assert index.read_bytes() == before


def test_land_refuses_an_unknown_real_key_reference(repo: Path) -> None:
    from tools.history.land import LandError
    from tools.history.pending import write_pending

    write_pending(repo, slug="a", **_pending_kwargs())
    doc = repo / "docs" / "note.md"
    doc.parent.mkdir()
    doc.write_text("see HISTORY#pending:20261126T100000Z-gone-0123abcd\n")
    before = (repo / "HISTORY.md").read_bytes()
    with pytest.raises(LandError, match="unknown pending entry"):
        _land(repo)
    assert (repo / "HISTORY.md").read_bytes() == before


def test_land_never_rewrites_history_or_seam_files_as_documents(repo: Path) -> None:
    from tools.history.pending import write_pending

    first = write_pending(repo, slug="a", **_pending_kwargs())
    seam_doc = repo / ".seam" / "notes.md"
    seam_doc.parent.mkdir(exist_ok=True)
    seam_doc.write_text(f"HISTORY#pending:{first.stem}\n")
    base = (repo / "HISTORY.md").read_bytes()
    _land(repo)
    assert (repo / "HISTORY.md").read_bytes().startswith(base)
    assert seam_doc.read_text() == f"HISTORY#pending:{first.stem}\n"


def test_verify_pending_rev_mode_reads_history_and_references_from_the_commit(
    repo: Path, tmp_path: Path
) -> None:
    from tools.history.verify_pending import verify_pending

    with (repo / "HISTORY.md").open("a") as handle:
        handle.write("\n" + _entry(5, "gap"))
    (repo / "ref.md").write_text("HISTORY#pending:20261126T100000Z-x-0123abcd\n")
    _commit_all(repo, "bad commit")
    _git(repo, "checkout", "-q", "HEAD~1", "--", "HISTORY.md")
    (repo / "ref.md").write_text("clean\n")
    errors = verify_pending(repo, base_ref="origin/main", rev="HEAD")
    assert any("contiguous" in e for e in errors)
    assert any("unresolved" in e for e in errors)


def test_write_pending_rejects_a_body_with_entry_markers(repo: Path) -> None:
    from tools.history.pending import PendingError, write_pending

    with pytest.raises(PendingError, match="marker"):
        write_pending(repo, slug="x", **_pending_kwargs(body="text\n---END-ENTRY-#003---\n"))


def test_land_refuses_a_supersedes_cycle(repo: Path) -> None:
    from tools.history.land import LandError
    from tools.history.pending import pending_dir, write_pending

    a = write_pending(repo, slug="a", **_pending_kwargs())
    b = write_pending(repo, slug="b", **_pending_kwargs(supersedes=f"pending:{a.stem}"))
    a.write_text(a.read_text().replace("supersedes: none", f"supersedes: pending:{b.stem}"))
    assert len(list(pending_dir(repo).glob("*.md"))) == 2
    with pytest.raises(LandError, match="cycle"):
        _land(repo)


# --- third independent review ----------------------------------------------


def _lose_a_race(repo: Path) -> None:
    """Main gains #3 while branch `work` holds a landed #3; unland and merge main."""
    from tools.history.land import LandError

    _commit_all(repo, "landed")
    _git(repo, "checkout", "-q", "main")
    with (repo / "HISTORY.md").open("a") as handle:
        handle.write("\n" + _entry(3, "other PR merged first"))
    history_lib_rebuild(repo)
    _commit_all(repo, "main moved")
    _git(repo, "update-ref", "refs/remotes/origin/main", "HEAD")
    _git(repo, "checkout", "-q", "work")
    with pytest.raises(LandError, match="does not contain"):
        _land(repo)
    _commit_all(repo, "unlanded")
    _git(repo, "merge", "-q", "--no-edit", "origin/main")


def test_relanding_renumbers_ranges_and_refs_and_reports_bare_numbers(repo: Path) -> None:
    from tools.history.pending import write_pending

    _git(repo, "checkout", "-q", "-b", "work")
    first = write_pending(repo, slug="a", completed_at="2026-11-26T10:00:00Z",
                          **_pending_kwargs(body="work"))
    write_pending(repo, slug="b", completed_at="2026-11-26T11:00:00Z",
                  **_pending_kwargs(refs=f"HISTORY#pending:{first.stem}",
                                    body=f"range HISTORY#002-#pending:{first.stem}"))
    doc = repo / "docs" / "note.md"
    doc.parent.mkdir()
    doc.write_text(f"range HISTORY#002-#pending:{first.stem}; PR #3 stays\n")
    assert _land(repo) == [3, 4]
    entries = history_lib.parse_entries((repo / "HISTORY.md").read_bytes())
    assert entries[3].body == "range HISTORY#002-#003"
    assert entries[3].refs == "HISTORY#003"
    assert doc.read_text() == "range HISTORY#002-#003; PR #3 stays\n"
    _lose_a_race(repo)
    report: list[str] = []
    assert _land(repo, report=report) == [4, 5]
    entries = history_lib.parse_entries((repo / "HISTORY.md").read_bytes())
    assert entries[4].body == "range HISTORY#002-#004"
    assert entries[4].refs == "HISTORY#004"
    assert doc.read_text() == "range HISTORY#002-#004; PR #3 stays\n"
    assert "re-landed #003 as #004" in report
    assert any("review bare #003" in line and "docs/note.md" in line for line in report)


def test_merge_before_landing_explains_how_to_recover(repo: Path) -> None:
    from tools.history.land import LandError

    with (repo / "HISTORY.md").open("a") as handle:
        handle.write("\n" + _entry(3, "ours") + "\n" + _entry(3, "theirs"))
    with pytest.raises(LandError, match="git merge --abort"):
        _land(repo)


def test_failed_unland_restores_documents_and_derived_files(
    repo: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    from tools.history import land

    with (repo / "HISTORY.md").open("a") as handle:
        handle.write("\n" + _entry(3, "x"))
    history_lib_rebuild(repo)
    doc = repo / "docs" / "note.md"
    doc.parent.mkdir()
    doc.write_text("see HISTORY#003\n")
    before = {p: p.read_bytes() for p in (doc, repo / "HISTORY.md", repo / "HISTORY_INDEX.md")}

    def broken_restore(root, rev):
        (root / "HISTORY_INDEX.md").write_text("half restored")
        raise OSError("checkout failed")

    monkeypatch.setattr(land, "_restore_derived", broken_restore)
    with pytest.raises(land.LandError, match="no change kept"):
        _land(repo)
    assert {p: p.read_bytes() for p in before} == before


def test_unland_leaves_other_numbers_with_the_same_digits_alone(repo: Path) -> None:
    with (repo / "HISTORY.md").open("a") as handle:
        handle.write("\n" + _entry(3, "see HISTORY#30 and HISTORY#0031 and HISTORY#003"))
    assert _land(repo) == [3]
    body = history_lib.parse_entries((repo / "HISTORY.md").read_bytes())[2].body
    assert body == "see HISTORY#30 and HISTORY#0031 and HISTORY#003"


def test_write_pending_rejects_a_key_not_made_for_its_slug_and_time(repo: Path) -> None:
    from tools.history.pending import PendingError, new_key, write_pending

    with pytest.raises(PendingError):
        write_pending(repo, slug="x", completed_at="2026-11-26T10:00:00Z", key="bad",
                      **_pending_kwargs())
    other = new_key("y", "2026-11-26T10:00:00Z")
    with pytest.raises(PendingError):
        write_pending(repo, slug="x", completed_at="2026-11-26T10:00:00Z", key=other,
                      **_pending_kwargs())


def test_land_skips_history_md_when_rewriting_references(repo: Path) -> None:
    from tools.history.pending import new_key, write_pending

    key = new_key("a", "2026-11-26T10:00:00Z")
    history = repo / "HISTORY.md"
    history.write_text(history.read_text().replace("second", f"mentions #pending:{key}"))
    history_lib_rebuild(repo)
    _commit_all(repo, "base mentions a key")
    _git(repo, "update-ref", "refs/remotes/origin/main", "HEAD")
    base = history.read_bytes()
    write_pending(repo, slug="a", completed_at="2026-11-26T10:00:00Z", key=key,
                  **_pending_kwargs())
    _land(repo)
    assert history.read_bytes().startswith(base)


# --- fourth independent review ----------------------------------------------


def test_land_cli_prints_the_renumber_report_even_when_the_chain_fails(
    repo: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    from tools.history import land
    from tools.history.pending import write_pending

    _git(repo, "checkout", "-q", "-b", "work")
    write_pending(repo, slug="a", **_pending_kwargs(body="work"))
    doc = repo / "docs" / "note.md"
    doc.parent.mkdir()
    doc.write_text("bare #003 mention\n")
    assert _land(repo) == [3]
    _lose_a_race(repo)

    def failing_chain(agent):
        def run(root, last_id):
            raise land.LandError("chain failed")
        return run

    monkeypatch.setattr(land, "_default_derived", failing_chain)
    monkeypatch.setattr(land, "REPO_ROOT", repo)
    assert land.main(["--agent", "t"]) == 1
    err = capsys.readouterr().err
    assert "re-landed #003 as #004" in err
    assert "review bare #003" in err and "docs/note.md" in err
    assert "STOPPED: chain failed" in err


def test_renumber_report_lists_entry_bodies_and_ignores_resolved_forms(repo: Path) -> None:
    from tools.history.pending import write_pending

    _git(repo, "checkout", "-q", "-b", "work")
    first = write_pending(repo, slug="a", completed_at="2026-11-26T10:00:00Z",
                          **_pending_kwargs(body="work"))
    write_pending(repo, slug="b", completed_at="2026-11-26T11:00:00Z",
                  **_pending_kwargs(body=f"see bare #003, HISTORY#002-#pending:{first.stem}, "
                                         "PR#1003 and HISTORY#004"))
    _land(repo)
    _lose_a_race(repo)
    report: list[str] = []
    _land(repo, report=report)
    review = [line for line in report if "review bare #003" in line]
    assert review and "entry #005" in review[0]
    assert not any("review bare #004" in line for line in report)


def test_unchanged_relanding_produces_an_empty_report(repo: Path) -> None:
    from tools.history.pending import write_pending

    write_pending(repo, slug="a", **_pending_kwargs())
    _land(repo)
    report: list[str] = []
    assert _land(repo, report=report) == [3]
    assert report == []


def test_merge_first_error_names_the_full_recovery(repo: Path) -> None:
    from tools.history.land import LandError

    with (repo / "HISTORY.md").open("a") as handle:
        handle.write("\n" + _entry(3, "ours") + "\n" + _entry(3, "theirs"))
    with pytest.raises(LandError) as info:
        _land(repo)
    message = str(info.value)
    for part in ("If main was merged before landing", "git merge --abort",
                 "run land to unland", "then merge main and land again"):
        assert part in message


def test_verify_pending_rejects_a_leftover_pending_range_end(repo: Path) -> None:
    from tools.history.verify_pending import verify_pending

    (repo / "note.md").write_text("HISTORY#002-#pending:20261126T100000Z-x-0123abcd\n")
    assert any("unresolved" in e for e in verify_pending(repo, base_ref="origin/main"))


def test_known_key_followed_by_hex_like_text_still_resolves(repo: Path) -> None:
    from tools.history.pending import write_pending

    first = write_pending(repo, slug="a", **_pending_kwargs())
    doc = repo / "docs" / "note.md"
    doc.parent.mkdir()
    doc.write_text(f"artifact #pending:{first.stem}-deadbeef.txt\n")
    _land(repo)
    assert doc.read_text() == "artifact #003-deadbeef.txt\n"


def test_range_end_without_hash_is_renumbered_on_relanding(repo: Path) -> None:
    with (repo / "HISTORY.md").open("a") as handle:
        handle.write("\n" + _entry(3, "x") + "\n" + _entry(4, "range HISTORY#003-004"))
    assert _land(repo) == [3, 4]
    body = history_lib.parse_entries((repo / "HISTORY.md").read_bytes())[3].body
    assert body == "range HISTORY#003-#004"


# --- final assurance finding --------------------------------------------------


def test_relanding_renumbers_pending_entries_that_name_a_landed_entry_by_number(
    repo: Path,
) -> None:
    from tools.history.pending import write_pending

    _git(repo, "checkout", "-q", "-b", "work")
    write_pending(repo, slug="a", **_pending_kwargs(body="work"))
    assert _land(repo) == [3]
    _commit_all(repo, "landed a")
    write_pending(repo, slug="fix", **_pending_kwargs(
        supersedes="3", refs="HISTORY#003", body="review fix of HISTORY#003"))
    _lose_a_race(repo)
    assert _land(repo) == [4, 5]
    entries = history_lib.parse_entries((repo / "HISTORY.md").read_bytes())
    fix = entries[4]
    assert (fix.supersedes, fix.refs, fix.body) == ("004", "HISTORY#004", "review fix of HISTORY#004")


def test_history_reference_followed_by_letters_is_not_treated_as_an_entry(repo: Path) -> None:
    with (repo / "HISTORY.md").open("a") as handle:
        handle.write("\n" + _entry(3, "see HISTORY#3abc and HISTORY#003"))
    assert _land(repo) == [3]
    body = history_lib.parse_entries((repo / "HISTORY.md").read_bytes())[2].body
    assert body == "see HISTORY#3abc and HISTORY#003"


def test_relanding_handles_a_zero_padded_supersedes_in_a_hand_edited_pending_file(
    repo: Path,
) -> None:
    from tools.history.pending import write_pending

    _git(repo, "checkout", "-q", "-b", "work")
    write_pending(repo, slug="a", **_pending_kwargs(body="work"))
    _land(repo)
    _commit_all(repo, "landed a")
    fix = write_pending(repo, slug="fix", **_pending_kwargs(supersedes="3", body="fix"))
    fix.write_text(fix.read_text().replace("supersedes: 3", "supersedes: 003"))
    _lose_a_race(repo)
    assert _land(repo) == [4, 5]
    assert history_lib.parse_entries((repo / "HISTORY.md").read_bytes())[4].supersedes == "004"


def test_a_malformed_supersedes_in_a_pending_file_is_a_land_error(repo: Path) -> None:
    from tools.history.land import LandError
    from tools.history.pending import write_pending

    entry = write_pending(repo, slug="a", **_pending_kwargs())
    entry.write_text(entry.read_text().replace("supersedes: none", "supersedes: 00pending:x"))
    with pytest.raises(LandError, match="invalid supersedes"):
        _land(repo)
