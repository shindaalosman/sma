# ==========================================
# CPU Scheduling Calculator
# FCFS and SJF Non-Preemptive
# CT, TAT, WT, RT
# ==========================================

processes = [
    {"name": "P1", "arrival": 0, "burst": 4, "priority": 2},
    {"name": "P2", "arrival": 0, "burst": 4, "priority": 5},
    {"name": "P3", "arrival": 2, "burst": 4, "priority": 5},
    {"name": "P4", "arrival": 2, "burst": 3, "priority": 2},
    {"name": "P5", "arrival": 4, "burst": 4, "priority": 5},
    {"name": "P6", "arrival": 5, "burst": 9, "priority": 2}
]


# ==========================================
# Calculate Results
# ==========================================

def calculate(ordered):

    current_time = 0
    results = []
    gantt = []

    for p in ordered:

        start_time = max(current_time, p["arrival"])

        ct = start_time + p["burst"]
        tat = ct - p["arrival"]
        wt = tat - p["burst"]
        rt = start_time - p["arrival"]

        results.append({
            "name": p["name"],
            "CT": ct,
            "TAT": tat,
            "WT": wt,
            "RT": rt
        })

        gantt.append(
            (p["name"], start_time, ct)
        )

        current_time = ct

    return results, gantt


# ==========================================
# FCFS Algorithm
# ==========================================

def fcfs(processes):

    ordered = sorted(
        processes,
        key=lambda p: (p["arrival"],
                       int(p["name"][1:]))
    )

    return calculate(ordered)


# ==========================================
# SJF Non-Preemptive Algorithm
# ==========================================

def sjf(processes):

    remaining = processes.copy()
    ordered = []
    current_time = 0

    while remaining:

        available = [
            p for p in remaining
            if p["arrival"] <= current_time
        ]

        if not available:

            current_time = min(
                p["arrival"] for p in remaining
            )
            continue

        selected = min(
            available,
            key=lambda p: (
                p["burst"],
                p["arrival"],
                int(p["name"][1:])
            )
        )

        ordered.append(selected)

        current_time += selected["burst"]

        remaining.remove(selected)

    return calculate(ordered)


# ==========================================
# Display Gantt Chart
# ==========================================

def display_gantt(gantt):

    print("\nGantt Chart:")

    for name, start, end in gantt:
        print(f"| {name} ", end="")

    print("|")

    print(gantt[0][1], end="")

    for name, start, end in gantt:
        print(f"    {end}", end="")

    print()


# ==========================================
# Display Results and Averages
# ==========================================

def display_results(title, results, gantt):

    print("\n" + "=" * 55)
    print(title)
    print("=" * 55)

    display_gantt(gantt)

    print("\nProcess\tCT\tTAT\tWT\tRT")
    print("-" * 45)

    for r in results:

        print(
            f"{r['name']}\t"
            f"{r['CT']}\t"
            f"{r['TAT']}\t"
            f"{r['WT']}\t"
            f"{r['RT']}"
        )

    avg_ct = sum(
        r["CT"] for r in results
    ) / len(results)

    avg_tat = sum(
        r["TAT"] for r in results
    ) / len(results)

    avg_wt = sum(
        r["WT"] for r in results
    ) / len(results)

    avg_rt = sum(
        r["RT"] for r in results
    ) / len(results)

    print("\nAverage CT  =", round(avg_ct, 2))
    print("Average TAT =", round(avg_tat, 2))
    print("Average WT  =", round(avg_wt, 2))
    print("Average RT  =", round(avg_rt, 2))


# ==========================================
# Main Program
# ==========================================

print("\nCPU SCHEDULING CALCULATOR")

print("\nInput Processes:")
print("Process\tArrival\tBurst\tPriority")

for p in processes:
    print(
        f"{p['name']}\t"
        f"{p['arrival']}\t"
        f"{p['burst']}\t"
        f"{p['priority']}"
    )


# Run FCFS

fcfs_results, fcfs_gantt = fcfs(processes)

display_results(
    "FCFS Algorithm",
    fcfs_results,
    fcfs_gantt
)


# Run SJF

sjf_results, sjf_gantt = sjf(processes)

display_results(
    "SJF Non-Preemptive Algorithm",
    sjf_results,
    sjf_gantt
)


print("\nProgram Completed Successfully!")
