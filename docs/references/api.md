# API reference

## Schema definitions

::: bam_masterdata.metadata.definitions
    options:
      members:
        - DataType
        - EntityDef
        - ObjectTypeDef
        - PropertyTypeDef
        - PropertyTypeAssignment
        - VocabularyDef
        - VocabularyTerm

::: bam_masterdata.metadata.entities
    options:
      members:
        - ObjectType
        - Vocabulary

## Discovery and validation

::: bam_masterdata.metadata.discovery.discover_schema

::: bam_masterdata.metadata.registry.SchemaRegistry

::: bam_masterdata.metadata.validation
    options:
      members:
        - SchemaIssue
        - SchemaValidationError
        - InstanceIssue
        - InstanceValidationError

## Schema Explorer

::: bam_masterdata.schema_explorer.models
    options:
      members:
        - SchemaNode
        - SchemaEdge
        - SchemaExport

::: bam_masterdata.schema_explorer.exporter
    options:
      members:
        - export_schema
        - write_schema