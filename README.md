# Two-Server Queue Hand Trace

This README presents a complete step-by-step hand trace of a **two-server queue** using the **Future Event List (FEL) Next-Event Engine**.

> **Legend:** `A` = arrival, `D₁` = Server 1 departure, `D₂` = Server 2 departure

## Scenario

### Servers

- **Server 1 (`S₁`)**: Primary server
- **Server 2 (`S₂`)**: Secondary server

### State Variables

| Variable | Meaning | Possible Values |
|:--|:--|:--|
| `LQ(t)` | Number of customers in the waiting line | 0 or more |
| `S₁(t)` | Status of Server 1 | `0` = idle, `1` = busy |
| `S₂(t)` | Status of Server 2 | `0` = idle, `1` = busy |

### Arrival and Service Assignment Rule

1. **Both servers idle**: The arrival enters **Server 1**.
2. **Server 1 busy, Server 2 idle**: The arrival enters **Server 2**.
3. **Both servers busy**: The arrival enters the waiting line (`LQ`).

If a server becomes idle and customers are waiting, the first queued customer immediately begins service on that server.

### Customer Data

| Customer | Arrival Time | Service Time |
|:--:|:--:|:--:|
| C1 | 0 | 4 |
| C2 | 2 | 5 |
| C3 | 3 | 3 |
| C4 | 5 | 2 |
| C5 | 8 | 4 |

## FEL Simulation Trace

The simulation clock advances to the earliest event in the Future Event List (FEL). The system state shown below is the state **after** each event is processed.

| Time | `LQ` | `S₁` | `S₂` | Future Event List after processing | Event and action |
|:--:|:--:|:--:|:--:|:--|:--|
| **0** | 0 | 1 | 0 | `(A, 2, C2)`, `(D₁, 4, C1)` | **C1 arrives:** C1 enters Server 1. C2's arrival and C1's departure are scheduled. |
| **2** | 0 | 1 | 1 | `(A, 3, C3)`, `(D₁, 4, C1)`, `(D₂, 7, C2)` | **C2 arrives:** Server 1 is busy, so C2 enters Server 2. C3's arrival and C2's departure are scheduled. |
| **3** | 1 | 1 | 1 | `(D₁, 4, C1)`, `(A, 5, C4)`, `(D₂, 7, C2)` | **C3 arrives:** Both servers are busy, so C3 enters the queue. C4's arrival is scheduled. |
| **4** | 0 | 1 | 1 | `(A, 5, C4)`, `(D₁, 7, C3)`, `(D₂, 7, C2)` | **C1 departs:** Server 1 becomes free and immediately starts C3. C3's departure is scheduled. |
| **5** | 1 | 1 | 1 | `(D₁, 7, C3)`, `(D₂, 7, C2)`, `(A, 8, C5)` | **C4 arrives:** Both servers are busy, so C4 enters the queue. C5's arrival is scheduled. |
| **7** | 0 | 1 | 0 | `(A, 8, C5)`, `(D₁, 9, C4)` | **C3 and C2 depart:** C3 leaves Server 1 and C2 leaves Server 2. C4 immediately starts on Server 1. |
| **8** | 0 | 1 | 1 | `(D₁, 9, C4)`, `(D₂, 12, C5)` | **C5 arrives:** Server 1 is busy, but Server 2 is idle, so C5 enters Server 2. C5's departure is scheduled. |
| **9** | 0 | 0 | 1 | `(D₂, 12, C5)` | **C4 departs:** Server 1 becomes idle because the queue is empty. |
| **12** | 0 | 0 | 0 | Empty | **C5 departs:** Server 2 becomes idle. The system is empty, so the simulation ends. |

## Customer Summary

| Customer | Arrival | Server | Service Start | Service Duration | Departure | Queue Wait | Time in System |
|:--:|:--:|:--:|:--:|:--:|:--:|:--:|:--:|
| C1 | 0 | 1 | 0 | 4 | 4 | 0 | 4 |
| C2 | 2 | 2 | 2 | 5 | 7 | 0 | 5 |
| C3 | 3 | 1 | 4 | 3 | 7 | 1 | 4 |
| C4 | 5 | 1 | 7 | 2 | 9 | 2 | 4 |
| C5 | 8 | 2 | 8 | 4 | 12 | 0 | 4 |
| **Total** | — | — | — | **18** | — | **3** | **21** |

## Performance Metrics

| Metric | Calculation | Result |
|:--|:--|:--:|
| Total run time | `12 - 0` | **12 time units** |
| Average queue wait, `Wq` | `(0 + 0 + 1 + 2 + 0) / 5` | **0.6 time units** |
| Probability of waiting | `2 waiting customers / 5 customers` | **40%** |
| Server 1 utilization | `9 busy units / 12 total units` | **75%** |
| Server 2 utilization | `9 busy units / 12 total units` | **75%** |

### Waiting Customers

- **C3** waited from time 3 to time 4: **1 time unit**
- **C4** waited from time 5 to time 7: **2 time units**

### Server Utilization

- **Server 1**: Busy from `[0, 9]` for 9 time units.
- **Server 2**: Busy from `[2, 7]` and `[8, 12]` for 9 time units in total.
