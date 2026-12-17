# Service guide

## Overview

Fictional local status CLI; no remote service.

## Getting started

From the repository root run `python3 examples/sample-service/service.py`. Expected output: `{"status": "ok"}`.

## Component reference

`service.py` contains the status function and stdout JSON wrapper. Python 3.10+; no additional packages, ports or storage.

## Administration

No install beyond Python and source checkout. No privileged operations. Update via reviewed source changes and rerun tests. Remove the local example when no longer needed.
