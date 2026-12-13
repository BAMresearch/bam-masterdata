# AUTO-GENERATED CLASS HIERARCHY — DO NOT EDIT
#
# Activity*
# └── SynthesisStep
#     ├── Remove
#     ├── Sonicate
#     ├── Centrifuge
#     ├── Degas
#     ├── Precipitate
#     ├── Wash
#     ├── Cool
#     ├── Quench
#     ├── Heat
#     ├── Stir
#     ├── Mix
#     ├── Dry
#     ├── Add
#     │   └── QuenchChemically
#     ├── Filter
#     ├── Dialyze
#     ├── Dissolve
#     ├── Partition
#     ├── Recover
#     ├── Synthesize
#     ├── Purify
#     ├── Extract
#     ├── AdjustPhValue
#     ├── Concentrate
#     ├── Repeat
#     ├── HeatAndStir
#     ├── InfuseWhileHeating
#     ├── RemoveSupernatantAndRedisperse
#     └── TransferContentToContainer
# EnvironmentalConditions*
# └── LaboratoryConditions
#
# END AUTO-GENERATED CLASS HIERARCHY

# Generated from OpenBIS_Datatypes/source_definitions.py with generate.py (in the MINERVA repository).

from bam_masterdata.datamodel.v1.base_objects import Activity
from bam_masterdata.datamodel.v1.parameter_set import EnvironmentalConditions
from bam_masterdata.metadata.definitions import ObjectTypeDef, PropertyTypeAssignment


class WCSStep(Activity):
    defs = ObjectTypeDef(
        code="WCS_STEP",
        description="A step of a (wet-chemical) synthesis, e.g., carried out by an automated synthesis platform such as MINERVA. "
        "Parent type of all wet-chemical process types. The hardware, chemicals, containers and samples involved in "
        "the step are linked as parents and children, and the ambient conditions (LABORATORY_CONDITIONS) as parent.",
        description_de="Ein Schritt einer (nasschemischen) Synthese, z.B. ausgeführt von einer automatisierten Syntheseplattform wie "
        "MINERVA. Übergeordneter Typ aller nasschemischen Prozesstypen. Die beteiligten Geräte, Chemikalien, Behälter "
        "und Proben werden als Eltern- bzw. Kindobjekte verknüpft, und die Umgebungsbedingungen "
        "(LABORATORY_CONDITIONS) als Elternobjekt.",
        generated_code_prefix="WCS_STEP",
        prev_versions=["EXPERIMENTAL_STEP.SYNTHESIS_STEP:v0"],
        iri=["http://purl.obolibrary.org/obo/COB_0000082"],
    )

    step_number = PropertyTypeAssignment(
        code="SYNTHESIS_STEP_NUMBER",
        data_type="INTEGER",
        property_label="Step number",
        property_label_de="Schrittnummer",
        description="Position of the step within its synthesis (reaction)",
        description_de="Position des Schritts innerhalb seiner Synthese (Reaktion)",
        mandatory=False,
        section="Synthesis Step Details",
        prev_versions=["SYNTHESIS_STEP_NUMBER:v0"],
    )

    execution_mode = PropertyTypeAssignment(
        code="SYNTHESIS_STEP_EXECUTION_MODE",
        data_type="CONTROLLEDVOCABULARY",
        vocabulary_code="SYNTHESIS_STEP_EXECUTION_MODE",
        property_label="Execution mode",
        property_label_de="Ausführungsart",
        description="Whether the step was carried out automatically by a synthesis platform, manually, or only simulated (planned)",
        description_de="Ob der Schritt automatisch von einer Syntheseplattform oder manuell ausgeführt oder nur simuliert (geplant) "
        "wurde",
        mandatory=False,
        section="Synthesis Step Details",
        prev_versions=["SYNTHESIS_STEP_EXECUTION_MODE:v0"],
    )

    error_message = PropertyTypeAssignment(
        code="SYNTHESIS_STEP_ERROR_MESSAGE",
        data_type="MULTILINE_VARCHAR",
        property_label="Error message",
        property_label_de="Fehlermeldung",
        description="Error message if the step failed",
        description_de="Fehlermeldung, falls der Schritt fehlgeschlagen ist",
        mandatory=False,
        section="Synthesis Step Details",
        prev_versions=["SYNTHESIS_STEP_ERROR_MESSAGE:v0"],
    )

    atmosphere = PropertyTypeAssignment(
        code="SYNTHESIS_STEP_ATMOSPHERE",
        data_type="CONTROLLEDVOCABULARY",
        vocabulary_code="SYNTHESIS_STEP_ATMOSPHERE",
        property_label="Atmosphere",
        property_label_de="Atmosphäre",
        description="Atmosphere under which the step was carried out",
        description_de="Atmosphäre, unter der der Schritt ausgeführt wurde",
        mandatory=False,
        section="Synthesis Step Details",
        prev_versions=["SYNTHESIS_STEP_ATMOSPHERE:v0"],
    )


class Remove(SynthesisStep):
    defs = ObjectTypeDef(
        code="REMOVE",
        description="Removing is a process that denotes the act of removing one or more constituents from a mixture, leaving at "
        "least one other constituent behind.",
        description_de="Der Vorgang, bei dem einer oder mehrere Teile einer Mischung entfernt werden, wobei mindestens ein Teil der "
        "Mischung zurückbleibt.",
        generated_code_prefix="REMOVE",
        prev_versions=["EXPERIMENTAL_STEP.SYNTHESIS_STEP.REMOVE:v0"],
        iri=["https://w3id.org/wcso/WCSO_0000003"],
    )

    volume_ml = PropertyTypeAssignment(
        code="REMOVE_VOLUME_ML",
        data_type="REAL",
        property_label="Removed volume",
        property_label_de="Entferntes Volumen",
        units="mL",
        description="Volume that was removed",
        description_de="Volumen, das entfernt wurde",
        mandatory=False,
        section="Removal Parameters",
        prev_versions=["REMOVE_VOLUME_ML:v0"],
    )

    rate_ml_per_min = PropertyTypeAssignment(
        code="REMOVE_RATE_ML_PER_MIN",
        data_type="REAL",
        property_label="Removal rate",
        property_label_de="Entnahmerate",
        units="mL/min",
        description="Rate at which the liquid was removed",
        description_de="Rate, mit der die Flüssigkeit entfernt wurde",
        mandatory=False,
        section="Removal Parameters",
        prev_versions=["REMOVE_RATE_ML_PER_MIN:v0"],
        iri=["https://w3id.org/wcso/WCSO_0000035"],
    )

    phase = PropertyTypeAssignment(
        code="REMOVE_PHASE",
        data_type="CONTROLLEDVOCABULARY",
        vocabulary_code="REMOVED_PHASE",
        property_label="Removed phase",
        property_label_de="Entfernte Phase",
        description="Part of the mixture that was removed",
        description_de="Teil der Mischung, der entfernt wurde",
        mandatory=False,
        section="Removal Parameters",
        prev_versions=["REMOVE_PHASE:v0"],
    )


