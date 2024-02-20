from ting_file_management.priority_queue import PriorityQueue
import pytest


def test_basic_priority_queueing():
    queue = PriorityQueue()

    queue.enqueue({"qtd_linhas": 6})
    queue.enqueue({"qtd_linhas": 2})

    assert len(queue) == 2
    assert queue.search(0) == {"qtd_linhas": 2}
    assert queue.search(1) == {"qtd_linhas": 6}

    dequeued_item = queue.dequeue()
    assert dequeued_item == {"qtd_linhas": 2}

    assert len(queue) == 1

    with pytest.raises(IndexError):
        queue.search(1)
