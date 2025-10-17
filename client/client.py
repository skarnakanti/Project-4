import sys, os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import socket
import ssl
import sys
import hashlib
from common.settings import (
    HOST, PORT, CA_FILE, USE_CLIENT_CERT, CLIENT_CERT, CLIENT_KEY,
    ENABLE_PINNING, PINNED_FINGERPRINT_HEX
)

def get_server_fingerprint_hex(der_cert: bytes) -> str:
    # SHA-256 is normal these days for pinning
    return hashlib.sha256(der_cert).hexdigest().upper()


def make_ssl_context():
    # "create_default_context" already sets sane secure defaults (ciphers, TLS versions)
    ctx = ssl.create_default_context(purpose=ssl.Purpose.SERVER_AUTH, cafile=CA_FILE)
    ctx.check_hostname = True  # important: defends against MITM with wrong hostname
    if USE_CLIENT_CERT:
        ctx.load_cert_chain(certfile=CLIENT_CERT, keyfile=CLIENT_KEY)
    return ctx


def main():
    message = "hello" if len(sys.argv) < 2 else " ".join(sys.argv[1:])
    context = make_ssl_context()

    with socket.create_connection((HOST, PORT)) as sock:
        with context.wrap_socket(sock, server_hostname="localhost") as tls_sock:
            if ENABLE_PINNING:
                der_cert = tls_sock.getpeercert(binary_form=True)
                actual_fp = get_server_fingerprint_hex(der_cert)
                expected_fp = (PINNED_FINGERPRINT_HEX or "").replace(":", "").upper()

                if not expected_fp:
                    print("[client] pinning is ON but no fingerprint set.")
                    print(f"[client] here's the server's SHA-256 fingerprint, copy-paste into settings.py:")
                    print(actual_fp)
                    return

                if actual_fp != expected_fp:
                    raise ssl.SSLError(
                        f"PINNING ERROR: expected {expected_fp}, got {actual_fp}"
                    )

            # send the message and print the reply
            tls_sock.sendall((message + "\n").encode("utf-8"))
            reply = tls_sock.recv(4096).decode("utf-8", errors="replace").strip()
            print(f"[client] server replied: {reply}")


if __name__ == "__main__":
    main()