class Sonicate(SynthesisStep):
    defs = ObjectTypeDef(
        code="SONICATE",
        description="Sonication is a process describing a technique that uses sound energy to agitate or disrupt the components of"
        " a sample.",
        description_de="Eine Technik, bei der Schall eingesetzt wird, um die Komponenten einer Probe zu agitieren oder zu verteilen.",
        generated_code_prefix="SONIC",
        prev_versions=["EXPERIMENTAL_STEP.SYNTHESIS_STEP.SONICATE:v0"],
        iri=["https://w3id.org/wcso/WCSO_0000004"],
    )

    time_s = PropertyTypeAssignment(
        code="SONICATE_TIME_S",
        data_type="REAL",
        property_label="Sonication time",
        property_label_de="Dauer der Ultraschallbehandlung",
        units="s",
        description="Duration of the sonication (without pauses in pulsed mode)",
        description_de="Dauer der Ultraschallbehandlung (ohne Pausen im gepulsten Betrieb)",
        mandatory=False,
        section="Sonication Parameters",
        prev_versions=["SONICATE_TIME_S:v0"],
    )

    temperature_celsius = PropertyTypeAssignment(
        code="SONICATE_TEMPERATURE_CELSIUS",
        data_type="REAL",
        property_label="Sonication temperature",
        property_label_de="Temperatur der Ultraschallbehandlung",
        units="celsius",
        description="Temperature of the sample or bath during the sonication",
        description_de="Temperatur der Probe bzw. des Bads während der Ultraschallbehandlung",
        mandatory=False,
        section="Sonication Parameters",
        prev_versions=["SONICATE_TEMPERATURE_CELSIUS:v0"],
    )

    power_percent = PropertyTypeAssignment(
        code="SONICATE_POWER_PERCENT",
        data_type="REAL",
        property_label="Relative power",
        property_label_de="Relative Leistung",
        units="%",
        description="Sonication power as percentage of the maximum power of the sonicator",
        description_de="Leistung der Ultraschallbehandlung in Prozent der maximalen Leistung des Geräts",
        mandatory=False,
        section="Sonication Parameters",
        prev_versions=["SONICATE_POWER_PERCENT:v0"],
    )

    power_w = PropertyTypeAssignment(
        code="SONICATE_POWER_W",
        data_type="REAL",
        property_label="Power",
        property_label_de="Leistung",
        units="W",
        description="Sonication power",
        description_de="Leistung der Ultraschallbehandlung",
        mandatory=False,
        section="Sonication Parameters",
        prev_versions=["SONICATE_POWER_W:v0"],
    )

    amplitude_percent = PropertyTypeAssignment(
        code="SONICATE_AMPLITUDE_PERCENT",
        data_type="REAL",
        property_label="Amplitude",
        property_label_de="Amplitude",
        units="%",
        description="Amplitude as percentage of the maximum amplitude of the sonicator (probe sonicators)",
        description_de="Amplitude in Prozent der maximalen Amplitude des Geräts (Sonotroden)",
        mandatory=False,
        section="Sonication Parameters",
        prev_versions=["SONICATE_AMPLITUDE_PERCENT:v0"],
    )

    frequency_khz = PropertyTypeAssignment(
        code="SONICATE_FREQUENCY_KHZ",
        data_type="REAL",
        property_label="Frequency",
        property_label_de="Frequenz",
        units="kHz",
        description="Ultrasound frequency",
        description_de="Ultraschallfrequenz",
        mandatory=False,
        section="Sonication Parameters",
        prev_versions=["SONICATE_FREQUENCY_KHZ:v0"],
    )

    pulse_on_time_s = PropertyTypeAssignment(
        code="SONICATE_PULSE_ON_TIME_S",
        data_type="REAL",
        property_label="Pulse duration",
        property_label_de="Pulsdauer",
        units="s",
        description="Duration of a pulse in pulsed mode",
        description_de="Dauer eines Pulses im gepulsten Betrieb",
        mandatory=False,
        section="Sonication Parameters",
        prev_versions=["SONICATE_PULSE_ON_TIME_S:v0"],
    )

    pulse_off_time_s = PropertyTypeAssignment(
        code="SONICATE_PULSE_OFF_TIME_S",
        data_type="REAL",
        property_label="Pulse pause",
        property_label_de="Pulspause",
        units="s",
        description="Pause between two pulses in pulsed mode",
        description_de="Pause zwischen zwei Pulsen im gepulsten Betrieb",
        mandatory=False,
        section="Sonication Parameters",
        prev_versions=["SONICATE_PULSE_OFF_TIME_S:v0"],
    )

    mode = PropertyTypeAssignment(
        code="SONICATE_MODE",
        data_type="CONTROLLEDVOCABULARY",
        vocabulary_code="SONICATION_MODE",
        property_label="Sonication mode",
        property_label_de="Art der Ultraschallbehandlung",
        description="Type of sonication",
        description_de="Art der Ultraschallbehandlung",
        mandatory=False,
        section="Sonication Parameters",
        prev_versions=["SONICATE_MODE:v0"],
    )


class Centrifuge(SynthesisStep):
    defs = ObjectTypeDef(
        code="CENTRIFUGE",
        description="A process for separating components of a mixture by density using centrifugal forces generated by a spinning "
        "rotor. The containers that were centrifuged together are linked as parents.",
        description_de="Ein Prozess zur Trennung von Komponenten einer Mischung gemäß ihrer Dichte durch den Einfluss von "
        "Zentrifugalkräften eines sich drehenden Rotors. Die gemeinsam zentrifugierten Behälter werden als "
        "Elternobjekte verknüpft.",
        generated_code_prefix="CENTRIF",
        prev_versions=["EXPERIMENTAL_STEP.SYNTHESIS_STEP.CENTRIFUGE:v0"],
        iri=["https://w3id.org/wcso/WCSO_0000005"],
    )

    speed_rpm = PropertyTypeAssignment(
        code="CENTRIFUGE_SPEED_RPM",
        data_type="REAL",
        property_label="Rotation speed",
        property_label_de="Drehzahl",
        units="rpm",
        description="Rotation speed of the rotor",
        description_de="Drehzahl des Rotors",
        mandatory=False,
        section="Centrifugation Parameters",
        prev_versions=["CENTRIFUGE_SPEED_RPM:v0"],
        iri=["https://w3id.org/wcso/WCSO_0000034"],
    )

    speed_rcf = PropertyTypeAssignment(
        code="CENTRIFUGE_SPEED_RCF",
        data_type="REAL",
        property_label="Relative centrifugal force",
        property_label_de="Relative Zentrifugalbeschleunigung",
        units="g_0",
        description="Relative centrifugal force as multiple of the standard gravity (x g)",
        description_de="Relative Zentrifugalbeschleunigung als Vielfaches der Normfallbeschleunigung (x g)",
        mandatory=False,
        section="Centrifugation Parameters",
        prev_versions=["CENTRIFUGE_SPEED_RCF:v0"],
    )

    time_s = PropertyTypeAssignment(
        code="CENTRIFUGE_TIME_S",
        data_type="REAL",
        property_label="Centrifugation time",
        property_label_de="Zentrifugationsdauer",
        units="s",
        description="Duration of the centrifugation at the set speed",
        description_de="Dauer der Zentrifugation bei der eingestellten Drehzahl",
        mandatory=False,
        section="Centrifugation Parameters",
        prev_versions=["CENTRIFUGE_TIME_S:v0"],
    )

    temperature_celsius = PropertyTypeAssignment(
        code="CENTRIFUGE_TEMPERATURE_CELSIUS",
        data_type="REAL",
        property_label="Centrifugation temperature",
        property_label_de="Zentrifugationstemperatur",
        units="celsius",
        description="Temperature of the centrifuge during the centrifugation",
        description_de="Temperatur der Zentrifuge während der Zentrifugation",
        mandatory=False,
        section="Centrifugation Parameters",
        prev_versions=["CENTRIFUGE_TEMPERATURE_CELSIUS:v0"],
    )

    acceleration_level = PropertyTypeAssignment(
        code="CENTRIFUGE_ACCELERATION_LEVEL",
        data_type="INTEGER",
        property_label="Acceleration level",
        property_label_de="Beschleunigungsstufe",
        description="Acceleration setting of the centrifuge (device-specific level)",
        description_de="Beschleunigungseinstellung der Zentrifuge (gerätespezifische Stufe)",
        mandatory=False,
        section="Centrifugation Parameters",
        prev_versions=["CENTRIFUGE_ACCELERATION_LEVEL:v0"],
    )

    deceleration_level = PropertyTypeAssignment(
        code="CENTRIFUGE_DECELERATION_LEVEL",
        data_type="INTEGER",
        property_label="Deceleration level",
        property_label_de="Bremsstufe",
        description="Deceleration (braking) setting of the centrifuge (device-specific level)",
        description_de="Bremseinstellung der Zentrifuge (gerätespezifische Stufe)",
        mandatory=False,
        section="Centrifugation Parameters",
        prev_versions=["CENTRIFUGE_DECELERATION_LEVEL:v0"],
    )


class Degas(SynthesisStep):
    defs = ObjectTypeDef(
        code="DEGAS",
        description="A preparative step involving the removal of dissolved gases from a sample.",
        description_de="Ein präparativer Schritt, bei dem gelöstes Gas aus einer Probe entfernt wird.",
        generated_code_prefix="DEGAS",
        prev_versions=["EXPERIMENTAL_STEP.SYNTHESIS_STEP.DEGAS:v0"],
        iri=["https://w3id.org/wcso/WCSO_0000006"],
    )

    method = PropertyTypeAssignment(
        code="DEGAS_METHOD",
        data_type="CONTROLLEDVOCABULARY",
        vocabulary_code="DEGASSING_METHOD",
        property_label="Method",
        property_label_de="Methode",
        description="Method used for degassing",
        description_de="Methode zum Entgasen",
        mandatory=False,
        section="Degassing Parameters",
        prev_versions=["DEGAS_METHOD:v0"],
    )

    gas = PropertyTypeAssignment(
        code="DEGAS_GAS",
        data_type="CONTROLLEDVOCABULARY",
        vocabulary_code="PURGE_GAS",
        property_label="Purge gas",
        property_label_de="Spülgas",
        description="Gas used for purging",
        description_de="Zum Spülen verwendetes Gas",
        mandatory=False,
        section="Degassing Parameters",
        prev_versions=["DEGAS_GAS:v0"],
    )

    gas_flow_rate_ml_per_min = PropertyTypeAssignment(
        code="DEGAS_GAS_FLOW_RATE_ML_PER_MIN",
        data_type="REAL",
        property_label="Gas flow rate",
        property_label_de="Gasflussrate",
        units="mL/min",
        description="Flow rate of the purge gas",
        description_de="Flussrate des Spülgases",
        mandatory=False,
        section="Degassing Parameters",
        prev_versions=["DEGAS_GAS_FLOW_RATE_ML_PER_MIN:v0"],
        iri=["https://w3id.org/wcso/WCSO_0000035"],
    )

    pressure_mbar = PropertyTypeAssignment(
        code="DEGAS_PRESSURE_MBAR",
        data_type="REAL",
        property_label="Pressure",
        property_label_de="Druck",
        units="mbar",
        description="Pressure applied for degassing",
        description_de="Zum Entgasen angelegter Druck",
        mandatory=False,
        section="Degassing Parameters",
        prev_versions=["DEGAS_PRESSURE_MBAR:v0"],
    )

    time_s = PropertyTypeAssignment(
        code="DEGAS_TIME_S",
        data_type="REAL",
        property_label="Degassing time",
        property_label_de="Dauer des Entgasens",
        units="s",
        description="Duration of the degassing",
        description_de="Dauer des Entgasens",
        mandatory=False,
        section="Degassing Parameters",
        prev_versions=["DEGAS_TIME_S:v0"],
    )

    cycles = PropertyTypeAssignment(
        code="DEGAS_CYCLES",
        data_type="INTEGER",
        property_label="Number of cycles",
        property_label_de="Anzahl der Zyklen",
        description="Number of degassing cycles (e.g., freeze-pump-thaw cycles)",
        description_de="Anzahl der Entgasungszyklen (z.B. Freeze-Pump-Thaw-Zyklen)",
        mandatory=False,
        section="Degassing Parameters",
        prev_versions=["DEGAS_CYCLES:v0"],
    )


