"""The field study: our candidate bots against the bots written by the blind teams, on many kinds of maps.

    python -m sim.field run     play matches (resumable, chunked; the server unit and the helpers both use it)
    python -m sim.field report  pool every folder and write docs/reviews/field-tables.md and status.json

Every case (one map, one set of rivals, one seed) is played once by each of our candidates, so candidates are
compared on identical matches. The study only measures; it changes no bot.
"""
