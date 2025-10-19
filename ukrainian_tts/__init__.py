import stanza

try:  # pragma: no cover - network dependent side-effect
    stanza.download("uk")
except Exception as exc:  # pragma: no cover - best effort warning
    print(
        "Warning: Unable to download the Ukrainian Stanza models. "
        "Some functionality may be limited."
    )