class Precipitate(SynthesisStep):
    defs = ObjectTypeDef(
        code="PRECIPITATE",
        description="A process that involves the formation of separable solid products from a liquid solution or dispersion.",
        description_de="Ein Prozess, bei dem abtrennbare Feststoffe aus einer flüssigen Lösung oder Dispersion erhalten werden.",
        generated_code_prefix="PRECIP",
        prev_versions=["EXPERIMENTAL_STEP.SYNTHESIS_STEP.PRECIPITATE:v0"],
        iri=["https://w3id.org/wcso/WCSO_0000007"],
    )

    method = PropertyTypeAssignment(
        code="PRECIPITATE_METHOD",
        data_type="CONTROLLEDVOCABULARY",
        vocabulary_code="PRECIPITATION_METHOD",
        property_label="Method",
        property_label_de="Methode",
        description="How the precipitation was induced",
        description_de="Wie die Fällung ausgelöst wurde",
        mandatory=False,
        section="Precipitation Parameters",
        prev_versions=["PRECIPITATE_METHOD:v0"],
    )

    temperature_celsius = PropertyTypeAssignment(
        code="PRECIPITATE_TEMPERATURE_CELSIUS",
        data_type="REAL",
        property_label="Precipitation temperature",
        property_label_de="Fällungstemperatur",
        units="celsius",
        description="Temperature during the precipitation",
        description_de="Temperatur während der Fällung",
        mandatory=False,
        section="Precipitation Parameters",
        prev_versions=["PRECIPITATE_TEMPERATURE_CELSIUS:v0"],
    )

    time_s = PropertyTypeAssignment(
        code="PRECIPITATE_TIME_S",
        data_type="REAL",
        property_label="Precipitation time",
        property_label_de="Fällungsdauer",
        units="s",
        description="Duration of the precipitation (e.g., aging time)",
        description_de="Dauer der Fällung (z.B. Alterungszeit)",
        mandatory=False,
        section="Precipitation Parameters",
        prev_versions=["PRECIPITATE_TIME_S:v0"],
    )


class Wash(SynthesisStep):
    defs = ObjectTypeDef(
        code="WASH",
        description="Washing is a process by which a material entity acting as contaminant is removed by application of one or "
        "more cycles of solution.",
        description_de="Ein Prozess, bei dem ein Material, das als Verunreinigung auftritt, unter Anwendung einer oder mehrerer "
        "Zyklen einer Lösung entfernt wird.",
        generated_code_prefix="WASH",
        prev_versions=["EXPERIMENTAL_STEP.SYNTHESIS_STEP.WASH:v0"],
        iri=["https://w3id.org/wcso/WCSO_0000008"],
    )

    cycles = PropertyTypeAssignment(
        code="WASH_CYCLES",
        data_type="INTEGER",
        property_label="Number of cycles",
        property_label_de="Anzahl der Zyklen",
        description="Number of washing cycles",
        description_de="Anzahl der Waschzyklen",
        mandatory=False,
        section="Washing Parameters",
        prev_versions=["WASH_CYCLES:v0"],
    )

    volume_ml = PropertyTypeAssignment(
        code="WASH_VOLUME_ML",
        data_type="REAL",
        property_label="Volume per cycle",
        property_label_de="Volumen pro Zyklus",
        units="mL",
        description="Volume of the washing solution per cycle",
        description_de="Volumen der Waschlösung pro Zyklus",
        mandatory=False,
        section="Washing Parameters",
        prev_versions=["WASH_VOLUME_ML:v0"],
    )

    method = PropertyTypeAssignment(
        code="WASH_METHOD",
        data_type="CONTROLLEDVOCABULARY",
        vocabulary_code="WASHING_METHOD",
        property_label="Method",
        property_label_de="Methode",
        description="Method used for washing",
        description_de="Methode zum Waschen",
        mandatory=False,
        section="Washing Parameters",
        prev_versions=["WASH_METHOD:v0"],
    )


class Cool(SynthesisStep):
    defs = ObjectTypeDef(
        code="COOL",
        description="The transfer of thermal energy from a sample to its surrounding environment.",
        description_de="Der Transfer von Wärmeenergie von einer Probe in die Umgebung.",
        generated_code_prefix="COOL",
        prev_versions=["EXPERIMENTAL_STEP.SYNTHESIS_STEP.COOL:v0"],
        iri=["https://w3id.org/wcso/WCSO_0000009"],
    )

    target_temperature_celsius = PropertyTypeAssignment(
        code="COOL_TARGET_TEMPERATURE_CELSIUS",
        data_type="REAL",
        property_label="Target temperature",
        property_label_de="Zieltemperatur",
        units="celsius",
        description="Temperature to which the sample was cooled",
        description_de="Temperatur, auf die die Probe abgekühlt wurde",
        mandatory=False,
        section="Cooling Parameters",
        prev_versions=["COOL_TARGET_TEMPERATURE_CELSIUS:v0"],
    )

    rate_k_per_min = PropertyTypeAssignment(
        code="COOL_RATE_K_PER_MIN",
        data_type="REAL",
        property_label="Cooling rate",
        property_label_de="Kühlrate",
        units="K/min",
        description="Rate at which the temperature was lowered",
        description_de="Rate, mit der die Temperatur abgesenkt wurde",
        mandatory=False,
        section="Cooling Parameters",
        prev_versions=["COOL_RATE_K_PER_MIN:v0"],
        iri=["https://w3id.org/wcso/WCSO_0000115"],
    )

    time_s = PropertyTypeAssignment(
        code="COOL_TIME_S",
        data_type="REAL",
        property_label="Cooling time",
        property_label_de="Kühldauer",
        units="s",
        description="Duration of the cooling",
        description_de="Dauer des Abkühlens",
        mandatory=False,
        section="Cooling Parameters",
        prev_versions=["COOL_TIME_S:v0"],
    )

    active = PropertyTypeAssignment(
        code="COOL_ACTIVE",
        data_type="BOOLEAN",
        property_label="Active cooling",
        property_label_de="Aktive Kühlung",
        description="Whether the sample was actively cooled (e.g., with a fan or a cooling bath) instead of cooling down passively",
        description_de="Ob die Probe aktiv gekühlt wurde (z.B. mit einem Lüfter oder Kühlbad) statt passiv abzukühlen",
        mandatory=False,
        section="Cooling Parameters",
        prev_versions=["COOL_ACTIVE:v0"],
    )

    method = PropertyTypeAssignment(
        code="COOL_METHOD",
        data_type="CONTROLLEDVOCABULARY",
        vocabulary_code="COOLING_METHOD",
        property_label="Method",
        property_label_de="Methode",
        description="Method used for cooling",
        description_de="Methode zum Abkühlen",
        mandatory=False,
        section="Cooling Parameters",
        prev_versions=["COOL_METHOD:v0"],
    )


class Quench(SynthesisStep):
    defs = ObjectTypeDef(
        code="QUENCH",
        description="An action that results in stopping or significantly slowing down a physical process or a chemical reaction.",
        description_de="Eine Technik, bei der ein physikalischer Prozess oder eine chemische Reaktion angehalten oder signifikant "
        "verlangsamt wird.",
        generated_code_prefix="QUENCH",
        prev_versions=["EXPERIMENTAL_STEP.SYNTHESIS_STEP.QUENCH:v0"],
        iri=["https://w3id.org/wcso/WCSO_0000010"],
    )

    method = PropertyTypeAssignment(
        code="QUENCH_METHOD",
        data_type="CONTROLLEDVOCABULARY",
        vocabulary_code="QUENCHING_METHOD",
        property_label="Method",
        property_label_de="Methode",
        description="Method used for stopping the process or reaction",
        description_de="Methode zum Stoppen des Prozesses oder der Reaktion",
        mandatory=False,
        section="Quenching Parameters",
        prev_versions=["QUENCH_METHOD:v0"],
    )

    temperature_celsius = PropertyTypeAssignment(
        code="QUENCH_TEMPERATURE_CELSIUS",
        data_type="REAL",
        property_label="Quenching temperature",
        property_label_de="Quenchtemperatur",
        units="celsius",
        description="Temperature to which the sample was brought for quenching",
        description_de="Temperatur, auf die die Probe zum Quenchen gebracht wurde",
        mandatory=False,
        section="Quenching Parameters",
        prev_versions=["QUENCH_TEMPERATURE_CELSIUS:v0"],
    )


