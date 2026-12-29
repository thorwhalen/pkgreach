"""Errors a platform's ``fetch`` raises to tell the collector something."""


class NotFollowed(LookupError):
    """The package is gone, or no longer public: it is no longer followed.

    Unlike any other error of ``fetch`` (an outage, a rate limit), this one
    removes the package from the report at once, and from the current tables
    of a platform with ``prune_unlisted``: its metrics leave the data folder's
    current tables at once (its git history keeps them). It still counts as an
    error of the run, so that a name to take out of the configuration is seen.
    """
