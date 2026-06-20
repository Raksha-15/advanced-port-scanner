import socket
import threading


COMMON_SERVICES = {
    20: "FTP Data",
    21: "FTP",
    22: "SSH",
    23: "Telnet",
    25: "SMTP",
    53: "DNS",
    80: "HTTP",
    110: "POP3",
    143: "IMAP",
    443: "HTTPS",
    445: "SMB",
    3306: "MySQL",
    5432: "PostgreSQL",
    3389: "RDP"
}


def grab_banner(target, port):

    try:

        sock = socket.socket(
            socket.AF_INET,
            socket.SOCK_STREAM
        )

        sock.settimeout(1)

        sock.connect((target, port))

        banner = sock.recv(
            1024
        ).decode(
            errors="ignore"
        ).strip()

        sock.close()

        return banner

    except:
        return "Banner Not Available"


def scan_port(
    target,
    port,
    results
):

    try:

        sock = socket.socket(
            socket.AF_INET,
            socket.SOCK_STREAM
        )

        sock.settimeout(0.1)

        result = sock.connect_ex(
            (target, port)
        )

        if result == 0:

            service = COMMON_SERVICES.get(
                port,
                "Unknown Service"
            )

            banner = grab_banner(
                target,
                port
            )

            results.append(
                (
                    port,
                    service,
                    banner
                )
            )

        sock.close()

    except:
        pass


def scan_ports(
    target,
    start_port,
    end_port
):

    results = []

    threads = []

    for port in range(
        start_port,
        end_port + 1
    ):

        thread = threading.Thread(
            target=scan_port,
            args=(
                target,
                port,
                results
            )
        )

        threads.append(thread)

        thread.start()

    for thread in threads:
        thread.join()

    results.sort()

    return results