class Heat(SynthesisStep):
    defs = ObjectTypeDef(
        code="HEAT",
        description="A sample preparation step involving the increase in temperature of a sample.",
        description_de="Ein präparativer Schritt, bei dem die Temperatur einer Probe erhöht wird.",
        generated_code_prefix="HEAT",
        prev_versions=["EXPERIMENTAL_STEP.SYNTHESIS_STEP.HEAT:v0"],
        iri=["https://w3id.org/wcso/WCSO_0000011"],
    )

    temperature_celsius = PropertyTypeAssignment(
        code="HEAT_TEMPERATURE_CELSIUS",
        data_type="REAL",
        property_label="Heating temperature",
        property_label_de="Heiztemperatur",
        units="celsius",
        description="Target temperature of the heating",
        description_de="Zieltemperatur des Heizens",
        mandatory=False,
        section="Heating Parameters",
        prev_versions=["HEAT_TEMPERATURE_CELSIUS:v0"],
    )

    time_s = PropertyTypeAssignment(
        code="HEAT_TIME_S",
        data_type="REAL",
        property_label="Heating time",
        property_label_de="Heizdauer",
        units="s",
        description="Duration of the heating at the target temperature (without heating up and temperature stabilization)",
        description_de="Dauer des Heizens bei der Zieltemperatur (ohne Aufheizen und Temperaturstabilisierung)",
        mandatory=False,
        section="Heating Parameters",
        prev_versions=["HEAT_TIME_S:v0"],
    )

    rate_k_per_min = PropertyTypeAssignment(
        code="HEAT_RATE_K_PER_MIN",
        data_type="REAL",
        property_label="Heating rate",
        property_label_de="Heizrate",
        units="K/min",
        description="Rate at which the temperature was increased",
        description_de="Rate, mit der die Temperatur erhöht wurde",
        mandatory=False,
        section="Heating Parameters",
        prev_versions=["HEAT_RATE_K_PER_MIN:v0"],
        iri=["https://w3id.org/wcso/WCSO_0000115"],
    )

    temperature_stabilization_time_s = PropertyTypeAssignment(
        code="HEAT_TEMPERATURE_STABILIZATION_TIME_S",
        data_type="REAL",
        property_label="Temperature stabilization time",
        property_label_de="Temperaturstabilisierungszeit",
        units="s",
        description="Time for which the temperature had to stay within the maximum temperature deviation before the heating time "
        "started",
        description_de="Zeit, für die die Temperatur innerhalb der maximalen Temperaturabweichung bleiben musste, bevor die Heizdauer"
        " begann",
        mandatory=False,
        section="Heating Parameters",
        prev_versions=["HEAT_TEMPERATURE_STABILIZATION_TIME_S:v0"],
    )

    maximum_temperature_deviation_k = PropertyTypeAssignment(
        code="HEAT_MAXIMUM_TEMPERATURE_DEVIATION_K",
        data_type="REAL",
        property_label="Maximum temperature deviation",
        property_label_de="Maximale Temperaturabweichung",
        units="K",
        description="Maximum deviation from the target temperature that was accepted as stable",
        description_de="Maximale Abweichung von der Zieltemperatur, die als stabil akzeptiert wurde",
        mandatory=False,
        section="Heating Parameters",
        prev_versions=["HEAT_MAXIMUM_TEMPERATURE_DEVIATION_K:v0"],
    )

    temperature_sensor = PropertyTypeAssignment(
        code="HEAT_TEMPERATURE_SENSOR",
        data_type="CONTROLLEDVOCABULARY",
        vocabulary_code="TEMPERATURE_SENSOR_POSITION",
        property_label="Temperature sensor",
        property_label_de="Temperatursensor",
        description="Temperature sensor used for controlling the temperature",
        description_de="Für die Temperaturregelung verwendeter Temperatursensor",
        mandatory=False,
        section="Heating Parameters",
        prev_versions=["HEAT_TEMPERATURE_SENSOR:v0"],
    )

    temperature_program = PropertyTypeAssignment(
        code="HEAT_TEMPERATURE_PROGRAM",
        data_type="JSON",
        property_label="Temperature program",
        property_label_de="Temperaturprogramm",
        description="Temperature program for heating with several steps or ramps (list of temperatures in °C and times in s)",
        description_de="Temperaturprogramm für das Heizen mit mehreren Stufen oder Rampen (Liste von Temperaturen in °C und Zeiten in"
        " s)",
        mandatory=False,
        section="Heating Parameters",
        prev_versions=["HEAT_TEMPERATURE_PROGRAM:v0"],
    )


class Stir(SynthesisStep):
    defs = ObjectTypeDef(
        code="STIR",
        description="A process that involves the mechanical agitation of a sample, typically in a circular motion.",
        description_de="Ein Prozess, bei dem eine Probe mechanisch bewegt wird, typischerweise in einer kreisförmigen Bewegung.",
        generated_code_prefix="STIR",
        prev_versions=["EXPERIMENTAL_STEP.SYNTHESIS_STEP.STIR:v0"],
        iri=["https://w3id.org/wcso/WCSO_0000012"],
    )

    speed_rpm = PropertyTypeAssignment(
        code="STIR_SPEED_RPM",
        data_type="REAL",
        property_label="Stirring speed",
        property_label_de="Rührgeschwindigkeit",
        units="rpm",
        description="Rotation speed of the stirrer",
        description_de="Drehzahl des Rührers",
        mandatory=False,
        section="Stirring Parameters",
        prev_versions=["STIR_SPEED_RPM:v0"],
        iri=["https://w3id.org/wcso/WCSO_0000034"],
    )

    time_s = PropertyTypeAssignment(
        code="STIR_TIME_S",
        data_type="REAL",
        property_label="Stirring time",
        property_label_de="Rührdauer",
        units="s",
        description="Duration of the stirring",
        description_de="Dauer des Rührens",
        mandatory=False,
        section="Stirring Parameters",
        prev_versions=["STIR_TIME_S:v0"],
    )

    method = PropertyTypeAssignment(
        code="STIR_METHOD",
        data_type="CONTROLLEDVOCABULARY",
        vocabulary_code="STIRRING_METHOD",
        property_label="Method",
        property_label_de="Methode",
        description="Method used for stirring",
        description_de="Methode zum Rühren",
        mandatory=False,
        section="Stirring Parameters",
        prev_versions=["STIR_METHOD:v0"],
    )


class Mix(SynthesisStep):
    defs = ObjectTypeDef(
        code="MIX",
        description="The combination of two or more materials of different characteristics.",
        description_de="Die Kombination von zwei oder mehr Materialien mit unterschiedlichen Eigenschaften.",
        generated_code_prefix="MIX",
        prev_versions=["EXPERIMENTAL_STEP.SYNTHESIS_STEP.MIX:v0"],
        iri=["https://w3id.org/wcso/WCSO_0000013"],
    )

    method = PropertyTypeAssignment(
        code="MIX_METHOD",
        data_type="CONTROLLEDVOCABULARY",
        vocabulary_code="MIXING_METHOD",
        property_label="Method",
        property_label_de="Methode",
        description="Method used for mixing",
        description_de="Methode zum Mischen",
        mandatory=False,
        section="Mixing Parameters",
        prev_versions=["MIX_METHOD:v0"],
    )

    speed_rpm = PropertyTypeAssignment(
        code="MIX_SPEED_RPM",
        data_type="REAL",
        property_label="Mixing speed",
        property_label_de="Mischgeschwindigkeit",
        units="rpm",
        description="Rotation or shaking speed of the mixer",
        description_de="Dreh- oder Schüttelgeschwindigkeit des Mischers",
        mandatory=False,
        section="Mixing Parameters",
        prev_versions=["MIX_SPEED_RPM:v0"],
        iri=["https://w3id.org/wcso/WCSO_0000034"],
    )

    time_s = PropertyTypeAssignment(
        code="MIX_TIME_S",
        data_type="REAL",
        property_label="Mixing time",
        property_label_de="Mischdauer",
        units="s",
        description="Duration of the mixing",
        description_de="Dauer des Mischens",
        mandatory=False,
        section="Mixing Parameters",
        prev_versions=["MIX_TIME_S:v0"],
    )


