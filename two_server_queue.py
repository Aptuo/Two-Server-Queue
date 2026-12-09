import simpy


def customer(env, name, servers, arrival_time, service_duration, results):
    """Simulate one customer's arrival, queueing, and service."""
    # Hold the customer process until the arrival clock time.
    yield env.timeout(arrival_time - env.now)
    arrival_clock = env.now

    # Request one of the two available servers. If both are busy, wait in queue.
    with servers.request() as request:
        yield request
        start_clock = env.now
        wait_time = start_clock - arrival_clock

        # Hold the server for the service duration.
        yield env.timeout(service_duration)
        end_clock = env.now

        # Record customer performance metrics.
        results.append(
            {
                "name": name,
                "arrival": arrival_clock,
                "start": start_clock,
                "end": end_clock,
                "wait": wait_time,
            }
        )


def run_two_server_queue():
    """Run the sample two-server queue and return customer metrics."""
    env = simpy.Environment()
    servers = simpy.Resource(env, capacity=2)
    results = []

    # Input dataset from the hand-trace table: (name, arrival, duration).
    customer_data = [
        ("C1", 0, 4),
        ("C2", 2, 5),
        ("C3", 3, 3),
        ("C4", 5, 2),
        ("C5", 8, 4),
    ]

    # Schedule all customer processes in the environment.
    for name, arrival, duration in customer_data:
        env.process(customer(env, name, servers, arrival, duration, results))

    # Run the next-event engine until all events have been processed.
    env.run()
    return results


if __name__ == "__main__":
    for customer_result in run_two_server_queue():
        print(customer_result)
