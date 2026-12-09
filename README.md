# Two-Server Queue Hand Trace

This README presents a complete step-by-step hand trace of a **two-server queue** using the **Future Event List (FEL) Next-Event Engine**.

> **Legend:** `A` = arrival, `D₁` = Server 1 departure, `D₂` = Server 2 departure

## Scenario

### Servers

- **Server 1 (`S₁`)**: Primary server
- **Server 2 (`S₂`)**: Secondary server

### State Variables

<table>
  <thead>
    <tr><th>Variable</th><th>Meaning</th><th>Possible Values</th></tr>
  </thead>
  <tbody>
    <tr><td><code>LQ(t)</code></td><td>Number of customers in the waiting line</td><td>0 or more</td></tr>
    <tr><td><code>S₁(t)</code></td><td>Status of Server 1</td><td><code>0</code> = idle, <code>1</code> = busy</td></tr>
    <tr><td><code>S₂(t)</code></td><td>Status of Server 2</td><td><code>0</code> = idle, <code>1</code> = busy</td></tr>
  </tbody>
</table>

### Arrival and Service Assignment Rule

1. **Both servers idle**: The arrival enters **Server 1**.
2. **Server 1 busy, Server 2 idle**: The arrival enters **Server 2**.
3. **Both servers busy**: The arrival enters the waiting line (`LQ`).

If a server becomes idle and customers are waiting, the first queued customer immediately begins service on that server.

### Customer Data

<table>
  <thead>
    <tr><th>Customer</th><th>Arrival Time</th><th>Service Time</th></tr>
  </thead>
  <tbody>
    <tr><td>C1</td><td>0</td><td>4</td></tr>
    <tr><td>C2</td><td>2</td><td>5</td></tr>
    <tr><td>C3</td><td>3</td><td>3</td></tr>
    <tr><td>C4</td><td>5</td><td>2</td></tr>
    <tr><td>C5</td><td>8</td><td>4</td></tr>
  </tbody>
</table>

## FEL Simulation Trace

The simulation clock advances to the earliest event in the Future Event List (FEL). The system state shown below is the state **after** each event is processed.

<table>
  <thead>
    <tr><th>Time</th><th><code>LQ</code></th><th><code>S₁</code></th><th><code>S₂</code></th><th>Future Event List after processing</th><th>Event and action</th></tr>
  </thead>
  <tbody>
    <tr><td><strong>0</strong></td><td>0</td><td>1</td><td>0</td><td><code>(A, 2, C2)</code>, <code>(D₁, 4, C1)</code></td><td><strong>C1 arrives:</strong> C1 enters Server 1. C2's arrival and C1's departure are scheduled.</td></tr>
    <tr><td><strong>2</strong></td><td>0</td><td>1</td><td>1</td><td><code>(A, 3, C3)</code>, <code>(D₁, 4, C1)</code>, <code>(D₂, 7, C2)</code></td><td><strong>C2 arrives:</strong> Server 1 is busy, so C2 enters Server 2. C3's arrival and C2's departure are scheduled.</td></tr>
    <tr><td><strong>3</strong></td><td>1</td><td>1</td><td>1</td><td><code>(D₁, 4, C1)</code>, <code>(A, 5, C4)</code>, <code>(D₂, 7, C2)</code></td><td><strong>C3 arrives:</strong> Both servers are busy, so C3 enters the queue. C4's arrival is scheduled.</td></tr>
    <tr><td><strong>4</strong></td><td>0</td><td>1</td><td>1</td><td><code>(A, 5, C4)</code>, <code>(D₁, 7, C3)</code>, <code>(D₂, 7, C2)</code></td><td><strong>C1 departs:</strong> Server 1 becomes free and immediately starts C3. C3's departure is scheduled.</td></tr>
    <tr><td><strong>5</strong></td><td>1</td><td>1</td><td>1</td><td><code>(D₁, 7, C3)</code>, <code>(D₂, 7, C2)</code>, <code>(A, 8, C5)</code></td><td><strong>C4 arrives:</strong> Both servers are busy, so C4 enters the queue. C5's arrival is scheduled.</td></tr>
    <tr><td><strong>7</strong></td><td>0</td><td>1</td><td>0</td><td><code>(A, 8, C5)</code>, <code>(D₁, 9, C4)</code></td><td><strong>C3 and C2 depart:</strong> C3 leaves Server 1 and C2 leaves Server 2. C4 immediately starts on Server 1.</td></tr>
    <tr><td><strong>8</strong></td><td>0</td><td>1</td><td>1</td><td><code>(D₁, 9, C4)</code>, <code>(D₂, 12, C5)</code></td><td><strong>C5 arrives:</strong> Server 1 is busy, but Server 2 is idle, so C5 enters Server 2. C5's departure is scheduled.</td></tr>
    <tr><td><strong>9</strong></td><td>0</td><td>0</td><td>1</td><td><code>(D₂, 12, C5)</code></td><td><strong>C4 departs:</strong> Server 1 becomes idle because the queue is empty.</td></tr>
    <tr><td><strong>12</strong></td><td>0</td><td>0</td><td>0</td><td>Empty</td><td><strong>C5 departs:</strong> Server 2 becomes idle. The system is empty, so the simulation ends.</td></tr>
  </tbody>