class Dry(SynthesisStep):
    defs = ObjectTypeDef(
        code="DRY",
        description="The process of removing a solvent from a substance.",
        description_de="Ein Prozess, bei dem ein Lösungsmittel von einer Substanz entfernt wird.",
        generated_code_prefix="DRY",
        prev_versions=["EXPERIMENTAL_STEP.SYNTHESIS_STEP.DRY:v0"],
        iri=["https://w3id.org/wcso/WCSO_0000014"],
    )

    method = PropertyTypeAssignment(
        code="DRY_METHOD",
        data_type="CONTROLLEDVOCABULARY",
        vocabulary_code="DRYING_METHOD",
        property_label="Method",
        property_label_de="Methode",
        description="Method used for drying",
        description_de="Methode zum Trocknen",
        mandatory=False,
        section="Drying Parameters",
        prev_versions=["DRY_METHOD:v0"],
    )

    temperature_celsius = PropertyTypeAssignment(
        code="DRY_TEMPERATURE_CELSIUS",
        data_type="REAL",
        property_label="Drying temperature",
        property_label_de="Trocknungstemperatur",
        units="celsius",
        description="Temperature during the drying",
        description_de="Temperatur während des Trocknens",
        mandatory=False,
        section="Drying Parameters",
        prev_versions=["DRY_TEMPERATURE_CELSIUS:v0"],
    )

    pressure_mbar = PropertyTypeAssignment(
        code="DRY_PRESSURE_MBAR",
        data_type="REAL",
        property_label="Pressure",
        property_label_de="Druck",
        units="mbar",
        description="Pressure during the drying",
        description_de="Druck während des Trocknens",
        mandatory=False,
        section="Drying Parameters",
        prev_versions=["DRY_PRESSURE_MBAR:v0"],
    )

    time_s = PropertyTypeAssignment(
        code="DRY_TIME_S",
        data_type="REAL",
        property_label="Drying time",
        property_label_de="Trocknungsdauer",
        units="s",
        description="Duration of the drying",
        description_de="Dauer des Trocknens",
        mandatory=False,
        section="Drying Parameters",
        prev_versions=["DRY_TIME_S:v0"],
    )


class Add(SynthesisStep):
    defs = ObjectTypeDef(
        code="ADD",
        description="The process of adding a physical entity to an existing entity or collection. One object per added chemical; "
        "the chemical and its source container are linked as parents, the target container or sample as child.",
        description_de="Ein Prozess, bei dem eine physische Entität zu einer vorhandenen Entität oder Sammlung hinzugefügt wird. Ein "
        "Objekt pro zugegebener Chemikalie; die Chemikalie und ihr Vorratsbehälter werden als Elternobjekte verknüpft,"
        " der Zielbehälter bzw. die Probe als Kindobjekt.",
        generated_code_prefix="ADD",
        prev_versions=["EXPERIMENTAL_STEP.SYNTHESIS_STEP.ADD:v0"],
        iri=["https://w3id.org/wcso/WCSO_0000015"],
    )

    volume_ml = PropertyTypeAssignment(
        code="ADD_VOLUME_ML",
        data_type="REAL",
        property_label="Added volume",
        property_label_de="Zugegebenes Volumen",
        units="mL",
        description="Volume of the chemical or solution that was added",
        description_de="Volumen der zugegebenen Chemikalie oder Lösung",
        mandatory=False,
        section="Addition Parameters",
        prev_versions=["ADD_VOLUME_ML:v0"],
    )

    mass_mg = PropertyTypeAssignment(
        code="ADD_MASS_MG",
        data_type="REAL",
        property_label="Added mass",
        property_label_de="Zugegebene Masse",
        units="mg",
        description="Mass of the added substance (for solutions: of the dissolved substance)",
        description_de="Masse der zugegebenen Substanz (bei Lösungen: der gelösten Substanz)",
        mandatory=False,
        section="Addition Parameters",
        prev_versions=["ADD_MASS_MG:v0"],
    )

    molar_amount_mmol = PropertyTypeAssignment(
        code="ADD_MOLAR_AMOUNT_MMOL",
        data_type="REAL",
        property_label="Added molar amount",
        property_label_de="Zugegebene Stoffmenge",
        units="mmol",
        description="Molar amount of the added substance (for solutions: of the dissolved substance)",
        description_de="Stoffmenge der zugegebenen Substanz (bei Lösungen: der gelösten Substanz)",
        mandatory=False,
        section="Addition Parameters",
        prev_versions=["ADD_MOLAR_AMOUNT_MMOL:v0"],
        iri=["https://w3id.org/wcso/WCSO_0000032"],
    )

    concentration_mol_per_l = PropertyTypeAssignment(
        code="ADD_CONCENTRATION_MOL_PER_L",
        data_type="REAL",
        property_label="Concentration",
        property_label_de="Konzentration",
        units="mol/L",
        description="Molar concentration of the added solution",
        description_de="Stoffmengenkonzentration der zugegebenen Lösung",
        mandatory=False,
        section="Addition Parameters",
        prev_versions=["ADD_CONCENTRATION_MOL_PER_L:v0"],
        iri=["https://w3id.org/wcso/WCSO_0000029"],
    )

    mass_concentration_g_per_l = PropertyTypeAssignment(
        code="ADD_MASS_CONCENTRATION_G_PER_L",
        data_type="REAL",
        property_label="Mass concentration",
        property_label_de="Massenkonzentration",
        units="g/L",
        description="Mass concentration of the added solution",
        description_de="Massenkonzentration der zugegebenen Lösung",
        mandatory=False,
        section="Addition Parameters",
        prev_versions=["ADD_MASS_CONCENTRATION_G_PER_L:v0"],
        iri=["https://w3id.org/wcso/WCSO_0000030"],
    )

    rate_ml_per_min = PropertyTypeAssignment(
        code="ADD_RATE_ML_PER_MIN",
        data_type="REAL",
        property_label="Addition rate",
        property_label_de="Zugaberate",
        units="mL/min",
        description="Rate at which the chemical was added",
        description_de="Rate, mit der die Chemikalie zugegeben wurde",
        mandatory=False,
        section="Addition Parameters",
        prev_versions=["ADD_RATE_ML_PER_MIN:v0"],
        iri=["https://w3id.org/wcso/WCSO_0000037"],
    )

    withdraw_rate_ml_per_min = PropertyTypeAssignment(
        code="ADD_WITHDRAW_RATE_ML_PER_MIN",
        data_type="REAL",
        property_label="Withdraw rate",
        property_label_de="Aufnahmerate",
        units="mL/min",
        description="Rate at which the chemical was withdrawn from its container (e.g., by a pipette or a syringe pump)",
        description_de="Rate, mit der die Chemikalie aus ihrem Behälter aufgenommen wurde (z.B. mit einer Pipette oder Spritzenpumpe)",
        mandatory=False,
        section="Addition Parameters",
        prev_versions=["ADD_WITHDRAW_RATE_ML_PER_MIN:v0"],
        iri=["https://w3id.org/wcso/WCSO_0000035"],
    )

    mode = PropertyTypeAssignment(
        code="ADD_MODE",
        data_type="CONTROLLEDVOCABULARY",
        vocabulary_code="ADDITION_MODE",
        property_label="Addition mode",
        property_label_de="Art der Zugabe",
        description="How the chemical was added",
        description_de="Wie die Chemikalie zugegeben wurde",
        mandatory=False,
        section="Addition Parameters",
        prev_versions=["ADD_MODE:v0"],
    )


class Filter(SynthesisStep):
    defs = ObjectTypeDef(
        code="FILTER",
        description="A process for separating solids from liquids by allowing the liquid to pass through a fine, porous mesh that "
        "retains the solids.",
        description_de="Ein Prozess, bei dem Feststoffe von Flüssigkeiten abgetrennt werden, indem die Flüssigkeit durch ein feines, "
        "poröses Netzwerk geleitet wird, das die Feststoffe zurückhält.",
        generated_code_prefix="FILTER",
        prev_versions=["EXPERIMENTAL_STEP.SYNTHESIS_STEP.FILTER:v0"],
        iri=["https://w3id.org/wcso/WCSO_0000016"],
    )

    method = PropertyTypeAssignment(
        code="FILTER_METHOD",
        data_type="CONTROLLEDVOCABULARY",
        vocabulary_code="FILTRATION_METHOD",
        property_label="Method",
        property_label_de="Methode",
        description="Method used for filtering",
        description_de="Methode zum Filtern",
        mandatory=False,
        section="Filtration Parameters",
        prev_versions=["FILTER_METHOD:v0"],
    )

    pore_size_um = PropertyTypeAssignment(
        code="FILTER_PORE_SIZE_UM",
        data_type="REAL",
        property_label="Pore size",
        property_label_de="Porengröße",
        units="um",
        description="Pore size of the filter",
        description_de="Porengröße des Filters",
        mandatory=False,
        section="Filtration Parameters",
        prev_versions=["FILTER_PORE_SIZE_UM:v0"],
    )

    material = PropertyTypeAssignment(
        code="FILTER_MATERIAL",
        data_type="VARCHAR",
        property_label="Filter material",
        property_label_de="Filtermaterial",
        description="Material of the filter (e.g., PTFE, cellulose acetate)",
        description_de="Material des Filters (z.B. PTFE, Celluloseacetat)",
        mandatory=False,
        section="Filtration Parameters",
        prev_versions=["FILTER_MATERIAL:v0"],
    )

    volume_ml = PropertyTypeAssignment(
        code="FILTER_VOLUME_ML",
        data_type="REAL",
        property_label="Filtered volume",
        property_label_de="Filtriertes Volumen",
        units="mL",
        description="Volume that was filtered",
        description_de="Volumen, das filtriert wurde",
        mandatory=False,
        section="Filtration Parameters",
        prev_versions=["FILTER_VOLUME_ML:v0"],
    )


