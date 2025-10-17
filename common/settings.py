from pathlib import Path
BASE_DIR = Path(__file__).resolve().parents[1]

HOST = "127.0.0.1"
PORT = 4443

CERTS_DIR = BASE_DIR / "certs"
CA_FILE = str(CERTS_DIR / "ca.pem")
SERVER_CERT = str(CERTS_DIR / "server.pem")
SERVER_KEY = str(CERTS_DIR / "server.key")
CLIENT_CERT = str(CERTS_DIR / "client.pem")
CLIENT_KEY = str(CERTS_DIR / "client.key")

# If you want to require client certs on the server (mTLS), flip this on:
REQUIRE_CLIENT_CERT = False

# If you want the client to present a certificate (for mTLS), flip this on:
USE_CLIENT_CERT = False

ENABLE_PINNING = False
PINNED_FINGERPRINT_HEX = ""  
