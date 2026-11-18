#!/usr/bin/env python3
"""
check_breach.py
---------------
Waxay siideynaysaa laba API:
    * Have I Been Pwned (HIBP) v3
    * DeHashed

App-ka Flask wuxuu yeedhmayaa funcs-ka hoose.
"""

import base64
import time

import requests


class BreachChecker:
    USER_AGENT = "OSINTBreachChecker/1.0"

    def __init__(self, hibp_key=None, dehashed_email=None, dehashed_key=None):
        self.hibp_key = hibp_key
        self.dehashed_email = dehashed_email
        self.dehashed_key = dehashed_key

    # ------------------------------------------------------------------
    # Have I Been Pwned
    # ------------------------------------------------------------------
    def check_hibp_email(self, email):
        """
        HIBP v3: /api/v3/breachedaccount/{account}
        Waxay soo celinaysaa list of breach dicts haddii la helo;
        haddii kale [] marka 404.
        """
        if not self.hibp_key:
            raise RuntimeError("HIBP_API_KEY ma configured. Fadlan config.json ugu dar key.")

        url = f"https://haveibeenpwned.com/api/v3/breachedaccount/{email}"
        headers = {
            "hibp-api-key": self.hibp_key,
            "User-Agent": self.USER_AGENT,
            "Accept": "application/json",
        }

        response = requests.get(url, headers=headers, timeout=20)

        if response.status_code == 404:
            return {"found": False, "breaches": []}
        if response.status_code == 429:
            raise RuntimeError("HIBP rate limit la qaaday. Fadlan sug 1.5s+ kala request kasta.")

        response.raise_for_status()
        data = response.json()

        # HIBP waxay soo celinaysaa array of breach objects.
        return {"found": bool(data), "breaches": data if isinstance(data, list) else [data]}

    # ------------------------------------------------------------------
    # DeHashed
    # ------------------------------------------------------------------
    def check_dehashed(self, query):
        """
        DeHashed: /search?query={query}&size={N}
        Waxay ka shaqeydaa email/phone/username/domain.
        Waxay u baahan tahay Basic Auth: email:api_key
        """
        if not (self.dehashed_email and self.dehashed_key):
            raise RuntimeError("DEHASHED_EMAIL iyo DEHASHED_API_KEY uma configured.")

        url = "https://api.dehashed.com/search"
        params = {"query": query, "size": 100}
        credentials = f"{self.dehashed_email}:{self.dehashed_key}"
        encoded = base64.b64encode(credentials.encode("utf-8")).decode("utf-8")

        headers = {
            "Accept": "application/json",
            "Authorization": f"Basic {encoded}",
            "User-Agent": self.USER_AGENT,
        }

        response = requests.get(url, headers=headers, params=params, timeout=30)

        if response.status_code == 401:
            raise RuntimeError("DeHashed authentication failed. Hubi email-kaaga iyo API key-ga.")
        if response.status_code == 429:
            raise RuntimeError("DeHashed rate limit. Fadlan sug.")

        response.raise_for_status()
        data = response.json()

        # DeHashed response: {"total": 123, "entries": [...]}
        entries = data.get("entries", [])
        return {"found": bool(entries), "total": data.get("total", 0), "entries": entries}

    # ------------------------------------------------------------------
    # Check one target against both sources (with small delay)
    # ------------------------------------------------------------------
    def check_target(self, target, include_dehashed=True, delay=1.5):
        result = {
            "target": target,
            "hibp": None,
            "dehashed": None,
            "error": None,
        }

        try:
            result["hibp"] = self.check_hibp_email(target)
        except Exception as exc:
            result["hibp"] = {"error": str(exc)}

        # Sleep to avoid HIBP rate-limit and be polite.
        time.sleep(delay)

        if include_dehashed and self.dehashed_email and self.dehashed_key:
            try:
                result["dehashed"] = self.check_dehashed(target)
            except Exception as exc:
                result["dehashed"] = {"error": str(exc)}
            # DeHashed is slower; no extra sleep needed for now.

        return result
