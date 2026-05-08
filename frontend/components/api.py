import requests


def safe_post(url, payload=None, timeout=8):
    """POST JSON and return standardized tuple: (ok, data_or_none, message, status_code)

    - ok: bool - whether we received a valid JSON success response
    - data_or_none: parsed JSON (dict) or None
    - message: human-readable message for UI
    - status_code: HTTP status code or None
    """
    try:
        r = requests.post(url, json=payload, timeout=timeout)
    except requests.RequestException as e:
        return False, None, f"Request failed: {e}", None

    status = r.status_code
    ctype = r.headers.get("Content-Type", "")
    if r.status_code != 200:
        # try parse JSON error message
        try:
            data = r.json()
            msg = data.get("message") or data.get("error") or f"HTTP {status}"
        except Exception:
            msg = f"HTTP {status} - {r.reason}"
        return False, None, msg, status

    # status_code == 200
    if "application/json" not in ctype.lower():
        # backend returned non-json
        return False, None, "Invalid response format from server", status

    try:
        data = r.json()
    except Exception:
        return False, None, "Failed to parse JSON response", status

    return True, data, "OK", status


def safe_get(url, timeout=4):
    try:
        r = requests.get(url, timeout=timeout)
    except requests.RequestException as e:
        return False, None, f"Request failed: {e}", None

    status = r.status_code
    ctype = r.headers.get("Content-Type", "")
    if r.status_code != 200:
        try:
            data = r.json()
            msg = data.get("message") or data.get("error") or f"HTTP {status}"
        except Exception:
            msg = f"HTTP {status} - {r.reason}"
        return False, None, msg, status

    if "application/json" not in ctype.lower():
        return False, None, "Invalid response format from server", status

    try:
        data = r.json()
    except Exception:
        return False, None, "Failed to parse JSON response", status

    return True, data, "OK", status
