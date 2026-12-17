import json

from bam_masterdata.metadata.selection import SchemaSelection


def export_schema(selection: SchemaSelection) -> str:
    """
    Serialize the selected definitions as native BAM JSON.

    Include effective assignments with their declaring type and allowed term
    codes. Preserve complete definitions for selected and referenced vocabularies
    in registry order. Ancestors and object references remain codes.

    Raises:
        KeyError: An assignment references an unregistered vocabulary.
    """
    registry = selection.registry
    vocabularies = set(selection.vocabularies)
    objects = []

    for cls in selection.object_types:
        properties = []

        for prop in cls.properties:
            assignment = prop.model_dump(mode="json")
            assignment["origin"] = cls.property_origins[prop.code]

            if prop.vocabulary_code is not None:
                vocab = registry.get_vocabulary(prop.vocabulary_code)
                vocabularies.add(vocab)
                assignment["enum"] = [term.code for term in vocab.terms]

            properties.append(assignment)

        objects.append(
            {
                **cls.defs.model_dump(mode="json"),
                "hierarchy": cls.get_hierarchy(),
                "properties": properties,
            }
        )

    document = {
        "version": registry.version,
        "object_types": objects,
        "vocabularies": [
            {
                **vocab.defs.model_dump(mode="json"),
                "terms": [term.model_dump(mode="json") for term in vocab.terms],
            }
            for vocab in registry.vocabularies
            if vocab in vocabularies
        ],
    }

    return json.dumps(document, indent=2, ensure_ascii=False, allow_nan=False) + "\n"
