import socket


def check_tcp_connection(
    host: str,
    port: int,
    timeout: float = 3
) -> dict[str, str | int]:
    """
    Checks whether a TCP service is reachable.
    """

    try:
        connection = socket.create_connection(
            (host, port),
            timeout=timeout
        )

        connection.close()

        status = "AVAILABLE"

    except (socket.timeout, OSError):
        status = "UNAVAILABLE"

    return {
        "host": host,
        "port": port,
        "status": status
    }


if __name__ == "__main__":

    services = [
        ("google.com", 443),
        ("google.com", 80),
        ("localhost", 9999)
    ]

    print("\n--- TCP NETWORK MONITORING RESULTS ---")

    for host, port in services:

        result = check_tcp_connection(host, port)

        print(
            f"{result['host']}:{result['port']} "
            f"- {result['status']}"
        )