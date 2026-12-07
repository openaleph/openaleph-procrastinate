from collections import defaultdict
from typing import Generator, Iterable

from openaleph_procrastinate.manage.db import get_db
from openaleph_procrastinate.model import (
    SYSTEM_DATASET,
    BatchStatus,
    DatasetStatus,
    QueueStatus,
    TaskStatus,
)

DEFAULT_BACH = "default"


def _gather_status(
    dataset: str | None = None,
    batch: str | None = None,
    active_only: bool | None = True,
) -> Generator[DatasetStatus, None, None]:
    db = get_db()
    tree = lambda: defaultdict(tree)  # noqa: E731
    data = tree()
    for (
        dataset_name,
        batch_name,
        queue,
        task,
        status,
        jobs,
        min_ts,
        max_ts,
    ) in db.iterate_status(dataset, batch=batch, active_only=active_only):
        data[dataset_name][batch_name][queue][task]["counts"][status] = jobs
        data[dataset_name][batch_name][queue][task]["min_ts"][status] = min_ts
        data[dataset_name][batch_name][queue][task]["max_ts"][status] = max_ts

    for dataset_name, batches in data.items():
        dataset_status = DatasetStatus(name=dataset_name or SYSTEM_DATASET)
        for batch_name, queues in batches.items():
            batch_status = BatchStatus(name=batch_name or DEFAULT_BACH)
            for queue, tasks in queues.items():
                queue_status = QueueStatus(name=queue)
                for task, stats in tasks.items():
                    min_ts_ = [v for v in stats["min_ts"].values() if v is not None]
                    max_ts_ = [v for v in stats["max_ts"].values() if v is not None]
                    min_ts = min(min_ts_) if min_ts_ else None
                    max_ts = max(max_ts_) if max_ts_ else None
                    task_status = TaskStatus(
                        name=task,
                        **stats["counts"],
                        min_ts=min_ts,
                        max_ts=max_ts,
                    )
                    queue_status.add_child_stats(task_status)
                    queue_status.tasks.append(task_status)
                batch_status.add_child_stats(queue_status)
                batch_status.queues.append(queue_status)
            dataset_status.add_child_stats(batch_status)
            dataset_status.batches.append(batch_status)
        yield dataset_status


def get_status(active_only: bool | None = True) -> Generator[DatasetStatus, None, None]:
    yield from _gather_status(active_only=active_only)


def get_dataset_status(
    dataset: str, batch: str | None = None, active_only: bool | None = True
) -> DatasetStatus:
    """Status of a dataset, optionally only of one of its batches"""
    for status in _gather_status(dataset, batch=batch, active_only=active_only):
        return status
    return DatasetStatus(name=dataset)


def get_batch_status(
    dataset: str, batch: str, active_only: bool | None = True
) -> BatchStatus:
    """Status of one batch of a dataset. With `active_only`, a batch without
    jobs left in 'todo' or 'doing' is empty."""
    for status in get_dataset_status(dataset, batch, active_only).batches:
        return status
    return BatchStatus(name=batch)


def is_dataset_busy(dataset: str, queues: Iterable[str]) -> bool:
    """Whether the dataset has jobs in 'todo' or 'doing' in any of the queues.
    Scheduled jobs count as 'todo'."""
    db = get_db()
    for queue in queues:
        for status in ("todo", "doing"):
            for row in db.iterate_status(
                dataset, queue=queue, status=status, active_only=False
            ):
                if row[5]:
                    return True
    return False