</table>

## Customer Summary

<table>
  <thead>
    <tr><th>Customer</th><th>Arrival</th><th>Server</th><th>Service Start</th><th>Service Duration</th><th>Departure</th><th>Queue Wait</th><th>Time in System</th></tr>
  </thead>
  <tbody>
    <tr><td>C1</td><td>0</td><td>1</td><td>0</td><td>4</td><td>4</td><td>0</td><td>4</td></tr>
    <tr><td>C2</td><td>2</td><td>2</td><td>2</td><td>5</td><td>7</td><td>0</td><td>5</td></tr>
    <tr><td>C3</td><td>3</td><td>1</td><td>4</td><td>3</td><td>7</td><td>1</td><td>4</td></tr>
    <tr><td>C4</td><td>5</td><td>1</td><td>7</td><td>2</td><td>9</td><td>2</td><td>4</td></tr>
    <tr><td>C5</td><td>8</td><td>2</td><td>8</td><td>4</td><td>12</td><td>0</td><td>4</td></tr>
    <tr><td><strong>Total</strong></td><td>—</td><td>—</td><td>—</td><td><strong>18</strong></td><td>—</td><td><strong>3</strong></td><td><strong>21</strong></td></tr>
  </tbody>
</table>

## Performance Metrics

<table>
  <thead>
    <tr><th>Metric</th><th>Calculation</th><th>Result</th></tr>
  </thead>
  <tbody>
    <tr><td>Total run time</td><td><code>12 - 0</code></td><td><strong>12 time units</strong></td></tr>
    <tr><td>Average queue wait, <code>Wq</code></td><td><code>(0 + 0 + 1 + 2 + 0) / 5</code></td><td><strong>0.6 time units</strong></td></tr>
    <tr><td>Probability of waiting</td><td><code>2 waiting customers / 5 customers</code></td><td><strong>40%</strong></td></tr>
    <tr><td>Server 1 utilization</td><td><code>9 busy units / 12 total units</code></td><td><strong>75%</strong></td></tr>
    <tr><td>Server 2 utilization</td><td><code>9 busy units / 12 total units</code></td><td><strong>75%</strong></td></tr>
  </tbody>
</table>

### Waiting Customers

- **C3** waited from time 3 to time 4: **1 time unit**
- **C4** waited from time 5 to time 7: **2 time units**

### Server Utilization

- **Server 1**: Busy from `[0, 9]` for 9 time units.
- **Server 2**: Busy from `[2, 7]` and `[8, 12]` for 9 time units in total.
