
import unittest
import app


class TestOSResourceManager(unittest.TestCase):

    def setUp(self):
        self.processes = [
            {"pid": "P1", "arrival": 0, "burst": 5},
            {"pid": "P2", "arrival": 1, "burst": 3},
            {"pid": "P3", "arrival": 2, "burst": 6}
        ]

    # TC01 - FCFS Scheduling
    def test_fcfs(self):
        result = app.fcfs(self.processes)
        self.assertEqual(result[0]["waiting"], 0)
        self.assertEqual(result[1]["waiting"], 4)

    # TC02 - SJF Scheduling
    def test_sjf(self):
        result = app.sjf(self.processes)
        self.assertEqual(result[0]["pid"], "P1")
        self.assertEqual(result[1]["pid"], "P2")

    # TC03 - Round Robin
    def test_round_robin(self):
        result = app.round_robin(self.processes, 2)
        self.assertEqual(len(result), 3)

    # TC04 - First Fit
    def test_first_fit(self):
        blocks = [100, 500, 200]
        processes = [{"pid": "J1", "size": 212}]
        result, free = app.memory_allocation(blocks, processes, "first")
        self.assertEqual(result[0]["status"], "Allocated")

    # TC05 - Best Fit
    def test_best_fit(self):
        blocks = [100, 500, 200]
        processes = [{"pid": "J1", "size": 180}]
        result, free = app.memory_allocation(blocks, processes, "best")
        self.assertEqual(result[0]["status"], "Allocated")

    # TC06 - Banker's Algorithm
    def test_bankers_algorithm(self):
        available = [1]
        allocation = [[1]]
        maximum = [[1]]
        result = app.bankers_algorithm(available, allocation, maximum)
        self.assertTrue(result)

    # TC07 - Disk FCFS
    def test_disk_fcfs(self):
        requests = [98, 183, 37, 122, 14, 124, 65, 67]
        result = app.disk_scheduling(requests, 53, "FCFS", 200)
        self.assertEqual(result, 640)


if __name__ == "__main__":
    unittest.main()
