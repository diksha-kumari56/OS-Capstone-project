def fcfs(processes):
    processes = sorted(processes, key=lambda p: p["arrival"])

    current_time = 0
    results = []

    for p in processes:
        start = max(current_time, p["arrival"])
        finish = start + p["burst"]

        waiting = start - p["arrival"]
        turnaround = finish - p["arrival"]

        results.append({
            "pid": p["pid"],
            "waiting": waiting,
            "turnaround": turnaround,
            "finish": finish
        })

        current_time = finish

    return results

def sjf(processes):
    pending = processes.copy()
    current_time = 0
    results = []

    while pending:
        ready = [
            p for p in pending
            if p["arrival"] <= current_time
        ]

        if not ready:
            current_time = min(p["arrival"] for p in pending)
            continue

        process = min(ready, key=lambda p: p["burst"])

        start = current_time
        finish = start + process["burst"]

        waiting = start - process["arrival"]
        turnaround = finish - process["arrival"]

        results.append({
            "pid": process["pid"],
            "waiting": waiting,
            "turnaround": turnaround,
            "finish": finish
        })

        current_time = finish
        pending.remove(process)

    return results

def round_robin(processes, quantum):

    pending = sorted(processes, key=lambda p: p["arrival"])

    remaining = {
        p["pid"]: p["burst"] for p in pending
    }

    current_time = 0
    queue = []
    index = 0
    completion = {}

    while index < len(pending) or queue:

        if not queue and index < len(pending):
            current_time = max(
                current_time,
                pending[index]["arrival"]
            )

        while (index < len(pending)
               and pending[index]["arrival"] <= current_time):
            queue.append(pending[index]["pid"])
            index += 1

        pid = queue.pop(0)

        execution = min(quantum, remaining[pid])

        current_time += execution
        remaining[pid] -= execution

        while (index < len(pending)
               and pending[index]["arrival"] <= current_time):
            queue.append(pending[index]["pid"])
            index += 1

        if remaining[pid] > 0:
            queue.append(pid)
        else:
            completion[pid] = current_time

    results = []

    for p in pending:
        finish = completion[p["pid"]]

        turnaround = finish - p["arrival"]
        waiting = turnaround - p["burst"]

        results.append({
            "pid": p["pid"],
            "waiting": waiting,
            "turnaround": turnaround,
            "finish": finish
        })

    return results

def calculate_average(results):
    n = len(results)

    avg_waiting = sum(p["waiting"] for p in results) / n
    avg_turnaround = sum(p["turnaround"] for p in results) / n

    return avg_waiting, avg_turnaround
def memory_allocation(blocks, processes, strategy):

    free_blocks = blocks.copy()
    results = []

    for process in processes:

        allocated = False

        if strategy == "first":
            for i in range(len(free_blocks)):

                if free_blocks[i] >= process["size"]:
                    free_blocks[i] -= process["size"]
                    allocated = True
                    break

        elif strategy == "best":
            candidates = [
                i for i in range(len(free_blocks))
                if free_blocks[i] >= process["size"]
            ]

            if candidates:
                index = min(
                    candidates,
                    key=lambda i: free_blocks[i] - process["size"]
                )

                free_blocks[index] -= process["size"]
                allocated = True

        results.append({
            "pid": process["pid"],
            "size": process["size"],
            "status": "Allocated" if allocated else "Rejected"
        })

    return results, free_blocks

def memory_demo():

    blocks = [150, 400, 250, 350, 550]

    processes = [
        {"pid": "J1", "size": 180},
        {"pid": "J2", "size": 320},
        {"pid": "J3", "size": 120},
        {"pid": "J4", "size": 450}
    ]

    print("\nMEMORY MANAGEMENT SIMULATION")

    for strategy in ["first", "best"]:

        results, free_blocks = memory_allocation(
            blocks, processes, strategy
        )

        print("\nStrategy:", strategy.upper())
        print("PID\tSize\tStatus")

        for p in results:
            print(
                p["pid"], "\t",
                p["size"], "\t",
                p["status"]
            )

        print("Remaining Free Blocks:", free_blocks)

