# Two-Server-Queue

Here is a complete, step-by-step hand trace for a **Two-Server Queue (\(M/M/2\) or \(G/G/2\))** using the **Future Event List (FEL) Next-Event Engine** taught in Lectures 14 & 15.

---

### Scenario Setup & Operating Rules

* **Servers**: Server 1 (\(S_1\)) and Server 2 (\(S_2\)).
* **Selection Policy**:
  1. If **both servers are idle**, an arriving customer goes to **Server 1** (Primary/Senior server).
  2. If **Server 1 is busy** but **Server 2 is idle**, the customer goes to **Server 2**.
  3. If **both servers are busy**, the customer enters the waiting line (\(LQ\)).
* **State Variables**:
  * \(LQ(t)\): Number of customers waiting in line.
  * \(S_1(t)\): Server 1 status (\(0 = \text{Idle}, 1 = \text{Busy}\)).
  * \(S_2(t)\): Server 2 status (\(0 = \text{Idle}, 1 = \text{Busy}\)).

#### Customer Input Data:
* **C1**: Arrives at \(t=0\), Service Time = \(4\)
* **C2**: Arrives at \(t=2\), Service Time = \(5\)
* **C3**: Arrives at \(t=3\), Service Time = \(3\)
* **C4**: Arrives at \(t=5\), Service Time = \(2\)
* **C5**: Arrives at \(t=8\), Service Time = \(4\)

---

### 1. The Next-Event Engine Execution Table (FEL Clock View)

At each step, the simulation engine **peeks at the FEL**, advances `Clock` to the earliest scheduled event, updates the system state, and schedules any new events.

| Clock (\(t\)) | System State (\(LQ, S_1, S_2\)) | Future Event List (FEL) | Event Processed & Action Taken |
| :---: | :---: | :--- | :--- |
| **0** | \(LQ=0, S_1=1, S_2=0\) | \((A, 2, C2), (D_1, 4, C1)\) | **C1 Arrives**: Both servers idle. C1 enters \(S_1\). Schedules C2 arrival at \(t=2\) and C1 departure from \(S_1\) at \(t=4\). |
| **2** | \(LQ=0, S_1=1, S_2=1\) | \((A, 3, C3), (D_1, 4, C1), (D_2, 7, C2)\) | **C2 Arrives**: \(S_1\) is busy, but \(S_2\) is free. C2 enters \(S_2\). Schedules C3 arrival at \(t=3\) and C2 departure from \(S_2\) at \(t=7\). |
| **3** | \(LQ=1, S_1=1, S_2=1\) | \((D_1, 4, C1), (A, 5, C4), (D_2, 7, C2)\) | **C3 Arrives**: Both \(S_1\) and \(S_2\) are busy! C3 enters queue (\(LQ=1\)). Schedules C4 arrival at \(t=5\). |
| **4** | \(LQ=0, S_1=1, S_2=1\) | \((A, 5, C4), (D_1, 7, C3), (D_2, 7, C2)\) | **C1 Departs \(S_1\)**: \(S_1\) becomes free and immediately pulls C3 from queue (\(LQ\) drops to 0). Schedules C3 departure from \(S_1\) at \(t=4+3=7\). |
| **5** | \(LQ=1, S_1=1, S_2=1\) | \((D_1, 7, C3), (D_2, 7, C2), (A, 8, C5)\) | **C4 Arrives**: Both servers busy! C4 enters queue (\(LQ=1\)). Schedules C5 arrival at \(t=8\). |
| **7** | \(LQ=0, S_1=1, S_2=0\) | \((A, 8, C5), (D_1, 9, C4)\) | **C3 Departs \(S_1\) & C2 Departs \(S_2\)**: \(S_1\) pulls C4 from queue (\(LQ \to 0\), \(D_1\) scheduled at \(t=7+2=9\)). \(S_2\) queue is empty, so \(S_2\) becomes **Idle** (\(S_2=0\)). |
| **8** | \(LQ=0, S_1=1, S_2=1\) | \((D_1, 9, C4), (D_2, 12, C5)\) | **C5 Arrives**: \(S_1\) busy, but \(S_2\) is idle! C5 enters \(S_2\). Schedules C5 departure from \(S_2\) at \(t=8+4=12\). |
| **9** | \(LQ=0, S_1=0, S_2=1\) | \((D_2, 12, C5)\) | **C4 Departs \(S_1\)**: Queue is empty. \(S_1\) becomes **Idle** (\(S_1=0\)). |
| **12** | \(LQ=0, S_1=0, S_2=0\) | *(Empty)* | **C5 Departs \(S_2\)**: Queue is empty. \(S_2\) becomes **Idle**. System empty—Simulation Ends! |

---

### 2. The Customer Summary Table

By tracking each customer's arrival time, service start, server assignment, and departure time, we can compute exact system performance metrics:

| Customer | Arrival Time | Server Assigned | Service Starts | Service Duration | Service Ends | Wait Time in Queue | Total Time in System |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **C1** | 0 | **Server 1** | 0 | 4 | 4 | 0 | 4 |
| **C2** | 2 | **Server 2** | 2 | 5 | 7 | 0 | 5 |
| **C3** | 3 | **Server 1** | 4 | 3 | 7 | 1 | 4 |
| **C4** | 5 | **Server 1** | 7 | 2 | 9 | 2 | 4 |
| **C5** | 8 | **Server 2** | 8 | 4 | 12 | 0 | 4 |
| **Total** | — | — | — | **18** | — | **3** | **21** |

---

### 3. Summary Performance Metrics

* **Total Run Time**: \(12 \text{ time units}\)
* **Average Wait Time in Queue (\(w_Q\))**:  
  \[\frac{\text{Total Queue Wait Time}}{\text{Total Customers}} = \frac{3}{5} = \mathbf{0.6 \text{ time units}}\]
* **Probability of Waiting**:  
  \[\frac{\text{Customers Who Waited}}{\text{Total Customers}} = \frac{2}{5} = \mathbf{40\%} \quad \text{(C3 and C4 waited)}\]
* **Server 1 Utilization (\(\rho_1\))**:  
  \[\text{Busy intervals: } [0,4] \text{ and } [4,9] \implies 9 \text{ units busy} \implies \frac{9}{12} = \mathbf{75\%}\]
* **Server 2 Utilization (\(\rho_2\))**:  
  \[\text{Busy intervals: } [2,7] \text{ and } [8,12] \implies 9 \text{ units busy} \implies \frac{9}{12} = \mathbf{75\%}\]
