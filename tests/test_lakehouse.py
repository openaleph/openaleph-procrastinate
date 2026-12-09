from datetime import UTC, datetime, timedelta

import pytest
from procrastinate.testing import InMemoryConnector

from openaleph_procrastinate import defer, lakehouse
from openaleph_procrastinate.app import App
from openaleph_procrastinate.model import DatasetJob
from openaleph_procrastinate.settings import DeferSettings
from openaleph_procrastinate.tasks import unpack_job


@pytest.fixture
def app(monkeypatch) -> App:
    """An app whose deferred jobs stay in the queue (see `dedupe_app` in
    test_defer.py), used by the task to re-defer itself"""
    monkeypatch.setattr("openaleph_procrastinate.model.settings.debug", False)
    app = App(connector=InMemoryConnector())
    monkeypatch.setattr(lakehouse, "app", app)
    return app


@pytest.fixture
def made(monkeypatch) -> list[str]:
    calls: list[str] = []
    monkeypatch.setattr(lakehouse.operation, "optimize", lambda d: calls.append(d))
    monkeypatch.setattr(lakehouse.operation, "make", lambda d: calls.append(d))
    return calls


def busy(monkeypatch, value: bool) -> list:
    checked = []

    def _busy(dataset, queues):
        checked.append((dataset, queues))
        return value

    monkeypatch.setattr(lakehouse, "is_dataset_busy", _busy)
    return checked


def run(**context) -> None:
    job = DatasetJob(
        dataset="test",
        queue="openaleph-procrastinate",
        task="openaleph_procrastinate.lakehouse.make",
        payload={"context": context},
    )
    lakehouse.make(**job.model_dump(mode="json"))


def test_make_defer_schedules_and_dedupes(app):
    assert defer.make(app, "test", schedule_in=300) is True
    assert defer.make(app, "test") is False
    assert defer.make(app, "other") is True
    rows = list(app.connector.jobs.values())
    assert len(rows) == 2
    assert rows[0]["queue_name"] == "openaleph-procrastinate"
    assert rows[0]["scheduled_at"] > datetime.now(UTC) + timedelta(seconds=290)
    assert rows[1]["scheduled_at"] is None


def test_make_runs_when_idle(app, made, monkeypatch):
    checked = busy(monkeypatch, False)
    run()
    assert checked == [("test", ["ingest", "analyze"])]
    assert made == ["test", "test"]
    assert not app.connector.jobs


def test_make_requeues_while_busy(app, made, monkeypatch):
    busy(monkeypatch, True)
    run(foo="bar")
    assert not made
    (row,) = app.connector.jobs.values()
    assert row["scheduled_at"] > datetime.now(UTC) + timedelta(seconds=290)
    assert unpack_job(row["args"]).context == {"foo": "bar"}


def test_make_wait_queues(monkeypatch):
    monkeypatch.setattr(
        defer.tasks.make, "wait", ["ingest", "translate", "openaleph-procrastinate"]
    )
    assert lakehouse.get_wait_queues() == ["ingest", "translate"]
    monkeypatch.setattr(defer.tasks.ingest, "queue", "ingest-prio")
    monkeypatch.setattr(defer.tasks.make, "wait", None)
    assert lakehouse.get_wait_queues() == ["ingest-prio", "analyze"]


def test_make_wait_from_env(monkeypatch):
    monkeypatch.setenv("OPENALEPH_MAKE_WAIT", "ingest, analyze,translate")
    assert DeferSettings().make.wait == ["ingest", "analyze", "translate"]
    monkeypatch.setenv("OPENALEPH_MAKE_WAIT", "")
    assert DeferSettings().make.wait is None
