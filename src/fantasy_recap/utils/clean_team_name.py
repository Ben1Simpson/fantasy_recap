def clean_team_name(raw_name):
    """
    Decode and clean a team name returned from Yahoo Fantasy API.

    Handles cases like:
      b'Never In Doubt'  -> 'Never In Doubt'
      "b'It\\xe2\\x80\\x99s time for Bench Points! \\xf0\\x9f\\x94\\xa5'"
         -> "It’s time for Bench Points! 🔥"
    """
    if isinstance(raw_name, bytes):
        # decode directly if already bytes
        return raw_name.decode("utf-8", errors="replace").strip()

    if isinstance(raw_name, str):
        # remove outer b'' if present
        if raw_name.startswith("b'") or raw_name.startswith('b"'):
            raw_name = raw_name[2:-1]

        try:
            # Try to interpret escaped bytes as utf-8
            return raw_name.encode("latin1").decode("unicode_escape").encode("latin1").decode("utf-8")
        except Exception:
            # Fallback: decode whatever is possible
            return bytes(raw_name, "utf-8", errors="ignore").decode("utf-8", errors="replace").strip()

    # fallback in case it's something else
    return str(raw_name)
