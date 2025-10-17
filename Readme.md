# 🧠 Secure TLS Chat – Windows-Friendly Version

This is a **simple Python project** that demonstrates **secure online communication** using **TLS (Transport Layer Security)** to protect against **Man-in-the-Middle (MITM)** attacks.


---

## Folder Structure

```
Project-4/
├─ README.md
├─ certs/
│  ├─ make_certs.sh          # Script to generate CA, server, and client certs
│  ├─ ca.pem / ca.key        # Certificate Authority (CA) cert + key
│  ├─ server.pem / server.key # Server cert + key
│  ├─ client.pem / client.key # Client cert + key (optional for mTLS)
├─ common/
│  └─ settings.py            # Shared configuration file
├─ server/
│  └─ server.py              # TLS echo server
└─ client/
   └─ client.py              # TLS client
```

---

## 1. Requirements

You need:
- **Python 3.8+**
- **OpenSSL** (included on most systems)

Check them:
```bash
python --version
openssl version
```

---

## 2. Generate Certificates

Go into the `certs` folder and run the script:

```bash
cd certs
bash make_certs.sh
```

If you're on **Windows**, use Git Bash or WSL to run the script.

It generates:

| File | Description |
|------|--------------|
| `ca.key` / `ca.pem` | Certificate Authority (CA) files |
| `server.key` / `server.pem` | TLS certificate + key for the server |
| `client.key` / `client.pem` | TLS certificate + key for the client (optional) |

The CA now includes **proper key usage extensions**, so Python trusts it.

---

## 3. Run the Server

From the **project root folder**:

```bash
python server/server.py
```

If your system shows an error about `reuse_port`, don’t worry — the code is fixed for Windows.  
You should see this output:

```
[server] listening on tls://127.0.0.1:4443
```

---

## 4. Run the Client

Open another terminal (same folder) and run:

```bash
python client/client.py "Hello from client"
```

You should see:

```
[client] server replied: server received: Hello from client
```

---

## 5. How It Works

### Step 1 — Certificates
We create a **CA (Certificate Authority)** which signs both the **server** and **client** certificates.  
This lets them trust each other without depending on an external CA.

### Step 2 — TLS Handshake
When the client connects:
1. The server sends its certificate.
2. The client verifies it’s signed by our CA.
3. The connection is encrypted.

If a hacker tries to intercept, the client rejects the fake certificate because it’s not signed by our trusted CA.

### Step 3 — Secure Messaging
After TLS is set up, both sides send encrypted messages.  
No one can read or alter them in between (MITM protection).

---

## 6. Optional Advanced Features

You can toggle these settings in `common/settings.py`:

| Setting | Purpose | Default |
|----------|----------|----------|
| `REQUIRE_CLIENT_CERT` | Server requires client authentication (mTLS) | False |
| `USE_CLIENT_CERT` | Client presents certificate | False |
| `ENABLE_PINNING` | Enables server certificate fingerprint pinning | False |

If you turn on pinning, the client will print the fingerprint. Copy-paste it into `settings.py` under `PINNED_FINGERPRINT_HEX`.

---

## 7. MITM Protection Summary

| Security Mechanism | Description |
|--------------------|--------------|
| **TLS Encryption** | Data is encrypted end-to-end |
| **CA Validation** | Only trusted certificates allowed |
| **Hostname Check** | Ensures server identity matches certificate |
| **Certificate Pinning (optional)** | Locks client to a known fingerprint |
| **Mutual TLS (optional)** | Both sides verify each other |

Together, these make it extremely difficult for a man-in-the-middle attacker to impersonate either party.

---

## 8. Stopping the Server

Just hit **Ctrl + C** in the server terminal.

---
