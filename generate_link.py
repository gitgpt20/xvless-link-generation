#!/usr/bin/env python3
"""Generate a VLESS + Reality share link (safe, no secrets in repo).

This script shows the exact link format used by VLESS + Reality clients.
All sensitive values are passed via CLI flags or environment variables.
"""
import argparse
import os
import urllib.parse


def build_vless_link(
    uuid: str,
    host: str,
    port: int,
    public_key: str,
    short_id: str,
    server_name: str,
    fingerprint: str = "chrome",
    flow: str = "",
    remark: str = "XVLESS",
    spx: str = "/",
) -> str:
    params = {
        "type": "tcp",
        "security": "reality",
        "pbk": public_key,
        "fp": fingerprint,
        "sni": server_name,
        "sid": short_id,
    }
    if flow:
        params["flow"] = flow
    if spx:
        params["spx"] = spx

    query = urllib.parse.urlencode(params, safe="/")
    return f"vless://{uuid}@{host}:{port}?{query}#{urllib.parse.quote(remark)}"


def main():
    parser = argparse.ArgumentParser(description="Generate VLESS+Reality link")
    parser.add_argument("--uuid", default=os.getenv("VLESS_UUID"), required=False)
    parser.add_argument("--host", default=os.getenv("VLESS_HOST"), required=False)
    parser.add_argument("--port", type=int, default=int(os.getenv("VLESS_PORT", "443")))
    parser.add_argument("--public-key", default=os.getenv("VLESS_PBK"), required=False)
    parser.add_argument("--short-id", default=os.getenv("VLESS_SID"), required=False)
    parser.add_argument("--server-name", default=os.getenv("VLESS_SNI"), required=False)
    parser.add_argument("--fingerprint", default=os.getenv("VLESS_FP", "chrome"))
    parser.add_argument("--flow", default=os.getenv("VLESS_FLOW", ""))
    parser.add_argument("--remark", default=os.getenv("VLESS_REMARK", "XVLESS"))
    parser.add_argument("--spx", default=os.getenv("VLESS_SPX", "/"))
    args = parser.parse_args()

    missing = [
        name
        for name, val in (
            ("uuid", args.uuid),
            ("host", args.host),
            ("public_key", args.public_key),
            ("short_id", args.short_id),
            ("server_name", args.server_name),
        )
        if not val
    ]
    if missing:
        raise SystemExit(
            "Missing required fields: " + ", ".join(missing) + "\n"
            "Provide via flags or env vars (VLESS_UUID, VLESS_HOST, VLESS_PBK, VLESS_SID, VLESS_SNI)."
        )

    link = build_vless_link(
        uuid=args.uuid,
        host=args.host,
        port=args.port,
        public_key=args.public_key,
        short_id=args.short_id,
        server_name=args.server_name,
        fingerprint=args.fingerprint,
        flow=args.flow,
        remark=args.remark,
        spx=args.spx,
    )
    print(link)


if __name__ == "__main__":
    main()
