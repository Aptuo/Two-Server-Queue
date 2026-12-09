import heapq
import random
from collections import deque

import simpy

HORIZON = 1000.0

# Example rates: replace with your course's rates if provided.
LAMBDA = 0.8  # arrivals per time unit
MU = 1.0      # services per time unit

if LAMBDA <= 0 or MU <= 0:
    raise ValueError("LAMBDA and MU must be positive.")


def make_inputs():
    """Generate identical arrival and service inputs for both models."""
    arrival_rng = random.Random(42)
    service_rng = random.Random(43)

    arrivals = []
    services = []
    time = 0.0

    while True:
        time += arrival_rng.expovariate(LAMBDA)

        # Only include arrivals strictly before the observation horizon.
        if time >= HORIZON:
            break

        arrivals.append(time)
        services.append(service_rng.expovariate(MU))

    return arrivals, services


def simpy_customer(env, server, customer_id, arrival, service, records):
    yield env.timeout(arrival)
    arrived = env.now

    with server.request() as request:
        yield request
        started = env.now
        yield env.timeout(service)
        finished = env.now

    records[customer_id] = [arrived, started, finished]


def run_simpy(arrivals, services):
    env = simpy.Environment()
    server = simpy.Resource(env, capacity=1)
    records = {}

    for customer_id, (arrival, service) in enumerate(zip(arrivals, services)):
        env.process(
            simpy_customer(
                env, server, customer_id, arrival, service, records
            )
        )

    # Observe the queue through time 1,000.
    env.run(until=HORIZON)

    # Finish customers who arrived before the horizon so their waits
    # can be measured. No further arrivals are added during this drain.
    env.run()

    return records


def run_fel(arrivals, services):
    """Hand-coded M/M/1 model using a Future Event List."""
    events = []
    sequence = 0

    # Event tuple: (time, priority, sequence, event_type, customer_id)
    # Priority 0 processes departures before arrivals at an exact tie.
    for customer_id, arrival in enumerate(arrivals):
        heapq.heappush(
            events,
            (arrival, 1, sequence, "arrival", customer_id),
        )
        sequence += 1

    waiting = deque()
    records = {}
    server_busy = False

    def start_service(customer_id, start_time):
        nonlocal sequence, server_busy

        server_busy = True
        arrived = records[customer_id][0]
        records[customer_id] = [arrived, start_time, None]

        departure_time = start_time + services[customer_id]
        heapq.heappush(
            events,
            (departure_time, 0, sequence, "departure", customer_id),
        )
        sequence += 1

    while events:
        time, _, _, event_type, customer_id = heapq.heappop(events)

        if event_type == "arrival":
            records[customer_id] = [time, None, None]

            if not server_busy:
                start_service(customer_id, time)
            else:
                waiting.append(customer_id)

        else:  # departure
            arrived, started, _ = records[customer_id]
            records[customer_id] = [arrived, started, time]
            server_busy = False

            if waiting:
                next_customer = waiting.popleft()
                start_service(next_customer, time)

    return records


def calculate_metrics(records):
    waits = [
        started - arrived
        for arrived, started, _ in records.values()
    ]
    average_wait = sum(waits) / len(waits) if waits else 0.0

    # Count only busy time overlapping the observation interval [0, 1000].
    busy_time = sum(
        max(0.0, min(finished, HORIZON) - max(started, 0.0))
        for _, started, finished in records.values()
    )
    utilization = busy_time / HORIZON

    return average_wait, utilization


def main():
    arrivals, services = make_inputs()

    simpy_records = run_simpy(arrivals, services)
    fel_records = run_fel(arrivals, services)

    simpy_wait, simpy_util = calculate_metrics(simpy_records)
    fel_wait, fel_util = calculate_metrics(fel_records)

    print(f"Customers arriving before time {HORIZON:g}: {len(arrivals)}")
    print()
    print(f"{'Measure':<24} | {'SimPy':>12} | {'Hand-coded FEL':>16}")
    print("-" * 24 + "-+-" + "-" * 12 + "-+-" + "-" * 16)
    print(
        f"{'Average queue wait':<24} | "
        f"{simpy_wait:>12.4f} | {fel_wait:>16.4f}"
    )
    print(
        f"{'Server utilization':<24} | "
        f"{simpy_util:>11.2%} | {fel_util:>15.2%}"
    )


if __name__ == "__main__":
    main()
