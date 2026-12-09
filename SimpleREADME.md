# Queue Simulation Assignment

## Part 1: Hand-traced two-server FEL

This is a sample scenario. Use it for your assignment only if your instructor allows you to create your own scenario.

### Assumptions

- Both servers are idle at time 0.
- Customers are served FCFS.
- If both servers are idle, assign the customer to Server 1 first.
- Service time starts when a customer begins service.

### Scenario

| Customer | Arrival time | Service time |
|---|---:|---:|
| 1 | 0 | 4 |
| 2 | 1 | 2 |
| 3 | 2 | 2 |
| 4 | 6 | 1 |

### FEL trace

| Time | Event processed | Queue after event | Server 1 after event | Server 2 after event | FEL after event |
|---:|---|---|---|---|---|
| 0 | Customer 1 arrives and starts service | — | C1, departs at 4 | Idle | C2 arrives at 1; C3 arrives at 2; C1 departs at 4; C4 arrives at 6 |
| 1 | Customer 2 arrives and starts service | — | C1, departs at 4 | C2, departs at 3 | C3 arrives at 2; C2 departs at 3; C1 departs at 4; C4 arrives at 6 |
| 2 | Customer 3 arrives and joins queue | C3 | C1, departs at 4 | C2, departs at 3 | C2 departs at 3; C1 departs at 4; C4 arrives at 6 |
| 3 | Customer 2 departs; C3 starts on Server 2 | — | C1, departs at 4 | C3, departs at 5 | C1 departs at 4; C3 departs at 5; C4 arrives at 6 |
| 4 | Customer 1 departs | — | Idle | C3, departs at 5 | C3 departs at 5; C4 arrives at 6 |
| 5 | Customer 3 departs | — | Idle | Idle | C4 arrives at 6 |
| 6 | Customer 4 arrives and starts on Server 1 | — | C4, departs at 7 | Idle | C4 departs at 7 |
| 7 | Customer 4 departs | — | Idle | Idle | Empty |

### Final state

- Last customer leaves at time **7**.
- Server 1 is busy from 0–4 and 6–7: 5 busy time units.
- Server 1 idle time: 7 − 5 = **2 time units**.
- Server 2 is busy from 1–3 and 3–5: 4 busy time units.
- Server 2 idle time: 7 − 4 = **3 time units**.
- Customer 3 waits from time 2 to time 3: **1 time unit**.

## Part 2: M/M/1 simulation comparison

Run `queue_compare.py`. The script compares SimPy with a hand-coded FEL using the same random arrivals and service times.

The script currently uses example rates:
- Arrival rate λ = 0.8
- Service rate μ = 1.0
- Observation horizon = 1,000 time units

Replace the rates in the script with the rates from your course skeleton, if provided.

Paste the values printed by your run here:

| Measure | SimPy | Hand-coded FEL |
|---|---:|---:|
| Average queue wait |  2.4082 |  2.4082 |
| Server utilization | 74.41% | 74.41% |

Average queue wait is the time customers wait before service begins. Utilization is the fraction of the first 1,000 time units during which the server is busy.