class Dialyze(SynthesisStep):
    defs = ObjectTypeDef(
        code="DIALYZE",
        description="A process for separating or exchanging small molecules or ions of a solution or dispersion by diffusion "
        "through a semipermeable membrane into a dialysis medium (dialysate). (Not in the WCSO yet.)",
        description_de="Ein Prozess, bei dem kleine Moleküle oder Ionen einer Lösung oder Dispersion durch Diffusion durch eine "
        "semipermeable Membran in ein Dialysemedium (Dialysat) abgetrennt oder ausgetauscht werden. (Noch nicht in der"
        " WCSO.)",
        generated_code_prefix="DIALYZE",
        prev_versions=["EXPERIMENTAL_STEP.SYNTHESIS_STEP.DIALYZE:v0"],
    )

    mwco_kda = PropertyTypeAssignment(
        code="DIALYZE_MWCO_KDA",
        data_type="REAL",
        property_label="Molecular weight cut-off",
        property_label_de="Molekulargewichtsgrenze",
        units="kDa",
        description="Molecular weight cut-off (MWCO) of the dialysis membrane",
        description_de="Molekulargewichtsgrenze (MWCO) der Dialysemembran",
        mandatory=False,
        section="Dialysis Parameters",
        prev_versions=["DIALYZE_MWCO_KDA:v0"],
    )

    membrane_material = PropertyTypeAssignment(
        code="DIALYZE_MEMBRANE_MATERIAL",
        data_type="VARCHAR",
        property_label="Membrane material",
        property_label_de="Membranmaterial",
        description="Material of the dialysis membrane (e.g., regenerated cellulose, polyethersulfone (PES))",
        description_de="Material der Dialysemembran (z.B. regenerierte Cellulose, Polyethersulfon (PES))",
        mandatory=False,
        section="Dialysis Parameters",
        prev_versions=["DIALYZE_MEMBRANE_MATERIAL:v0"],
    )

    volume_ml = PropertyTypeAssignment(
        code="DIALYZE_VOLUME_ML",
        data_type="REAL",
        property_label="Dialyzed volume",
        property_label_de="Dialysiertes Volumen",
        units="mL",
        description="Volume of the sample that was dialyzed",
        description_de="Volumen der Probe, die dialysiert wurde",
        mandatory=False,
        section="Dialysis Parameters",
        prev_versions=["DIALYZE_VOLUME_ML:v0"],
    )

    dialysate_volume_ml = PropertyTypeAssignment(
        code="DIALYZE_DIALYSATE_VOLUME_ML",
        data_type="REAL",
        property_label="Dialysate volume",
        property_label_de="Dialysatvolumen",
        units="mL",
        description="Volume of the dialysis medium (per change)",
        description_de="Volumen des Dialysemediums (pro Wechsel)",
        mandatory=False,
        section="Dialysis Parameters",
        prev_versions=["DIALYZE_DIALYSATE_VOLUME_ML:v0"],
    )

    dialysate_changes = PropertyTypeAssignment(
        code="DIALYZE_DIALYSATE_CHANGES",
        data_type="INTEGER",
        property_label="Number of dialysate changes",
        property_label_de="Anzahl der Dialysatwechsel",
        description="How often the dialysis medium was exchanged",
        description_de="Wie oft das Dialysemedium gewechselt wurde",
        mandatory=False,
        section="Dialysis Parameters",
        prev_versions=["DIALYZE_DIALYSATE_CHANGES:v0"],
    )

    time_s = PropertyTypeAssignment(
        code="DIALYZE_TIME_S",
        data_type="REAL",
        property_label="Dialysis time",
        property_label_de="Dialysedauer",
        units="s",
        description="Total duration of the dialysis",
        description_de="Gesamtdauer der Dialyse",
        mandatory=False,
        section="Dialysis Parameters",
        prev_versions=["DIALYZE_TIME_S:v0"],
    )

    temperature_celsius = PropertyTypeAssignment(
        code="DIALYZE_TEMPERATURE_CELSIUS",
        data_type="REAL",
        property_label="Dialysis temperature",
        property_label_de="Dialysetemperatur",
        units="celsius",
        description="Temperature of the dialysis medium",
        description_de="Temperatur des Dialysemediums",
        mandatory=False,
        section="Dialysis Parameters",
        prev_versions=["DIALYZE_TEMPERATURE_CELSIUS:v0"],
    )


class Dissolve(SynthesisStep):
    defs = ObjectTypeDef(
        code="DISSOLVE",
        description="A mixing step where a soluble component is mixed with a liquid component.",
        description_de="Ein Mischungsschritt, bei dem eine lösliche Komponente mit einer flüssigen Komponente gemischt wird.",
        generated_code_prefix="DISSOLVE",
        prev_versions=["EXPERIMENTAL_STEP.SYNTHESIS_STEP.DISSOLVE:v0"],
        iri=["https://w3id.org/wcso/WCSO_0000017"],
    )

    method = PropertyTypeAssignment(
        code="DISSOLVE_METHOD",
        data_type="CONTROLLEDVOCABULARY",
        vocabulary_code="DISSOLVING_METHOD",
        property_label="Method",
        property_label_de="Methode",
        description="Method used for dissolving or dispersing",
        description_de="Methode zum Auflösen oder Dispergieren",
        mandatory=False,
        section="Dissolving Parameters",
        prev_versions=["DISSOLVE_METHOD:v0"],
    )

    temperature_celsius = PropertyTypeAssignment(
        code="DISSOLVE_TEMPERATURE_CELSIUS",
        data_type="REAL",
        property_label="Dissolving temperature",
        property_label_de="Temperatur beim Auflösen",
        units="celsius",
        description="Temperature during the dissolving",
        description_de="Temperatur während des Auflösens",
        mandatory=False,
        section="Dissolving Parameters",
        prev_versions=["DISSOLVE_TEMPERATURE_CELSIUS:v0"],
    )

    time_s = PropertyTypeAssignment(
        code="DISSOLVE_TIME_S",
        data_type="REAL",
        property_label="Dissolving time",
        property_label_de="Dauer des Auflösens",
        units="s",
        description="Duration of the dissolving",
        description_de="Dauer des Auflösens",
        mandatory=False,
        section="Dissolving Parameters",
        prev_versions=["DISSOLVE_TIME_S:v0"],
    )

    solvent_volume_ml = PropertyTypeAssignment(
        code="DISSOLVE_SOLVENT_VOLUME_ML",
        data_type="REAL",
        property_label="Solvent volume",
        property_label_de="Lösungsmittelvolumen",
        units="mL",
        description="Volume of the solvent",
        description_de="Volumen des Lösungsmittels",
        mandatory=False,
        section="Dissolving Parameters",
        prev_versions=["DISSOLVE_SOLVENT_VOLUME_ML:v0"],
    )


class Partition(SynthesisStep):
    defs = ObjectTypeDef(
        code="PARTITION",
        description="A process, in which a substance is allowed to distribute between two or more immiscible phases at equilibrium.",
        description_de="Ein Prozess, bei dem eine Substanz sich über zwei oder mehr Phasen im Gleichgewicht verteilen kann.",
        generated_code_prefix="PARTIT",
        prev_versions=["EXPERIMENTAL_STEP.SYNTHESIS_STEP.PARTITION:v0"],
        iri=["https://w3id.org/wcso/WCSO_0000018"],
    )

    kept_phase = PropertyTypeAssignment(
        code="PARTITION_KEPT_PHASE",
        data_type="CONTROLLEDVOCABULARY",
        vocabulary_code="PARTITION_PHASE",
        property_label="Kept phase",
        property_label_de="Behaltene Phase",
        description="Phase that was kept",
        description_de="Phase, die behalten wurde",
        mandatory=False,
        section="Partition Parameters",
        prev_versions=["PARTITION_KEPT_PHASE:v0"],
    )

    cycles = PropertyTypeAssignment(
        code="PARTITION_CYCLES",
        data_type="INTEGER",
        property_label="Number of cycles",
        property_label_de="Anzahl der Zyklen",
        description="Number of partition (extraction) cycles",
        description_de="Anzahl der Verteilungszyklen (Extraktionszyklen)",
        mandatory=False,
        section="Partition Parameters",
        prev_versions=["PARTITION_CYCLES:v0"],
    )


