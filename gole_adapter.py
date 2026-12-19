"""
Thin Python adapter mirroring @gole-number-system/gole-core function names.

Note: There is no official Python package listed yet on eSetu's docs.
This keeps Python code aligned with the official JS package names so it
can be swapped out easily once an official Python package is released.
"""

import json
import subprocess


def _call_gole_core(fn_name, value):
    script = (
        "const gole = require('@gole-number-system/gole-core');"
        f"console.log(JSON.stringify(gole.{fn_name}({json.dumps(value)})));"
    )
    result = subprocess.run(
        ["node", "-e", script],
        capture_output=True,
        text=True,
        check=True,
    )
    return json.loads(result.stdout.strip())


def golePairs(number):
    s = str(number)
    if len(s) % 2 == 1:
        s = "0" + s
    return [s[i : i + 2] for i in range(0, len(s), 2)]


def goleCount(number):
    return len(golePairs(number))


def toGole(number):
    return _call_gole_core("toGole", number)


def fromGole(gole_str):
    return _call_gole_core("fromGole", gole_str)
