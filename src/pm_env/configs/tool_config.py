# Put configuration information for tools into this file.
# This file will be loaded before the actual tool modules are loaded,
# so if you change these defaults, it will be reflected in things like
# docstrings and default arguments of the tool modules.
#
# ( if they are in the same file, this doesn't work, because once the
# tool module is loaded and the docstrings/defaults are set with the configuration
# values, they are set for good (you would have to change them manually with
# i.e. bash.__call__.__docstring etc))


class BashConfig:
    DEFAULT_TIMEOUT_S: float = 120.0
    MAX_OUTPUT_LENGTH: int = 10000
    CUMULATIVE_TIME_LIMIT: float | None = None


class ViewImageConfig:
    MAX_IMG_DIM: int = 2000


class ViewLinesConfig:
    MAX_LINES: int = 1000
