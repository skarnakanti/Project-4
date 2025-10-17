#!/usr/bin/env bash
set -euo pipefail

# Create a local CA and server/client certs with proper extensions

mkdir -p .

# 1) Create CA key and certificate
cat > ca.cnf <<EOF
[ req ]
default_bits       = 4096
prompt             = no
default_md         = sha256
distinguished_name = dn
x509_extensions    = v3_ca

[ dn ]
C = XX
ST = NA
L = NA
O = DemoCA
CN = Local Demo CA

[ v3_ca ]
basicConstraints = critical,CA:TRUE
keyUsage = critical,keyCertSign,cRLSign
subjectKeyIdentifier = hash
authorityKeyIdentifier = keyid:always,issuer
EOF

openssl genrsa -out ca.key 4096
openssl req -x509 -new -nodes -key ca.key -sha256 -days 825 -out ca.pem -config ca.cnf

# 2) Server key + CSR with SAN = localhost
cat > server.cnf <<EOF
[ req ]
default_bits       = 2048
prompt             = no
default_md         = sha256
req_extensions     = req_ext
distinguished_name = dn

[ dn ]
C = XX
ST = NA
L = NA
O = DemoServer
CN = localhost

[ req_ext ]
subjectAltName = @alt_names

[ alt_names ]
DNS.1 = localhost
IP.1 = 127.0.0.1
EOF

openssl genrsa -out server.key 2048
openssl req -new -key server.key -out server.csr -config server.cnf
openssl x509 -req -in server.csr -CA ca.pem -CAkey ca.key -CAcreateserial -out server.pem -days 825 -sha256 -extfile server.cnf -extensions req_ext

# 3) Client key + cert (optional)
openssl genrsa -out client.key 2048
openssl req -new -key client.key -subj "/CN=tiny-client" -out client.csr
openssl x509 -req -in client.csr -CA ca.pem -CAkey ca.key -CAcreateserial -out client.pem -days 825 -sha256

rm -f ca.cnf server.cnf server.csr client.csr ca.srl

echo "✅ Done. Generated valid CA + server + client certificates."