class Recover(SynthesisStep):
    defs = ObjectTypeDef(
        code="RECOVER",
        description="The act of obtaining an entity from a collection of other entities (e.g., collecting the product of a "
        "synthesis).",
        description_de="Ein Vorgang, bei dem eine Entität aus einer Sammlung anderer Entitäten erhalten wird (z.B. Gewinnen des "
        "Produkts einer Synthese).",
        generated_code_prefix="RECOVER",
        prev_versions=["EXPERIMENTAL_STEP.SYNTHESIS_STEP.RECOVER:v0"],
        iri=["https://w3id.org/wcso/WCSO_0000019"],
    )

    mass_mg = PropertyTypeAssignment(
        code="RECOVER_MASS_MG",
        data_type="REAL",
        property_label="Recovered mass",
        property_label_de="Erhaltene Masse",
        units="mg",
        description="Mass of the recovered product (yield as mass)",
        description_de="Masse des erhaltenen Produkts (Ausbeute als Masse)",
        mandatory=False,
        section="Recovery Parameters",
        prev_versions=["RECOVER_MASS_MG:v0"],
        iri=["https://w3id.org/wcso/WCSO_0000002"],
    )

    yield_percent = PropertyTypeAssignment(
        code="RECOVER_YIELD_PERCENT",
        data_type="REAL",
        property_label="Yield",
        property_label_de="Ausbeute",
        units="%",
        description="Yield of the recovered product relative to the theoretical yield",
        description_de="Ausbeute des erhaltenen Produkts bezogen auf die theoretische Ausbeute",
        mandatory=False,
        section="Recovery Parameters",
        prev_versions=["RECOVER_YIELD_PERCENT:v0"],
        iri=["https://w3id.org/wcso/WCSO_0000001"],
    )

    volume_ml = PropertyTypeAssignment(
        code="RECOVER_VOLUME_ML",
        data_type="REAL",
        property_label="Recovered volume",
        property_label_de="Erhaltenes Volumen",
        units="mL",
        description="Volume of the recovered product (e.g., of a dispersion)",
        description_de="Volumen des erhaltenen Produkts (z.B. einer Dispersion)",
        mandatory=False,
        section="Recovery Parameters",
        prev_versions=["RECOVER_VOLUME_ML:v0"],
    )


class Synthesize(SynthesisStep):
    defs = ObjectTypeDef(
        code="SYNTHESIZE",
        description="The production of a substance by the union of chemical elements, groups, or simpler compounds or by the "
        "degradation of a complex compound. Can be used for a whole synthesis (reaction), with its steps as children.",
        description_de="Die Herstellung einer Substanz durch die Vereinigung chemischer Elemente, Gruppen oder einfacherer "
        "Verbindungen oder durch den Abbau einer komplexen Verbindung. Kann für eine ganze Synthese (Reaktion) "
        "verwendet werden, mit ihren Schritten als Kindobjekten.",
        generated_code_prefix="SYNTHESIZE",
        prev_versions=["EXPERIMENTAL_STEP.SYNTHESIS_STEP.SYNTHESIZE:v0"],
        iri=["https://w3id.org/wcso/WCSO_0000020"],
    )

    target_product = PropertyTypeAssignment(
        code="SYNTHESIZE_TARGET_PRODUCT",
        data_type="VARCHAR",
        property_label="Target product",
        property_label_de="Zielprodukt",
        description="Product that is synthesized",
        description_de="Produkt, das synthetisiert wird",
        mandatory=False,
        section="Synthesis Parameters",
        prev_versions=["SYNTHESIZE_TARGET_PRODUCT:v0"],
    )

    estimated_duration_s = PropertyTypeAssignment(
        code="SYNTHESIZE_ESTIMATED_DURATION_S",
        data_type="REAL",
        property_label="Estimated duration",
        property_label_de="Geschätzte Dauer",
        units="s",
        description="Estimated duration of the synthesis (e.g., from a simulation)",
        description_de="Geschätzte Dauer der Synthese (z.B. aus einer Simulation)",
        mandatory=False,
        section="Synthesis Parameters",
        prev_versions=["SYNTHESIZE_ESTIMATED_DURATION_S:v0"],
    )


class Purify(SynthesisStep):
    defs = ObjectTypeDef(
        code="PURIFY",
        description="The process of eliminating impurities and undesired components.",
        description_de="Ein Prozess, bei dem Verunreinigungen und unerwünschte Komponenten entfernt werden.",
        generated_code_prefix="PURIFY",
        prev_versions=["EXPERIMENTAL_STEP.SYNTHESIS_STEP.PURIFY:v0"],
        iri=["https://w3id.org/wcso/WCSO_0000021"],
    )

    method = PropertyTypeAssignment(
        code="PURIFY_METHOD",
        data_type="CONTROLLEDVOCABULARY",
        vocabulary_code="PURIFICATION_METHOD",
        property_label="Method",
        property_label_de="Methode",
        description="Method used for purification",
        description_de="Methode zur Aufreinigung",
        mandatory=False,
        section="Purification Parameters",
        prev_versions=["PURIFY_METHOD:v0"],
    )

    cycles = PropertyTypeAssignment(
        code="PURIFY_CYCLES",
        data_type="INTEGER",
        property_label="Number of cycles",
        property_label_de="Anzahl der Zyklen",
        description="Number of purification cycles",
        description_de="Anzahl der Aufreinigungszyklen",
        mandatory=False,
        section="Purification Parameters",
        prev_versions=["PURIFY_CYCLES:v0"],
    )


class Extract(SynthesisStep):
    defs = ObjectTypeDef(
        code="EXTRACT",
        description="The act of pulling out, including the process of obtaining something from a mixture or compound by chemical "
        "or physical or mechanical means.",
        description_de="Der Vorgang des Herauslösens, einschließlich des Prozesses, etwas aus einer Mischung oder Verbindung mit "
        "chemischen, physikalischen oder mechanischen Mitteln zu gewinnen.",
        generated_code_prefix="EXTRACT",
        prev_versions=["EXPERIMENTAL_STEP.SYNTHESIS_STEP.EXTRACT:v0"],
        iri=["https://w3id.org/wcso/WCSO_0000022"],
    )

    method = PropertyTypeAssignment(
        code="EXTRACT_METHOD",
        data_type="CONTROLLEDVOCABULARY",
        vocabulary_code="EXTRACTION_METHOD",
        property_label="Method",
        property_label_de="Methode",
        description="Method used for extraction",
        description_de="Methode zur Extraktion",
        mandatory=False,
        section="Extraction Parameters",
        prev_versions=["EXTRACT_METHOD:v0"],
    )

    temperature_celsius = PropertyTypeAssignment(
        code="EXTRACT_TEMPERATURE_CELSIUS",
        data_type="REAL",
        property_label="Extraction temperature",
        property_label_de="Extraktionstemperatur",
        units="celsius",
        description="Temperature during the extraction",
        description_de="Temperatur während der Extraktion",
        mandatory=False,
        section="Extraction Parameters",
        prev_versions=["EXTRACT_TEMPERATURE_CELSIUS:v0"],
    )

    time_s = PropertyTypeAssignment(
        code="EXTRACT_TIME_S",
        data_type="REAL",
        property_label="Extraction time",
        property_label_de="Extraktionsdauer",
        units="s",
        description="Duration of the extraction (per cycle)",
        description_de="Dauer der Extraktion (pro Zyklus)",
        mandatory=False,
        section="Extraction Parameters",
        prev_versions=["EXTRACT_TIME_S:v0"],
    )

    cycles = PropertyTypeAssignment(
        code="EXTRACT_CYCLES",
        data_type="INTEGER",
        property_label="Number of cycles",
        property_label_de="Anzahl der Zyklen",
        description="Number of extraction cycles",
        description_de="Anzahl der Extraktionszyklen",
        mandatory=False,
        section="Extraction Parameters",
        prev_versions=["EXTRACT_CYCLES:v0"],
    )


class AdjustPhValue(SynthesisStep):
    defs = ObjectTypeDef(
        code="ADJUST_PH_VALUE",
        description="Changing the activity of protons (hydrogen ions) in solution by adding substances such as acids or bases that"
        " influence the acidity or basicity of the solution.",
        description_de="Ändern der Protonenaktivität (Aktivität von Wasserstoffionen) in Lösung durch Hinzufügen von Substanzen wie "
        "Säuren oder Basen, die den sauren oder basischen Charakter der Lösung ändern.",
        generated_code_prefix="ADJ_PH",
        prev_versions=["EXPERIMENTAL_STEP.SYNTHESIS_STEP.ADJUST_PH_VALUE:v0"],
        iri=["https://w3id.org/wcso/WCSO_0000023"],
    )

    target = PropertyTypeAssignment(
        code="ADJUST_PH_VALUE_TARGET",
        data_type="REAL",
        property_label="Target pH value",
        property_label_de="Ziel-pH-Wert",
        description="pH value that should be reached",
        description_de="pH-Wert, der erreicht werden sollte",
        mandatory=False,
        section="pH Adjustment Parameters",
        prev_versions=["ADJUST_PH_VALUE_TARGET:v0"],
    )

    final = PropertyTypeAssignment(
        code="ADJUST_PH_VALUE_FINAL",
        data_type="REAL",
        property_label="Final pH value",
        property_label_de="Erreichter pH-Wert",
        description="pH value that was reached",
        description_de="pH-Wert, der erreicht wurde",
        mandatory=False,
        section="pH Adjustment Parameters",
        prev_versions=["ADJUST_PH_VALUE_FINAL:v0"],
    )

    tolerance = PropertyTypeAssignment(
        code="ADJUST_PH_VALUE_TOLERANCE",
        data_type="REAL",
        property_label="Tolerance",
        property_label_de="Toleranz",
        description="Accepted deviation from the target pH value",
        description_de="Akzeptierte Abweichung vom Ziel-pH-Wert",
        mandatory=False,
        section="pH Adjustment Parameters",
        prev_versions=["ADJUST_PH_VALUE_TOLERANCE:v0"],
    )


