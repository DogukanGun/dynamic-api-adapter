"""Dynamic API Adapter - Auto-discover and adapt to API schemas."""

from .inferrer import SchemaInferrer, infer_property_schema, infer_object_schema
from .sampler import EndpointSampler
from .codegen import ClientGenerator

__all__ = [
    "SchemaInferrer",
    "EndpointSampler",
    "ClientGenerator",
    "infer_property_schema",
    "infer_object_schema",
]

__version__ = "0.1.0"
