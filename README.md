# XVLESS — VLESS + Reality Link Generation (Public)

This repository **only** shows how a VLESS + Reality link is constructed.
It does **not** contain any private server data, tokens, or infrastructure details.

## What this proves
- The client uses **VLESS + Reality** parameters in the share link
- Traffic is encrypted by the Reality transport; the server and client perform a secure handshake
- The link does not expose your internal traffic or private keys

## What is NOT included
- No server IPs/domains
- No private keys
- No X-UI endpoints
- No bot logic or product internals

## How link generation works
The link follows this format:

```
vless://<UUID>@<HOST>:<PORT>?type=tcp&security=reality&pbk=<PUBLIC_KEY>&fp=chrome&sni=<SERVER_NAME>&sid=<SHORT_ID>&spx=/#[remark]
```

Key parameters:
- `pbk` — server public key (safe to share)
- `sid` — short id for Reality
- `sni` — server name for TLS handshake
- `fp` — TLS fingerprint (e.g., `chrome`)

## Example usage

```
python3 generate_link.py \
  --uuid "00000000-0000-0000-0000-000000000000" \
  --host "example.com" \
  --port 443 \
  --public-key "PUBLIC_KEY_HERE" \
  --short-id "SHORTID" \
  --server-name "example.com" \
  --remark "XVLESS"
```

Or via environment variables:

```
export VLESS_UUID="00000000-0000-0000-0000-000000000000"
export VLESS_HOST="example.com"
export VLESS_PORT="443"
export VLESS_PBK="PUBLIC_KEY_HERE"
export VLESS_SID="SHORTID"
export VLESS_SNI="example.com"
python3 generate_link.py
```

## License
MIT
