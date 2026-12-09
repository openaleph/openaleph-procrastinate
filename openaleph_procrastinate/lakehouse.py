"""
Run `ftm-lakehouse make` for a dataset once the work queued for it is done.

Defer it at the end of a crawl, after the files are queued for ingest:

Example:
    ```python
    from openaleph_procrastinate import defer

    defer.make(app, "my_dataset")
    ```

Run the worker:

Example:
    ```bash
    export PROCRASTINATE_APP=openaleph_procrastinate.lakehouse.app
    procrastinate worker -q openaleph-procrastinate
    ```

The docker image `ghcr.io/openaleph/openaleph-procrastinate` runs this worker
by default; it needs `PROCRASTINATE_DB_URI` and `LAKEHOUSE_URI`.
"""

from anystore.logging import get_logger
from ftm_lakehouse import operation

from openaleph_procrastinate import defer
from openaleph_procrastinate.app import make_app
from openaleph_procrastinate.manage.status import is_dataset_busy
from openaleph_procrastinate.model import DatasetJob
from openaleph_procrastinate.tasks import task

log = get_logger(__name__)
app = make_app(__name__)


def get_wait_queues() -> list[str]:
    """The queues `make` waits for, never its own"""
    tasks = defer.tasks
    queues = tasks.make.wait or [tasks.ingest.queue, tasks.analyze.queue]
    return [q for q in queues if q != tasks.make.queue]


@task(app=app, retry=defer.tasks.make.retries)
def make(job: DatasetJob) -> None:
    """Optimize and make the dataset if no job for it is left in the
    `OPENALEPH_MAKE_WAIT` queues, otherwise check again in
    `OPENALEPH_MAKE_INTERVAL` seconds. A dataset whose queues never drain is
    never made."""
    queues = get_wait_queues()
    if is_dataset_busy(job.dataset, queues):
        job.log.info("Dataset busy, checking again later", queues=queues)
        defer.make(app, job.dataset, defer.tasks.make.interval, **job.context)
        return
    job.log.info("Making dataset ...")
    operation.optimize(job.dataset)
    operation.make(job.dataset)