class Concentrate(SynthesisStep):
    defs = ObjectTypeDef(
        code="CONCENTRATE",
        description="A preparative step where the concentration of one component is increased.",
        description_de="Ein präparativer Schritt, bei dem die Konzentration einer Komponente erhöht wird.",
        generated_code_prefix="CONCENTR",
        prev_versions=["EXPERIMENTAL_STEP.SYNTHESIS_STEP.CONCENTRATE:v0"],
        iri=["https://w3id.org/wcso/WCSO_0000024"],
    )

    method = PropertyTypeAssignment(
        code="CONCENTRATE_METHOD",
        data_type="CONTROLLEDVOCABULARY",
        vocabulary_code="CONCENTRATION_METHOD",
        property_label="Method",
        property_label_de="Methode",
        description="Method used for concentrating",
        description_de="Methode zum Anreichern",
        mandatory=False,
        section="Concentration Parameters",
        prev_versions=["CONCENTRATE_METHOD:v0"],
    )

    final_volume_ml = PropertyTypeAssignment(
        code="CONCENTRATE_FINAL_VOLUME_ML",
        data_type="REAL",
        property_label="Final volume",
        property_label_de="Endvolumen",
        units="mL",
        description="Volume after concentrating",
        description_de="Volumen nach dem Anreichern",
        mandatory=False,
        section="Concentration Parameters",
        prev_versions=["CONCENTRATE_FINAL_VOLUME_ML:v0"],
    )

    factor = PropertyTypeAssignment(
        code="CONCENTRATE_FACTOR",
        data_type="REAL",
        property_label="Concentration factor",
        property_label_de="Anreicherungsfaktor",
        description="Factor by which the concentration was increased",
        description_de="Faktor, um den die Konzentration erhöht wurde",
        mandatory=False,
        section="Concentration Parameters",
        prev_versions=["CONCENTRATE_FACTOR:v0"],
    )


class Repeat(SynthesisStep):
    defs = ObjectTypeDef(
        code="REPEAT",
        description="The process of conducting a previous action again. The repeated steps are linked as children.",
        description_de="Ein Prozess, bei dem eine vorige Aktion erneut ausgeführt wird. Die wiederholten Schritte werden als "
        "Kindobjekte verknüpft.",
        generated_code_prefix="REPEAT",
        prev_versions=["EXPERIMENTAL_STEP.SYNTHESIS_STEP.REPEAT:v0"],
        iri=["https://w3id.org/wcso/WCSO_0000025"],
    )

    count = PropertyTypeAssignment(
        code="REPEAT_COUNT",
        data_type="INTEGER",
        property_label="Number of repetitions",
        property_label_de="Anzahl der Wiederholungen",
        description="How often the steps were repeated",
        description_de="Wie oft die Schritte wiederholt wurden",
        mandatory=False,
        section="Repetition Parameters",
        prev_versions=["REPEAT_COUNT:v0"],
    )


class QuenchChemically(Add):
    defs = ObjectTypeDef(
        code="QUENCH_CHEMICALLY",
        description="An action that results in stopping or significantly slowing down a physical process or a chemical reaction by"
        " adding a substance (a subtype of ADD, as in the WCSO).",
        description_de="Eine Aktion, bei der ein physikalischer Prozess oder eine chemische Reaktion durch Zugabe einer Substanz "
        "angehalten oder signifikant verlangsamt wird (ein Untertyp von ADD, wie in der WCSO).",
        generated_code_prefix="QUENCH_CHEM",
        prev_versions=["EXPERIMENTAL_STEP.SYNTHESIS_STEP.ADD.QUENCH_CHEMICALLY:v0"],
        iri=["https://w3id.org/wcso/WCSO_0000026"],
    )


class HeatAndStir(SynthesisStep):
    defs = ObjectTypeDef(
        code="HEAT_AND_STIR",
        description="Heating a sample to a target temperature while stirring it, and optionally cooling it down afterwards "
        "(MINERVA method heat()). The parameters are stored in the child objects HEAT, STIR and (optionally) COOL.",
        description_de="Heizen einer Probe auf eine Zieltemperatur unter Rühren und optional anschließendes Abkühlen (MINERVA-Methode"
        " heat()). Die Parameter werden in den Kindobjekten HEAT, STIR und (optional) COOL gespeichert.",
        generated_code_prefix="HEAT_STIR",
        prev_versions=["EXPERIMENTAL_STEP.SYNTHESIS_STEP.HEAT_AND_STIR:v0"],
    )


class InfuseWhileHeating(SynthesisStep):
    defs = ObjectTypeDef(
        code="INFUSE_WHILE_HEATING",
        description="Adding one or more chemicals continuously (e.g., with a syringe pump) to a sample that is heated and stirred,"
        " and optionally cooling it down afterwards (MINERVA method infuse_while_heating()). The parameters are stored"
        " in the child objects HEAT, STIR, ADD (one per chemical) and (optionally) COOL.",
        description_de="Kontinuierliche Zugabe einer oder mehrerer Chemikalien (z.B. mit einer Spritzenpumpe) zu einer Probe, die "
        "geheizt und gerührt wird, und optional anschließendes Abkühlen (MINERVA-Methode infuse_while_heating()). Die "
        "Parameter werden in den Kindobjekten HEAT, STIR, ADD (eines pro Chemikalie) und (optional) COOL gespeichert.",
        generated_code_prefix="INF_HEAT",
        prev_versions=["EXPERIMENTAL_STEP.SYNTHESIS_STEP.INFUSE_WHILE_HEATING:v0"],
    )


class RemoveSupernatantAndRedisperse(SynthesisStep):
    defs = ObjectTypeDef(
        code="REMOVE_SUPERNATANT_AND_REDISPERSE",
        description="Removing the supernatant (e.g., after centrifugation) and redispersing the residue in a liquid, usually with "
        "sonication (MINERVA method remove_supernatant_and_redisperse()). The parameters are stored in the child "
        "objects REMOVE, ADD and SONICATE.",
        description_de="Entfernen des Überstands (z.B. nach dem Zentrifugieren) und Redispergieren des Rückstands in einer "
        "Flüssigkeit, meist mit Ultraschall (MINERVA-Methode remove_supernatant_and_redisperse()). Die Parameter "
        "werden in den Kindobjekten REMOVE, ADD und SONICATE gespeichert.",
        generated_code_prefix="REM_REDISP",
        prev_versions=[
            "EXPERIMENTAL_STEP.SYNTHESIS_STEP.REMOVE_SUPERNATANT_AND_REDISPERSE:v0"
        ],
    )


class TransferContentToContainer(SynthesisStep):
    defs = ObjectTypeDef(
        code="TRANSFER_CONTENT_TO_CONTAINER",
        description="Transferring the content (or a part of it) of a container to one or more other containers (MINERVA method "
        "transfer_content_to_container()). The parameters are stored in the child objects REMOVE (from the source "
        "container) and ADD (one per target container).",
        description_de="Überführen des Inhalts (oder eines Teils davon) eines Behälters in einen oder mehrere andere Behälter "
        "(MINERVA-Methode transfer_content_to_container()). Die Parameter werden in den Kindobjekten REMOVE (aus dem "
        "Ausgangsbehälter) und ADD (eines pro Zielbehälter) gespeichert.",
        generated_code_prefix="TRANSFER",
        prev_versions=[
            "EXPERIMENTAL_STEP.SYNTHESIS_STEP.TRANSFER_CONTENT_TO_CONTAINER:v0"
        ],
    )


class LaboratoryConditions(EnvironmentalConditions):
    defs = ObjectTypeDef(
        code="LABORATORY_CONDITIONS",
        description="Ambient conditions in a laboratory (air temperature, relative humidity and air pressure), e.g., on the day of"
        " a synthesis. Linked as parent to the synthesis steps.",
        description_de="Umgebungsbedingungen in einem Labor (Lufttemperatur, relative Luftfeuchtigkeit und Luftdruck), z.B. am Tag "
        "einer Synthese. Wird als Elternobjekt mit den Syntheseschritten verknüpft.",
        generated_code_prefix="LAB_COND",
        prev_versions=["ENVIRONMENTAL_CONDITIONS.LABORATORY_CONDITIONS:v0"],
    )

    air_pressure_hpa = PropertyTypeAssignment(
        code="AIR_PRESSURE_HPA",
        data_type="REAL",
        property_label="Air pressure",
        property_label_de="Luftdruck",
        units="hPa",
        description="Ambient air pressure",
        description_de="Umgebungsluftdruck",
        mandatory=False,
        section="Air Conditions",
        prev_versions=["AIR_PRESSURE_HPA:v0"],
    )
