from typing import Literal

from pydantic import BaseModel, Field, field_serializer

from bam_masterdata.metadata.definitions import PropertyTypeAssignment
from bam_masterdata.metadata.validation import SchemaIssue


class SchemaNode(BaseModel):
    """
    Representation of an object type in the Schema Explorer.

    Properties include both locally declared and inherited assignments.
    Property origins associate each property code with the object type
    where its effective assignment was declared.
    """

    id: str
    name: str
    description: str

    iri: list[str] = Field(default_factory=list)

    properties: list[PropertyTypeAssignment] = Field(default_factory=list)
    property_origins: dict[str, str] = Field(default_factory=dict)

    @field_serializer("properties", mode="wrap")
    def serialize_properties(self, properties, handler):
        """Keep legacy migration mappings out of Explorer exports."""
        rows = handler(properties)

        for row in rows:
            row.pop("prev_versions", None)

        return rows


class SchemaEdge(BaseModel):
    """
    Directed relationship between two object types.

    Inheritance edges connect a parent type to its direct subtype.
    Object reference edges connect the declaring or inheriting object
    type to the target of an OBJECT property.
    """

    source: str
    target: str

    type: Literal["inheritance", "object_reference"]

    property_code: str | None = None

    multivalued: bool | None = None
    mandatory: bool | None = None


class SchemaExport(BaseModel):
    """
    Complete representation of a datamodel version for the Explorer.

    Validation issues accompany the exported definitions so that
    incomplete schemas can be inspected during development.
    """

    version: Literal["v1"]

    nodes: list[SchemaNode] = Field(default_factory=list)
    edges: list[SchemaEdge] = Field(default_factory=list)
    issues: list[SchemaIssue] = Field(default_factory=list)
