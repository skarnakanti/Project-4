import sys, os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import socket
import ssl
from common.settings import (
    HOST, PORT, SERVER_CERT, SERVER_KEY, CA_FILE, REQUIRE_CLIENT_CERT
)

def make_ssl_context():
    ctx = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
    # only strong protocols by default in modern Python; we still disable old junk
    ctx.options |= ssl.OP_NO_SSLv2 | ssl.OP_NO_SSLv3 | ssl.OP_NO_COMPRESSION
    ctx.load_cert_chain(certfile=SERVER_CERT, keyfile=SERVER_KEY)

    if REQUIRE_CLIENT_CERT:
        ctx.verify_mode = ssl.CERT_REQUIRED
        ctx.load_verify_locations(cafile=CA_FILE)
    return ctx


def main():
    context = make_ssl_context()

    with socket.create_server((HOST, PORT)) as sock:
        print(f"[server] listening on tls://{HOST}:{PORT}")
        with context.wrap_socket(sock, server_side=True) as tls_sock:
            while True:
                try:
                    client_conn, addr = tls_sock.accept()
                    print(f"[server] got tls connection from {addr}")

                    # read a small message, echo something back
                    data = client_conn.recv(4096)
                    if not data:
                        client_conn.close()
                        continue

                    msg = data.decode("utf-8", errors="replace").strip()
                    print(f"[server] client says: {msg}")

                    reply = f"server received: {msg}\n"
                    client_conn.sendall(reply.encode("utf-8"))
                    client_conn.close()
                except KeyboardInterrupt:
                    print("\n[server] shutting down")
                    break


if __name__ == "__main__":
    main()
