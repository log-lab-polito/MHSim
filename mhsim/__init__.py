"""Core shared primitives for MHSim discrete-event simulations."""

from importlib.metadata import PackageNotFoundError as _PackageNotFoundError
from importlib.metadata import version as _version

from .params import SimulationParams  # noqa: F401
from .stats import SimulationStats  # noqa: F401
from .traffic import PathTrafficController  # noqa: F401
from .conveyor import Conveyor  # noqa: F401
from .conveyor import ConveyorLocation  # noqa: F401
from .conveyor import ConveyorNetwork  # noqa: F401
from .conveyor import ConveyorPath  # noqa: F401
from .conveyor import ConveyorSimpleStation  # noqa: F401
from .conveyor import PositionOnConveyor  # noqa: F401
from .conveyor import ConveyorSpur  # noqa: F401
from .experiments import ChoiceParameter  # noqa: F401
from .experiments import ParameterVariationExperiment  # noqa: F401
from .experiments import ParameterVariationResult  # noqa: F401
from .experiments import RangeParameter  # noqa: F401
from .experiments import RangeVariation  # noqa: F401
from .experiments import attribute_metric  # noqa: F401
from .experiments import model_attr_metric  # noqa: F401
from .experiments import stats_attr_metric  # noqa: F401
from .experiments import throughput_per_hour_metric  # noqa: F401

try:
    __version__ = _version("mhsim")
except _PackageNotFoundError:  # pragma: no cover - uninstalled source checkout
    __version__ = "0.0.0+unknown"
