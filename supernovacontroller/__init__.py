import warnings

# ponytail: FutureWarning, not DeprecationWarning: the latter is hidden when raised from a library import.
warnings.warn(
    "supernovacontroller is deprecated and no longer maintained; it does not work with "
    "Supernova firmware 4.x. Use pycosmicsdk (pip install pycosmicsdk). Existing scripts "
    "run by changing 'from supernovacontroller...' to 'from pycosmicsdk.legacy.supernovacontroller...'. "
    "Migration guide: https://binhollc.github.io/pycosmicsdk/migration.html",
    FutureWarning,
    stacklevel=2,
)