def bankers_algorithm(available, allocation, maximum):

    n = len(allocation)
    need = []

    for i in range(n):
        row = []

        for j in range(len(available)):
            row.append(
                maximum[i][j] - allocation[i][j]
            )

        need.append(row)

    work = available.copy()
    finish = [False] * n
    safe_sequence = []

    while len(safe_sequence) < n:
        found = False

        for i in range(n):

            if not finish[i]:

                if all(
                    need[i][j] <= work[j]
                    for j in range(len(work))
                ):

                    for j in range(len(work)):
                        work[j] += allocation[i][j]

                    safe_sequence.append("P" + str(i))
                    finish[i] = True
                    found = True

        if not found:
            break

    print("\nDEADLOCK MANAGEMENT")
    print("\nNeed Matrix:")

    for row in need:
        print(row)

    if all(finish):
        print("\nSystem is in SAFE state")
        print("Safe Sequence:", " -> ".join(safe_sequence))
    else:
        print("\nSystem is in UNSAFE state")
        print("Processes cannot all complete safely.")

    return all(finish)

def deadlock_demo():

    available = [2, 1, 1]

    allocation = [
        [1, 0, 1],
        [0, 1, 0],
        [1, 1, 0],
        [0, 0, 1],
        [1, 0, 0]
    ]

    maximum = [
        [2, 1, 1],
        [1, 2, 1],
        [2, 1, 2],
        [1, 1, 1],
        [2, 1, 1]
    ]

    print("\nDEADLOCK MANAGEMENT")

    bankers_algorithm(
        available,
        allocation,
        maximum
    )


def disk_scheduling(requests, head, algorithm, disk_size):

    pending = requests.copy()
    order = []

    if algorithm == "FCFS":
        order = pending

    elif algorithm == "SSTF":

        position = head

        while pending:

            nearest = min(
                pending,
                key=lambda x: abs(x - position)
            )

            order.append(nearest)
            pending.remove(nearest)
            position = nearest

    elif algorithm == "SCAN":

        left = sorted(
            [x for x in pending if x < head],
            reverse=True
        )

        right = sorted(
            [x for x in pending if x >= head]
        )

        order = right + left

        if left:
            order = right + [disk_size - 1] + left

    else:
        print("Invalid algorithm")
        return

    total_seek = 0
    position = head

    for cylinder in order:

        distance = abs(cylinder - position)
        total_seek += distance
        position = cylinder

    print("\nAlgorithm:", algorithm)
    print("Head Movement Order:", order)
    print("Total Seek Operations:", total_seek)

    return total_seek


def disk_demo():

    requests = [90, 170, 35, 120, 10, 130, 60, 70]

    head = 50
    disk_size = 200

    print("\nDISK SCHEDULING SIMULATION")

    for algorithm in ["FCFS", "SSTF", "SCAN"]:

        disk_scheduling(
            requests,
            head,
            algorithm,
            disk_size
        )


def main():

    processes = [
        {"pid": "P1", "arrival": 0, "burst": 5},
        {"pid": "P2", "arrival": 1, "burst": 3},
        {"pid": "P3", "arrival": 2, "burst": 6},
        {"pid": "P4", "arrival": 4, "burst": 2}
    ]

    def cpu_demo():

        print("\nCPU SCHEDULING SIMULATION")

        for name, algorithm in [
            ("FCFS", fcfs),
            ("SJF", sjf),
            ("Round Robin", lambda p: round_robin(p, 2))
        ]:

            results = algorithm(processes)
            avg_waiting, avg_turnaround = calculate_average(results)

            print("\nAlgorithm:", name)
            print("PID\tWaiting\tTurnaround")

            for p in results:
                print(
                    p["pid"], "\t",
                    p["waiting"], "\t",
                    p["turnaround"]
                )

            print("Average Waiting Time:", round(avg_waiting, 2))
            print("Average Turnaround Time:", round(avg_turnaround, 2))

    while True:

        print("\n==============================")
        print("       OS RESOURCE MANAGER")
        print("==============================")

        print("1. CPU Scheduling")
        print("2. Memory Management")
        print("3. Deadlock Management")
        print("4. Disk Scheduling")
        print("5. Run Complete Simulation")
        print("6. Exit")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            cpu_demo()

        elif choice == "2":
            memory_demo()

        elif choice == "3":
            deadlock_demo()

        elif choice == "4":
            disk_demo()

        elif choice == "5":
            cpu_demo()
            memory_demo()
            deadlock_demo()
            disk_demo()

        elif choice == "6":
            print("\nThank you for using OS Resource Simulator")
            break

        else:
            print("\nInvalid choice! Please enter 1 to 6.")


if __name__ == "__main__":
    main()


