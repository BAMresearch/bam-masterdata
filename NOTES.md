Proposed project structure:

```text
bam_masterdata/
├── __init__.py
│
├── datamodel/
│   ├── v0/
│   └── v1/
│
├── metadata/
│   ├── __init__.py
│   ├── definitions.py
│   ├── entities.py
│   ├── discovery.py
│   ├── registry.py
│   └── validation.py
│
├── openbis/
│   ├── __init__.py
│   ├── client.py
│   ├── models.py
│   ├── capabilities.py
│   └── adapters/
│       ├── openbis20.py
│       └── openbis7.py
│
├── sync/
│   ├── __init__.py
│   ├── service.py
│   ├── planner.py
│   ├── operations.py
│   └── result.py
│
├── parsing/
│   ├── __init__.py
│   ├── parser.py
│   ├── destination.py
│   ├── runner.py
│   └── upload.py
│
├── importers/
│   ├── excel.py
│   └── openbis.py
│
├── exporters/
│   ├── json.py
│   ├── excel.py
│   ├── rdf.py
│   └── hdf5.py
│
├── schema_explorer/
│   ├── exporter.py
│   └── models.py
│
├── cli/
│   ├── __init__.py
│   ├── cli.py
│   ├── sync.py
│   ├── validate.py
│   ├── export.py
│   └── parse.py
│
├── utils/
└── logger.py
```