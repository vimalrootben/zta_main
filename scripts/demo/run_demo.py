#!/usr/bin/env python3
"""Unified Controlled Demo & Validation CLI for ZTA Platform.

Supports individual demo triggers (DEMO-TEST-001 through DEMO-TEST-004)
and full end-to-end pipeline validation with manager verification.
"""

import argparse
import os
import sys
import time
from datetime import datetime, timezone
from uuid import uuid4

# Ensure project root is in sys.path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "../..")))
from zta.agent.execution.script_registry import (
    run_demo_process_start,
    run_demo_file_create,
    run_demo_file_modify,
    run_demo_network_connection,
    run_demo_listening_port,
)


def trigger_process(correlation_id=None):
    cid = correlation_id or f"DEMO-PROC-{uuid4().hex[:8]}"
    print("=" * 60)
    print("TEST: Controlled Demo Process Trigger (DEMO-TEST-001)")
    print(f"CORRELATION ID: {cid}")
    print("=" * 60)
    ok, code, stdout, stderr, ver = run_demo_process_start(cid, {})
    print(f"Result: {'SUCCESS' if ok else 'FAILED'} (Exit code: {code})")
    print(f"Output: {stdout}")
    if stderr:
        print(f"Stderr: {stderr}")
    print(f"Verification Marker: {ver}")
    return ok, code, stdout, stderr, ver


def trigger_file(correlation_id=None):
    cid = correlation_id or f"DEMO-FILE-{uuid4().hex[:8]}"
    print("=" * 60)
    print("TEST: Controlled Demo File Activity (DEMO-TEST-002)")
    print(f"CORRELATION ID: {cid}")
    print("=" * 60)
    ok1, code1, out1, err1, ver1 = run_demo_file_create(cid, {})
    print(f"File Creation: {'SUCCESS' if ok1 else 'FAILED'} ({ver1})")
    ok2, code2, out2, err2, ver2 = run_demo_file_modify(cid, {})
    print(f"File Modification: {'SUCCESS' if ok2 else 'FAILED'} ({out2})")
    return ok1 and ok2, code2, f"{out1}; {out2}", err2, ver1


def trigger_network(correlation_id=None):
    cid = correlation_id or f"DEMO-NET-{uuid4().hex[:8]}"
    print("=" * 60)
    print("TEST: Controlled Demo Network Connection (DEMO-TEST-003)")
    print(f"CORRELATION ID: {cid}")
    print("=" * 60)
    ok, code, stdout, stderr, ver = run_demo_network_connection(
        cid, {"destination_ip": "127.0.0.1", "destination_port": 44444}
    )
    print(f"Result: {'SUCCESS' if ok else 'FAILED'}")
    print(f"Action: {stdout}")
    print(f"Verification Marker: {ver}")
    return ok, code, stdout, stderr, ver


def trigger_port(correlation_id=None):
    cid = correlation_id or f"DEMO-PORT-{uuid4().hex[:8]}"
    print("=" * 60)
    print("TEST: Controlled Demo Listening Port (DEMO-TEST-004)")
    print(f"CORRELATION ID: {cid}")
    print("=" * 60)
    ok, code, stdout, stderr, ver = run_demo_listening_port(
        cid, {"port": 44445, "host": "127.0.0.1"}
    )
    print(f"Result: {'SUCCESS' if ok else 'FAILED'}")
    print(f"Action: {stdout}")
    print(f"Verification Marker: {ver}")
    print("Socket listening in background thread. Closing in 3 seconds...")
    time.sleep(3.2)
    print("Listener closed cleanly.")
    return ok, code, stdout, stderr, ver


def run_full_pipeline(manager_url="http://127.0.0.1:8080", admin_token=""):
    session_id = f"DEMO-{datetime.now(timezone.utc).strftime('%Y%m%d')}-{uuid4().hex[:8]}"
    print("=" * 70)
    print("ZTA ZERO TRUST EDR — FULL PIPELINE VALIDATION")
    print(f"SESSION ID:         {session_id}")
    print(f"TARGET MANAGER URL: {manager_url}")
    print("=" * 70)

    tests = [
        ("Process Trigger Event", "DEMO-TEST-001", trigger_process),
        ("File Activity Event", "DEMO-TEST-002", trigger_file),
        ("Network Connection Event", "DEMO-TEST-003", trigger_network),
        ("Listening Port Event", "DEMO-TEST-004", trigger_port),
    ]

    results = []
    for num, (name, rule, func) in enumerate(tests, 1):
        corr = f"{session_id}-T{num}"
        ok, code, stdout, stderr, ver = func(corr)
        results.append({"num": num, "name": name, "rule": rule, "corr": corr, "ok": ok})

    print("\n" + "=" * 70)
    print("DEMO EXECUTION SUMMARY:")
    print("=" * 70)
    for r in results:
        status = "PASSED" if r["ok"] else "FAILED"
        print(f"[{r['num']}/4] {r['name']:28} -> {status} | Rule: {r['rule']} | Corr: {r['corr']}")

    # Check manager if reachable
    try:
        import urllib.request
        import json
        headers = {"Authorization": f"Bearer {admin_token}"} if admin_token else {}
        req = urllib.request.Request(f"{manager_url}/api/zta/overview", headers=headers)
        with urllib.request.urlopen(req, timeout=3) as resp:
            data = json.loads(resp.read().decode())
            print("-" * 70)
            print(f"Manager Status: HTTP {resp.status} (Total events: {data.get('total_events', 'N/A')})")
    except Exception as exc:
        print(f"\n[*] Manager check: (offline or unauthenticated: {exc})")


def main():
    parser = argparse.ArgumentParser(description="ZTA Unified Demo and Telemetry CLI")
    parser.add_argument(
        "--test",
        choices=["all", "process", "file", "network", "port"],
        default="all",
        help="Specific demo condition to trigger (default: all)",
    )
    parser.add_argument("--manager-url", default="http://127.0.0.1:8080", help="ZTA Manager API URL")
    parser.add_argument("--admin-token", default=os.environ.get("ZTA_ADMIN_TOKEN", ""), help="Admin bearer token")
    args = parser.parse_args()

    dispatch = {
        "process": trigger_process,
        "file": trigger_file,
        "network": trigger_network,
        "port": trigger_port,
    }

    if args.test == "all":
        run_full_pipeline(manager_url=args.manager_url, admin_token=args.admin_token)
    else:
        dispatch[args.test]()


if __name__ == "__main__":
    main()
