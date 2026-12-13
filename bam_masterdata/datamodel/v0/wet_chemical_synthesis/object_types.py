# AUTO-GENERATED CLASS HIERARCHY — DO NOT EDIT
#
# ExperimentalStep*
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

from bam_masterdata.datamodel.v0.object_types import (
    EnvironmentalConditions,
    ExperimentalStep,
)
from bam_masterdata.metadata.definitions import ObjectTypeDef, PropertyTypeAssignment


class SynthesisStep(ExperimentalStep):
    defs = ObjectTypeDef(
        code="EXPERIMENTAL_STEP.SYNTHESIS_STEP",
        description="""A step of a (wet-chemical) synthesis, e.g., carried out by an automated synthesis platform such as MINERVA. Parent type of all wet-chemical process types. The hardware, chemicals, containers and samples involved in the step are linked as parents and children, and the ambient conditions (LABORATORY_CONDITIONS) as parent.//Ein Schritt einer (nasschemischen) Synthese, z.B. ausgeführt von einer automatisierten Syntheseplattform wie MINERVA. Übergeordneter Typ aller nasschemischen Prozesstypen. Die beteiligten Geräte, Chemikalien, Behälter und Proben werden als Eltern- bzw. Kindobjekte verknüpft, und die Umgebungsbedingungen (LABORATORY_CONDITIONS) als Elternobjekt.""",
        generated_code_prefix="EXP.SYN",
    )

    step_number = PropertyTypeAssignment(
        code="SYNTHESIS_STEP_NUMBER",
        data_type="INTEGER",
        property_label="Step number",
        description="""Position of the step within its synthesis (reaction)//Position des Schritts innerhalb seiner Synthese (Reaktion)""",
        mandatory=False,
        section="Synthesis Step Details",
    )

    execution_mode = PropertyTypeAssignment(
        code="SYNTHESIS_STEP_EXECUTION_MODE",
        data_type="CONTROLLEDVOCABULARY",
        vocabulary_code="SYNTHESIS_STEP_EXECUTION_MODE",
        property_label="Execution mode",
        description="""Whether the step was carried out automatically by a synthesis platform, manually, or only simulated (planned)//Ob der Schritt automatisch von einer Syntheseplattform oder manuell ausgeführt oder nur simuliert (geplant) wurde""",
        mandatory=False,
        section="Synthesis Step Details",
    )

    status = PropertyTypeAssignment(
        code="SYNTHESIS_STEP_STATUS",
        data_type="CONTROLLEDVOCABULARY",
        vocabulary_code="SYNTHESIS_STEP_STATUS",
        property_label="Status",
        description="""Status of the step (in v1, the inherited ACTIVITY_STATUS is used instead)//Status des Schritts (in v1 wird stattdessen das geerbte ACTIVITY_STATUS verwendet)""",
        mandatory=False,
        section="Synthesis Step Details",
    )

    error_message = PropertyTypeAssignment(
        code="SYNTHESIS_STEP_ERROR_MESSAGE",
        data_type="MULTILINE_VARCHAR",
        property_label="Error message",
        description="""Error message if the step failed//Fehlermeldung, falls der Schritt fehlgeschlagen ist""",
        mandatory=False,
        section="Synthesis Step Details",
    )

    atmosphere = PropertyTypeAssignment(
        code="SYNTHESIS_STEP_ATMOSPHERE",
        data_type="CONTROLLEDVOCABULARY",
        vocabulary_code="SYNTHESIS_STEP_ATMOSPHERE",
        property_label="Atmosphere",
        description="""Atmosphere under which the step was carried out//Atmosphäre, unter der der Schritt ausgeführt wurde""",
        mandatory=False,
        section="Synthesis Step Details",
    )


class Remove(SynthesisStep):
    defs = ObjectTypeDef(
        code="EXPERIMENTAL_STEP.SYNTHESIS_STEP.REMOVE",
        description="""Removing is a process that denotes the act of removing one or more constituents from a mixture, leaving at least one other constituent behind.//Der Vorgang, bei dem einer oder mehrere Teile einer Mischung entfernt werden, wobei mindestens ein Teil der Mischung zurückbleibt.""",
        generated_code_prefix="EXP.SYN_REM",
    )

    volume_ml = PropertyTypeAssignment(
        code="REMOVE_VOLUME_ML",
        data_type="REAL",
        property_label="Removed volume",
        units="mL",
        description="""Volume that was removed//Volumen, das entfernt wurde""",
        mandatory=False,
        section="Removal Parameters",
    )

    rate_ml_per_min = PropertyTypeAssignment(
        code="REMOVE_RATE_ML_PER_MIN",
        data_type="REAL",
        property_label="Removal rate",
        units="mL/min",
        description="""Rate at which the liquid was removed//Rate, mit der die Flüssigkeit entfernt wurde""",
        mandatory=False,
        section="Removal Parameters",
    )

    phase = PropertyTypeAssignment(
        code="REMOVE_PHASE",
        data_type="CONTROLLEDVOCABULARY",
        vocabulary_code="REMOVED_PHASE",
        property_label="Removed phase",
        description="""Part of the mixture that was removed//Teil der Mischung, der entfernt wurde""",
        mandatory=False,
        section="Removal Parameters",
    )


class Sonicate(SynthesisStep):
    defs = ObjectTypeDef(
        code="EXPERIMENTAL_STEP.SYNTHESIS_STEP.SONICATE",
        description="""Sonication is a process describing a technique that uses sound energy to agitate or disrupt the components of a sample.//Eine Technik, bei der Schall eingesetzt wird, um die Komponenten einer Probe zu agitieren oder zu verteilen.""",
        generated_code_prefix="EXP.SYN_SON",
    )

    time_s = PropertyTypeAssignment(
        code="SONICATE_TIME_S",
        data_type="REAL",
        property_label="Sonication time",
        units="s",
        description="""Duration of the sonication (without pauses in pulsed mode)//Dauer der Ultraschallbehandlung (ohne Pausen im gepulsten Betrieb)""",
        mandatory=False,
        section="Sonication Parameters",
    )

    temperature_celsius = PropertyTypeAssignment(
        code="SONICATE_TEMPERATURE_CELSIUS",
        data_type="REAL",
        property_label="Sonication temperature",
        units="celsius",
        description="""Temperature of the sample or bath during the sonication//Temperatur der Probe bzw. des Bads während der Ultraschallbehandlung""",
        mandatory=False,
        section="Sonication Parameters",
    )

    power_percent = PropertyTypeAssignment(
        code="SONICATE_POWER_PERCENT",
        data_type="REAL",
        property_label="Relative power",
        units="%",
        description="""Sonication power as percentage of the maximum power of the sonicator//Leistung der Ultraschallbehandlung in Prozent der maximalen Leistung des Geräts""",
        mandatory=False,
        section="Sonication Parameters",
    )

    power_w = PropertyTypeAssignment(
        code="SONICATE_POWER_W",
        data_type="REAL",
        property_label="Power",
        units="W",
        description="""Sonication power//Leistung der Ultraschallbehandlung""",
        mandatory=False,
        section="Sonication Parameters",
    )

    amplitude_percent = PropertyTypeAssignment(
        code="SONICATE_AMPLITUDE_PERCENT",
        data_type="REAL",
        property_label="Amplitude",
        units="%",
        description="""Amplitude as percentage of the maximum amplitude of the sonicator (probe sonicators)//Amplitude in Prozent der maximalen Amplitude des Geräts (Sonotroden)""",
        mandatory=False,
        section="Sonication Parameters",
    )

    frequency_khz = PropertyTypeAssignment(
        code="SONICATE_FREQUENCY_KHZ",
        data_type="REAL",
        property_label="Frequency",
        units="kHz",
        description="""Ultrasound frequency//Ultraschallfrequenz""",
        mandatory=False,
        section="Sonication Parameters",
    )

    pulse_on_time_s = PropertyTypeAssignment(
        code="SONICATE_PULSE_ON_TIME_S",
        data_type="REAL",
        property_label="Pulse duration",
        units="s",
        description="""Duration of a pulse in pulsed mode//Dauer eines Pulses im gepulsten Betrieb""",
        mandatory=False,
        section="Sonication Parameters",
    )

    pulse_off_time_s = PropertyTypeAssignment(
        code="SONICATE_PULSE_OFF_TIME_S",
        data_type="REAL",
        property_label="Pulse pause",
        units="s",
        description="""Pause between two pulses in pulsed mode//Pause zwischen zwei Pulsen im gepulsten Betrieb""",
        mandatory=False,
        section="Sonication Parameters",
    )

    mode = PropertyTypeAssignment(
        code="SONICATE_MODE",
        data_type="CONTROLLEDVOCABULARY",
        vocabulary_code="SONICATION_MODE",
        property_label="Sonication mode",
        description="""Type of sonication//Art der Ultraschallbehandlung""",
        mandatory=False,
        section="Sonication Parameters",
    )


class Centrifuge(SynthesisStep):
    defs = ObjectTypeDef(
        code="EXPERIMENTAL_STEP.SYNTHESIS_STEP.CENTRIFUGE",
        description="""A process for separating components of a mixture by density using centrifugal forces generated by a spinning rotor. The containers that were centrifuged together are linked as parents.//Ein Prozess zur Trennung von Komponenten einer Mischung gemäß ihrer Dichte durch den Einfluss von Zentrifugalkräften eines sich drehenden Rotors. Die gemeinsam zentrifugierten Behälter werden als Elternobjekte verknüpft.""",
        generated_code_prefix="EXP.SYN_CEN",
    )

    speed_rpm = PropertyTypeAssignment(
        code="CENTRIFUGE_SPEED_RPM",
        data_type="REAL",
        property_label="Rotation speed",
        units="rpm",
        description="""Rotation speed of the rotor//Drehzahl des Rotors""",
        mandatory=False,
        section="Centrifugation Parameters",
    )

    speed_rcf = PropertyTypeAssignment(
        code="CENTRIFUGE_SPEED_RCF",
        data_type="REAL",
        property_label="Relative centrifugal force",
        units="g_0",
        description="""Relative centrifugal force as multiple of the standard gravity (x g)//Relative Zentrifugalbeschleunigung als Vielfaches der Normfallbeschleunigung (x g)""",
        mandatory=False,
        section="Centrifugation Parameters",
    )

    time_s = PropertyTypeAssignment(
        code="CENTRIFUGE_TIME_S",
        data_type="REAL",
        property_label="Centrifugation time",
        units="s",
        description="""Duration of the centrifugation at the set speed//Dauer der Zentrifugation bei der eingestellten Drehzahl""",
        mandatory=False,
        section="Centrifugation Parameters",
    )

    temperature_celsius = PropertyTypeAssignment(
        code="CENTRIFUGE_TEMPERATURE_CELSIUS",
        data_type="REAL",
        property_label="Centrifugation temperature",
        units="celsius",
        description="""Temperature of the centrifuge during the centrifugation//Temperatur der Zentrifuge während der Zentrifugation""",
        mandatory=False,
        section="Centrifugation Parameters",
    )

    acceleration_level = PropertyTypeAssignment(
        code="CENTRIFUGE_ACCELERATION_LEVEL",
        data_type="INTEGER",
        property_label="Acceleration level",
        description="""Acceleration setting of the centrifuge (device-specific level)//Beschleunigungseinstellung der Zentrifuge (gerätespezifische Stufe)""",
        mandatory=False,
        section="Centrifugation Parameters",
    )

    deceleration_level = PropertyTypeAssignment(
        code="CENTRIFUGE_DECELERATION_LEVEL",
        data_type="INTEGER",
        property_label="Deceleration level",
        description="""Deceleration (braking) setting of the centrifuge (device-specific level)//Bremseinstellung der Zentrifuge (gerätespezifische Stufe)""",
        mandatory=False,
        section="Centrifugation Parameters",
    )


class Degas(SynthesisStep):
    defs = ObjectTypeDef(
        code="EXPERIMENTAL_STEP.SYNTHESIS_STEP.DEGAS",
        description="""A preparative step involving the removal of dissolved gases from a sample.//Ein präparativer Schritt, bei dem gelöstes Gas aus einer Probe entfernt wird.""",
        generated_code_prefix="EXP.SYN_DEG",
    )

    method = PropertyTypeAssignment(
        code="DEGAS_METHOD",
        data_type="CONTROLLEDVOCABULARY",
        vocabulary_code="DEGASSING_METHOD",
        property_label="Method",
        description="""Method used for degassing//Methode zum Entgasen""",
        mandatory=False,
        section="Degassing Parameters",
    )

    gas = PropertyTypeAssignment(
        code="DEGAS_GAS",
        data_type="CONTROLLEDVOCABULARY",
        vocabulary_code="PURGE_GAS",
        property_label="Purge gas",
        description="""Gas used for purging//Zum Spülen verwendetes Gas""",
        mandatory=False,
        section="Degassing Parameters",
    )

    gas_flow_rate_ml_per_min = PropertyTypeAssignment(
        code="DEGAS_GAS_FLOW_RATE_ML_PER_MIN",
        data_type="REAL",
        property_label="Gas flow rate",
        units="mL/min",
        description="""Flow rate of the purge gas//Flussrate des Spülgases""",
        mandatory=False,
        section="Degassing Parameters",
    )

    pressure_mbar = PropertyTypeAssignment(
        code="DEGAS_PRESSURE_MBAR",
        data_type="REAL",
        property_label="Pressure",
        units="mbar",
        description="""Pressure applied for degassing//Zum Entgasen angelegter Druck""",
        mandatory=False,
        section="Degassing Parameters",
    )

    time_s = PropertyTypeAssignment(
        code="DEGAS_TIME_S",
        data_type="REAL",
        property_label="Degassing time",
        units="s",
        description="""Duration of the degassing//Dauer des Entgasens""",
        mandatory=False,
        section="Degassing Parameters",
    )

    cycles = PropertyTypeAssignment(
        code="DEGAS_CYCLES",
        data_type="INTEGER",
        property_label="Number of cycles",
        description="""Number of degassing cycles (e.g., freeze-pump-thaw cycles)//Anzahl der Entgasungszyklen (z.B. Freeze-Pump-Thaw-Zyklen)""",
        mandatory=False,
        section="Degassing Parameters",
    )


class Precipitate(SynthesisStep):
    defs = ObjectTypeDef(
        code="EXPERIMENTAL_STEP.SYNTHESIS_STEP.PRECIPITATE",
        description="""A process that involves the formation of separable solid products from a liquid solution or dispersion.//Ein Prozess, bei dem abtrennbare Feststoffe aus einer flüssigen Lösung oder Dispersion erhalten werden.""",
        generated_code_prefix="EXP.SYN_PRE",
    )

    method = PropertyTypeAssignment(
        code="PRECIPITATE_METHOD",
        data_type="CONTROLLEDVOCABULARY",
        vocabulary_code="PRECIPITATION_METHOD",
        property_label="Method",
        description="""How the precipitation was induced//Wie die Fällung ausgelöst wurde""",
        mandatory=False,
        section="Precipitation Parameters",
    )

    temperature_celsius = PropertyTypeAssignment(
        code="PRECIPITATE_TEMPERATURE_CELSIUS",
        data_type="REAL",
        property_label="Precipitation temperature",
        units="celsius",
        description="""Temperature during the precipitation//Temperatur während der Fällung""",
        mandatory=False,
        section="Precipitation Parameters",
    )

    time_s = PropertyTypeAssignment(
        code="PRECIPITATE_TIME_S",
        data_type="REAL",
        property_label="Precipitation time",
        units="s",
        description="""Duration of the precipitation (e.g., aging time)//Dauer der Fällung (z.B. Alterungszeit)""",
        mandatory=False,
        section="Precipitation Parameters",
    )


class Wash(SynthesisStep):
    defs = ObjectTypeDef(
        code="EXPERIMENTAL_STEP.SYNTHESIS_STEP.WASH",
        description="""Washing is a process by which a material entity acting as contaminant is removed by application of one or more cycles of solution.//Ein Prozess, bei dem ein Material, das als Verunreinigung auftritt, unter Anwendung einer oder mehrerer Zyklen einer Lösung entfernt wird.""",
        generated_code_prefix="EXP.SYN_WAS",
    )

    cycles = PropertyTypeAssignment(
        code="WASH_CYCLES",
        data_type="INTEGER",
        property_label="Number of cycles",
        description="""Number of washing cycles//Anzahl der Waschzyklen""",
        mandatory=False,
        section="Washing Parameters",
    )

    volume_ml = PropertyTypeAssignment(
        code="WASH_VOLUME_ML",
        data_type="REAL",
        property_label="Volume per cycle",
        units="mL",
        description="""Volume of the washing solution per cycle//Volumen der Waschlösung pro Zyklus""",
        mandatory=False,
        section="Washing Parameters",
    )

    method = PropertyTypeAssignment(
        code="WASH_METHOD",
        data_type="CONTROLLEDVOCABULARY",
        vocabulary_code="WASHING_METHOD",
        property_label="Method",
        description="""Method used for washing//Methode zum Waschen""",
        mandatory=False,
        section="Washing Parameters",
    )


class Cool(SynthesisStep):
    defs = ObjectTypeDef(
        code="EXPERIMENTAL_STEP.SYNTHESIS_STEP.COOL",
        description="""The transfer of thermal energy from a sample to its surrounding environment.//Der Transfer von Wärmeenergie von einer Probe in die Umgebung.""",
        generated_code_prefix="EXP.SYN_COO",
    )

    target_temperature_celsius = PropertyTypeAssignment(
        code="COOL_TARGET_TEMPERATURE_CELSIUS",
        data_type="REAL",
        property_label="Target temperature",
        units="celsius",
        description="""Temperature to which the sample was cooled//Temperatur, auf die die Probe abgekühlt wurde""",
        mandatory=False,
        section="Cooling Parameters",
    )

    rate_k_per_min = PropertyTypeAssignment(
        code="COOL_RATE_K_PER_MIN",
        data_type="REAL",
        property_label="Cooling rate",
        units="K/min",
        description="""Rate at which the temperature was lowered//Rate, mit der die Temperatur abgesenkt wurde""",
        mandatory=False,
        section="Cooling Parameters",
    )

    time_s = PropertyTypeAssignment(
        code="COOL_TIME_S",
        data_type="REAL",
        property_label="Cooling time",
        units="s",
        description="""Duration of the cooling//Dauer des Abkühlens""",
        mandatory=False,
        section="Cooling Parameters",
    )

    active = PropertyTypeAssignment(
        code="COOL_ACTIVE",
        data_type="BOOLEAN",
        property_label="Active cooling",
        description="""Whether the sample was actively cooled (e.g., with a fan or a cooling bath) instead of cooling down passively//Ob die Probe aktiv gekühlt wurde (z.B. mit einem Lüfter oder Kühlbad) statt passiv abzukühlen""",
        mandatory=False,
        section="Cooling Parameters",
    )

    method = PropertyTypeAssignment(
        code="COOL_METHOD",
        data_type="CONTROLLEDVOCABULARY",
        vocabulary_code="COOLING_METHOD",
        property_label="Method",
        description="""Method used for cooling//Methode zum Abkühlen""",
        mandatory=False,
        section="Cooling Parameters",
    )


class Quench(SynthesisStep):
    defs = ObjectTypeDef(
        code="EXPERIMENTAL_STEP.SYNTHESIS_STEP.QUENCH",
        description="""An action that results in stopping or significantly slowing down a physical process or a chemical reaction.//Eine Technik, bei der ein physikalischer Prozess oder eine chemische Reaktion angehalten oder signifikant verlangsamt wird.""",
        generated_code_prefix="EXP.SYN_QUE",
    )

    method = PropertyTypeAssignment(
        code="QUENCH_METHOD",
        data_type="CONTROLLEDVOCABULARY",
        vocabulary_code="QUENCHING_METHOD",
        property_label="Method",
        description="""Method used for stopping the process or reaction//Methode zum Stoppen des Prozesses oder der Reaktion""",
        mandatory=False,
        section="Quenching Parameters",
    )

    temperature_celsius = PropertyTypeAssignment(
        code="QUENCH_TEMPERATURE_CELSIUS",
        data_type="REAL",
        property_label="Quenching temperature",
        units="celsius",
        description="""Temperature to which the sample was brought for quenching//Temperatur, auf die die Probe zum Quenchen gebracht wurde""",
        mandatory=False,
        section="Quenching Parameters",
    )


class Heat(SynthesisStep):
    defs = ObjectTypeDef(
        code="EXPERIMENTAL_STEP.SYNTHESIS_STEP.HEAT",
        description="""A sample preparation step involving the increase in temperature of a sample.//Ein präparativer Schritt, bei dem die Temperatur einer Probe erhöht wird.""",
        generated_code_prefix="EXP.SYN_HEA",
    )

    temperature_celsius = PropertyTypeAssignment(
        code="HEAT_TEMPERATURE_CELSIUS",
        data_type="REAL",
        property_label="Heating temperature",
        units="celsius",
        description="""Target temperature of the heating//Zieltemperatur des Heizens""",
        mandatory=False,
        section="Heating Parameters",
    )

    time_s = PropertyTypeAssignment(
        code="HEAT_TIME_S",
        data_type="REAL",
        property_label="Heating time",
        units="s",
        description="""Duration of the heating at the target temperature (without heating up and temperature stabilization)//Dauer des Heizens bei der Zieltemperatur (ohne Aufheizen und Temperaturstabilisierung)""",
        mandatory=False,
        section="Heating Parameters",
    )

    rate_k_per_min = PropertyTypeAssignment(
        code="HEAT_RATE_K_PER_MIN",
        data_type="REAL",
        property_label="Heating rate",
        units="K/min",
        description="""Rate at which the temperature was increased//Rate, mit der die Temperatur erhöht wurde""",
        mandatory=False,
        section="Heating Parameters",
    )

    temperature_stabilization_time_s = PropertyTypeAssignment(
        code="HEAT_TEMPERATURE_STABILIZATION_TIME_S",
        data_type="REAL",
        property_label="Temperature stabilization time",
        units="s",
        description="""Time for which the temperature had to stay within the maximum temperature deviation before the heating time started//Zeit, für die die Temperatur innerhalb der maximalen Temperaturabweichung bleiben musste, bevor die Heizdauer begann""",
        mandatory=False,
        section="Heating Parameters",
    )

    maximum_temperature_deviation_k = PropertyTypeAssignment(
        code="HEAT_MAXIMUM_TEMPERATURE_DEVIATION_K",
        data_type="REAL",
        property_label="Maximum temperature deviation",
        units="K",
        description="""Maximum deviation from the target temperature that was accepted as stable//Maximale Abweichung von der Zieltemperatur, die als stabil akzeptiert wurde""",
        mandatory=False,
        section="Heating Parameters",
    )

    temperature_sensor = PropertyTypeAssignment(
        code="HEAT_TEMPERATURE_SENSOR",
        data_type="CONTROLLEDVOCABULARY",
        vocabulary_code="TEMPERATURE_SENSOR_POSITION",
        property_label="Temperature sensor",
        description="""Temperature sensor used for controlling the temperature//Für die Temperaturregelung verwendeter Temperatursensor""",
        mandatory=False,
        section="Heating Parameters",
    )

    temperature_program = PropertyTypeAssignment(
        code="HEAT_TEMPERATURE_PROGRAM",
        data_type="JSON",
        property_label="Temperature program",
        description="""Temperature program for heating with several steps or ramps (list of temperatures in °C and times in s)//Temperaturprogramm für das Heizen mit mehreren Stufen oder Rampen (Liste von Temperaturen in °C und Zeiten in s)""",
        mandatory=False,
        section="Heating Parameters",
    )


class Stir(SynthesisStep):
    defs = ObjectTypeDef(
        code="EXPERIMENTAL_STEP.SYNTHESIS_STEP.STIR",
        description="""A process that involves the mechanical agitation of a sample, typically in a circular motion.//Ein Prozess, bei dem eine Probe mechanisch bewegt wird, typischerweise in einer kreisförmigen Bewegung.""",
        generated_code_prefix="EXP.SYN_STI",
    )

    speed_rpm = PropertyTypeAssignment(
        code="STIR_SPEED_RPM",
        data_type="REAL",
        property_label="Stirring speed",
        units="rpm",
        description="""Rotation speed of the stirrer//Drehzahl des Rührers""",
        mandatory=False,
        section="Stirring Parameters",
    )

    time_s = PropertyTypeAssignment(
        code="STIR_TIME_S",
        data_type="REAL",
        property_label="Stirring time",
        units="s",
        description="""Duration of the stirring//Dauer des Rührens""",
        mandatory=False,
        section="Stirring Parameters",
    )

    method = PropertyTypeAssignment(
        code="STIR_METHOD",
        data_type="CONTROLLEDVOCABULARY",
        vocabulary_code="STIRRING_METHOD",
        property_label="Method",
        description="""Method used for stirring//Methode zum Rühren""",
        mandatory=False,
        section="Stirring Parameters",
    )


class Mix(SynthesisStep):
    defs = ObjectTypeDef(
        code="EXPERIMENTAL_STEP.SYNTHESIS_STEP.MIX",
        description="""The combination of two or more materials of different characteristics.//Die Kombination von zwei oder mehr Materialien mit unterschiedlichen Eigenschaften.""",
        generated_code_prefix="EXP.SYN_MIX",
    )

    method = PropertyTypeAssignment(
        code="MIX_METHOD",
        data_type="CONTROLLEDVOCABULARY",
        vocabulary_code="MIXING_METHOD",
        property_label="Method",
        description="""Method used for mixing//Methode zum Mischen""",
        mandatory=False,
        section="Mixing Parameters",
    )

    speed_rpm = PropertyTypeAssignment(
        code="MIX_SPEED_RPM",
        data_type="REAL",
        property_label="Mixing speed",
        units="rpm",
        description="""Rotation or shaking speed of the mixer//Dreh- oder Schüttelgeschwindigkeit des Mischers""",
        mandatory=False,
        section="Mixing Parameters",
    )

    time_s = PropertyTypeAssignment(
        code="MIX_TIME_S",
        data_type="REAL",
        property_label="Mixing time",
        units="s",
        description="""Duration of the mixing//Dauer des Mischens""",
        mandatory=False,
        section="Mixing Parameters",
    )


class Dry(SynthesisStep):
    defs = ObjectTypeDef(
        code="EXPERIMENTAL_STEP.SYNTHESIS_STEP.DRY",
        description="""The process of removing a solvent from a substance.//Ein Prozess, bei dem ein Lösungsmittel von einer Substanz entfernt wird.""",
        generated_code_prefix="EXP.SYN_DRY",
    )

    method = PropertyTypeAssignment(
        code="DRY_METHOD",
        data_type="CONTROLLEDVOCABULARY",
        vocabulary_code="DRYING_METHOD",
        property_label="Method",
        description="""Method used for drying//Methode zum Trocknen""",
        mandatory=False,
        section="Drying Parameters",
    )

    temperature_celsius = PropertyTypeAssignment(
        code="DRY_TEMPERATURE_CELSIUS",
        data_type="REAL",
        property_label="Drying temperature",
        units="celsius",
        description="""Temperature during the drying//Temperatur während des Trocknens""",
        mandatory=False,
        section="Drying Parameters",
    )

    pressure_mbar = PropertyTypeAssignment(
        code="DRY_PRESSURE_MBAR",
        data_type="REAL",
        property_label="Pressure",
        units="mbar",
        description="""Pressure during the drying//Druck während des Trocknens""",
        mandatory=False,
        section="Drying Parameters",
    )

    time_s = PropertyTypeAssignment(
        code="DRY_TIME_S",
        data_type="REAL",
        property_label="Drying time",
        units="s",
        description="""Duration of the drying//Dauer des Trocknens""",
        mandatory=False,
        section="Drying Parameters",
    )


class Add(SynthesisStep):
    defs = ObjectTypeDef(
        code="EXPERIMENTAL_STEP.SYNTHESIS_STEP.ADD",
        description="""The process of adding a physical entity to an existing entity or collection. One object per added chemical; the chemical and its source container are linked as parents, the target container or sample as child.//Ein Prozess, bei dem eine physische Entität zu einer vorhandenen Entität oder Sammlung hinzugefügt wird. Ein Objekt pro zugegebener Chemikalie; die Chemikalie und ihr Vorratsbehälter werden als Elternobjekte verknüpft, der Zielbehälter bzw. die Probe als Kindobjekt.""",
        generated_code_prefix="EXP.SYN_ADD",
    )

    volume_ml = PropertyTypeAssignment(
        code="ADD_VOLUME_ML",
        data_type="REAL",
        property_label="Added volume",
        units="mL",
        description="""Volume of the chemical or solution that was added//Volumen der zugegebenen Chemikalie oder Lösung""",
        mandatory=False,
        section="Addition Parameters",
    )

    mass_mg = PropertyTypeAssignment(
        code="ADD_MASS_MG",
        data_type="REAL",
        property_label="Added mass",
        units="mg",
        description="""Mass of the added substance (for solutions: of the dissolved substance)//Masse der zugegebenen Substanz (bei Lösungen: der gelösten Substanz)""",
        mandatory=False,
        section="Addition Parameters",
    )

    molar_amount_mmol = PropertyTypeAssignment(
        code="ADD_MOLAR_AMOUNT_MMOL",
        data_type="REAL",
        property_label="Added molar amount",
        units="mmol",
        description="""Molar amount of the added substance (for solutions: of the dissolved substance)//Stoffmenge der zugegebenen Substanz (bei Lösungen: der gelösten Substanz)""",
        mandatory=False,
        section="Addition Parameters",
    )

    concentration_mol_per_l = PropertyTypeAssignment(
        code="ADD_CONCENTRATION_MOL_PER_L",
        data_type="REAL",
        property_label="Concentration",
        units="mol/L",
        description="""Molar concentration of the added solution//Stoffmengenkonzentration der zugegebenen Lösung""",
        mandatory=False,
        section="Addition Parameters",
    )

    mass_concentration_g_per_l = PropertyTypeAssignment(
        code="ADD_MASS_CONCENTRATION_G_PER_L",
        data_type="REAL",
        property_label="Mass concentration",
        units="g/L",
        description="""Mass concentration of the added solution//Massenkonzentration der zugegebenen Lösung""",
        mandatory=False,
        section="Addition Parameters",
    )

    rate_ml_per_min = PropertyTypeAssignment(
        code="ADD_RATE_ML_PER_MIN",
        data_type="REAL",
        property_label="Addition rate",
        units="mL/min",
        description="""Rate at which the chemical was added//Rate, mit der die Chemikalie zugegeben wurde""",
        mandatory=False,
        section="Addition Parameters",
    )

    withdraw_rate_ml_per_min = PropertyTypeAssignment(
        code="ADD_WITHDRAW_RATE_ML_PER_MIN",
        data_type="REAL",
        property_label="Withdraw rate",
        units="mL/min",
        description="""Rate at which the chemical was withdrawn from its container (e.g., by a pipette or a syringe pump)//Rate, mit der die Chemikalie aus ihrem Behälter aufgenommen wurde (z.B. mit einer Pipette oder Spritzenpumpe)""",
        mandatory=False,
        section="Addition Parameters",
    )

    mode = PropertyTypeAssignment(
        code="ADD_MODE",
        data_type="CONTROLLEDVOCABULARY",
        vocabulary_code="ADDITION_MODE",
        property_label="Addition mode",
        description="""How the chemical was added//Wie die Chemikalie zugegeben wurde""",
        mandatory=False,
        section="Addition Parameters",
    )


class Filter(SynthesisStep):
    defs = ObjectTypeDef(
        code="EXPERIMENTAL_STEP.SYNTHESIS_STEP.FILTER",
        description="""A process for separating solids from liquids by allowing the liquid to pass through a fine, porous mesh that retains the solids.//Ein Prozess, bei dem Feststoffe von Flüssigkeiten abgetrennt werden, indem die Flüssigkeit durch ein feines, poröses Netzwerk geleitet wird, das die Feststoffe zurückhält.""",
        generated_code_prefix="EXP.SYN_FIL",
    )

    method = PropertyTypeAssignment(
        code="FILTER_METHOD",
        data_type="CONTROLLEDVOCABULARY",
        vocabulary_code="FILTRATION_METHOD",
        property_label="Method",
        description="""Method used for filtering//Methode zum Filtern""",
        mandatory=False,
        section="Filtration Parameters",
    )

    pore_size_um = PropertyTypeAssignment(
        code="FILTER_PORE_SIZE_UM",
        data_type="REAL",
        property_label="Pore size",
        units="um",
        description="""Pore size of the filter//Porengröße des Filters""",
        mandatory=False,
        section="Filtration Parameters",
    )

    material = PropertyTypeAssignment(
        code="FILTER_MATERIAL",
        data_type="VARCHAR",
        property_label="Filter material",
        description="""Material of the filter (e.g., PTFE, cellulose acetate)//Material des Filters (z.B. PTFE, Celluloseacetat)""",
        mandatory=False,
        section="Filtration Parameters",
    )

    volume_ml = PropertyTypeAssignment(
        code="FILTER_VOLUME_ML",
        data_type="REAL",
        property_label="Filtered volume",
        units="mL",
        description="""Volume that was filtered//Volumen, das filtriert wurde""",
        mandatory=False,
        section="Filtration Parameters",
    )


class Dialyze(SynthesisStep):
    defs = ObjectTypeDef(
        code="EXPERIMENTAL_STEP.SYNTHESIS_STEP.DIALYZE",
        description="""A process for separating or exchanging small molecules or ions of a solution or dispersion by diffusion through a semipermeable membrane into a dialysis medium (dialysate). (Not in the WCSO yet.)//Ein Prozess, bei dem kleine Moleküle oder Ionen einer Lösung oder Dispersion durch Diffusion durch eine semipermeable Membran in ein Dialysemedium (Dialysat) abgetrennt oder ausgetauscht werden. (Noch nicht in der WCSO.)""",
        generated_code_prefix="EXP.SYN_DIA",
    )

    mwco_kda = PropertyTypeAssignment(
        code="DIALYZE_MWCO_KDA",
        data_type="REAL",
        property_label="Molecular weight cut-off",
        units="kDa",
        description="""Molecular weight cut-off (MWCO) of the dialysis membrane//Molekulargewichtsgrenze (MWCO) der Dialysemembran""",
        mandatory=False,
        section="Dialysis Parameters",
    )

    membrane_material = PropertyTypeAssignment(
        code="DIALYZE_MEMBRANE_MATERIAL",
        data_type="VARCHAR",
        property_label="Membrane material",
        description="""Material of the dialysis membrane (e.g., regenerated cellulose, polyethersulfone (PES))//Material der Dialysemembran (z.B. regenerierte Cellulose, Polyethersulfon (PES))""",
        mandatory=False,
        section="Dialysis Parameters",
    )

    volume_ml = PropertyTypeAssignment(
        code="DIALYZE_VOLUME_ML",
        data_type="REAL",
        property_label="Dialyzed volume",
        units="mL",
        description="""Volume of the sample that was dialyzed//Volumen der Probe, die dialysiert wurde""",
        mandatory=False,
        section="Dialysis Parameters",
    )

    dialysate_volume_ml = PropertyTypeAssignment(
        code="DIALYZE_DIALYSATE_VOLUME_ML",
        data_type="REAL",
        property_label="Dialysate volume",
        units="mL",
        description="""Volume of the dialysis medium (per change)//Volumen des Dialysemediums (pro Wechsel)""",
        mandatory=False,
        section="Dialysis Parameters",
    )

    dialysate_changes = PropertyTypeAssignment(
        code="DIALYZE_DIALYSATE_CHANGES",
        data_type="INTEGER",
        property_label="Number of dialysate changes",
        description="""How often the dialysis medium was exchanged//Wie oft das Dialysemedium gewechselt wurde""",
        mandatory=False,
        section="Dialysis Parameters",
    )

    time_s = PropertyTypeAssignment(
        code="DIALYZE_TIME_S",
        data_type="REAL",
        property_label="Dialysis time",
        units="s",
        description="""Total duration of the dialysis//Gesamtdauer der Dialyse""",
        mandatory=False,
        section="Dialysis Parameters",
    )

    temperature_celsius = PropertyTypeAssignment(
        code="DIALYZE_TEMPERATURE_CELSIUS",
        data_type="REAL",
        property_label="Dialysis temperature",
        units="celsius",
        description="""Temperature of the dialysis medium//Temperatur des Dialysemediums""",
        mandatory=False,
        section="Dialysis Parameters",
    )


class Dissolve(SynthesisStep):
    defs = ObjectTypeDef(
        code="EXPERIMENTAL_STEP.SYNTHESIS_STEP.DISSOLVE",
        description="""A mixing step where a soluble component is mixed with a liquid component.//Ein Mischungsschritt, bei dem eine lösliche Komponente mit einer flüssigen Komponente gemischt wird.""",
        generated_code_prefix="EXP.SYN_DIS",
    )

    method = PropertyTypeAssignment(
        code="DISSOLVE_METHOD",
        data_type="CONTROLLEDVOCABULARY",
        vocabulary_code="DISSOLVING_METHOD",
        property_label="Method",
        description="""Method used for dissolving or dispersing//Methode zum Auflösen oder Dispergieren""",
        mandatory=False,
        section="Dissolving Parameters",
    )

    temperature_celsius = PropertyTypeAssignment(
        code="DISSOLVE_TEMPERATURE_CELSIUS",
        data_type="REAL",
        property_label="Dissolving temperature",
        units="celsius",
        description="""Temperature during the dissolving//Temperatur während des Auflösens""",
        mandatory=False,
        section="Dissolving Parameters",
    )

    time_s = PropertyTypeAssignment(
        code="DISSOLVE_TIME_S",
        data_type="REAL",
        property_label="Dissolving time",
        units="s",
        description="""Duration of the dissolving//Dauer des Auflösens""",
        mandatory=False,
        section="Dissolving Parameters",
    )

    solvent_volume_ml = PropertyTypeAssignment(
        code="DISSOLVE_SOLVENT_VOLUME_ML",
        data_type="REAL",
        property_label="Solvent volume",
        units="mL",
        description="""Volume of the solvent//Volumen des Lösungsmittels""",
        mandatory=False,
        section="Dissolving Parameters",
    )


class Partition(SynthesisStep):
    defs = ObjectTypeDef(
        code="EXPERIMENTAL_STEP.SYNTHESIS_STEP.PARTITION",
        description="""A process, in which a substance is allowed to distribute between two or more immiscible phases at equilibrium.//Ein Prozess, bei dem eine Substanz sich über zwei oder mehr Phasen im Gleichgewicht verteilen kann.""",
        generated_code_prefix="EXP.SYN_PAR",
    )

    kept_phase = PropertyTypeAssignment(
        code="PARTITION_KEPT_PHASE",
        data_type="CONTROLLEDVOCABULARY",
        vocabulary_code="PARTITION_PHASE",
        property_label="Kept phase",
        description="""Phase that was kept//Phase, die behalten wurde""",
        mandatory=False,
        section="Partition Parameters",
    )

    cycles = PropertyTypeAssignment(
        code="PARTITION_CYCLES",
        data_type="INTEGER",
        property_label="Number of cycles",
        description="""Number of partition (extraction) cycles//Anzahl der Verteilungszyklen (Extraktionszyklen)""",
        mandatory=False,
        section="Partition Parameters",
    )


class Recover(SynthesisStep):
    defs = ObjectTypeDef(
        code="EXPERIMENTAL_STEP.SYNTHESIS_STEP.RECOVER",
        description="""The act of obtaining an entity from a collection of other entities (e.g., collecting the product of a synthesis).//Ein Vorgang, bei dem eine Entität aus einer Sammlung anderer Entitäten erhalten wird (z.B. Gewinnen des Produkts einer Synthese).""",
        generated_code_prefix="EXP.SYN_REC",
    )

    mass_mg = PropertyTypeAssignment(
        code="RECOVER_MASS_MG",
        data_type="REAL",
        property_label="Recovered mass",
        units="mg",
        description="""Mass of the recovered product (yield as mass)//Masse des erhaltenen Produkts (Ausbeute als Masse)""",
        mandatory=False,
        section="Recovery Parameters",
    )

    yield_percent = PropertyTypeAssignment(
        code="RECOVER_YIELD_PERCENT",
        data_type="REAL",
        property_label="Yield",
        units="%",
        description="""Yield of the recovered product relative to the theoretical yield//Ausbeute des erhaltenen Produkts bezogen auf die theoretische Ausbeute""",
        mandatory=False,
        section="Recovery Parameters",
    )

    volume_ml = PropertyTypeAssignment(
        code="RECOVER_VOLUME_ML",
        data_type="REAL",
        property_label="Recovered volume",
        units="mL",
        description="""Volume of the recovered product (e.g., of a dispersion)//Volumen des erhaltenen Produkts (z.B. einer Dispersion)""",
        mandatory=False,
        section="Recovery Parameters",
    )


class Synthesize(SynthesisStep):
    defs = ObjectTypeDef(
        code="EXPERIMENTAL_STEP.SYNTHESIS_STEP.SYNTHESIZE",
        description="""The production of a substance by the union of chemical elements, groups, or simpler compounds or by the degradation of a complex compound. Can be used for a whole synthesis (reaction), with its steps as children.//Die Herstellung einer Substanz durch die Vereinigung chemischer Elemente, Gruppen oder einfacherer Verbindungen oder durch den Abbau einer komplexen Verbindung. Kann für eine ganze Synthese (Reaktion) verwendet werden, mit ihren Schritten als Kindobjekten.""",
        generated_code_prefix="EXP.SYN_SYN",
    )

    target_product = PropertyTypeAssignment(
        code="SYNTHESIZE_TARGET_PRODUCT",
        data_type="VARCHAR",
        property_label="Target product",
        description="""Product that is synthesized//Produkt, das synthetisiert wird""",
        mandatory=False,
        section="Synthesis Parameters",
    )

    estimated_duration_s = PropertyTypeAssignment(
        code="SYNTHESIZE_ESTIMATED_DURATION_S",
        data_type="REAL",
        property_label="Estimated duration",
        units="s",
        description="""Estimated duration of the synthesis (e.g., from a simulation)//Geschätzte Dauer der Synthese (z.B. aus einer Simulation)""",
        mandatory=False,
        section="Synthesis Parameters",
    )


class Purify(SynthesisStep):
    defs = ObjectTypeDef(
        code="EXPERIMENTAL_STEP.SYNTHESIS_STEP.PURIFY",
        description="""The process of eliminating impurities and undesired components.//Ein Prozess, bei dem Verunreinigungen und unerwünschte Komponenten entfernt werden.""",
        generated_code_prefix="EXP.SYN_PUR",
    )

    method = PropertyTypeAssignment(
        code="PURIFY_METHOD",
        data_type="CONTROLLEDVOCABULARY",
        vocabulary_code="PURIFICATION_METHOD",
        property_label="Method",
        description="""Method used for purification//Methode zur Aufreinigung""",
        mandatory=False,
        section="Purification Parameters",
    )

    cycles = PropertyTypeAssignment(
        code="PURIFY_CYCLES",
        data_type="INTEGER",
        property_label="Number of cycles",
        description="""Number of purification cycles//Anzahl der Aufreinigungszyklen""",
        mandatory=False,
        section="Purification Parameters",
    )


class Extract(SynthesisStep):
    defs = ObjectTypeDef(
        code="EXPERIMENTAL_STEP.SYNTHESIS_STEP.EXTRACT",
        description="""The act of pulling out, including the process of obtaining something from a mixture or compound by chemical or physical or mechanical means.//Der Vorgang des Herauslösens, einschließlich des Prozesses, etwas aus einer Mischung oder Verbindung mit chemischen, physikalischen oder mechanischen Mitteln zu gewinnen.""",
        generated_code_prefix="EXP.SYN_EXT",
    )

    method = PropertyTypeAssignment(
        code="EXTRACT_METHOD",
        data_type="CONTROLLEDVOCABULARY",
        vocabulary_code="EXTRACTION_METHOD",
        property_label="Method",
        description="""Method used for extraction//Methode zur Extraktion""",
        mandatory=False,
        section="Extraction Parameters",
    )

    temperature_celsius = PropertyTypeAssignment(
        code="EXTRACT_TEMPERATURE_CELSIUS",
        data_type="REAL",
        property_label="Extraction temperature",
        units="celsius",
        description="""Temperature during the extraction//Temperatur während der Extraktion""",
        mandatory=False,
        section="Extraction Parameters",
    )

    time_s = PropertyTypeAssignment(
        code="EXTRACT_TIME_S",
        data_type="REAL",
        property_label="Extraction time",
        units="s",
        description="""Duration of the extraction (per cycle)//Dauer der Extraktion (pro Zyklus)""",
        mandatory=False,
        section="Extraction Parameters",
    )

    cycles = PropertyTypeAssignment(
        code="EXTRACT_CYCLES",
        data_type="INTEGER",
        property_label="Number of cycles",
        description="""Number of extraction cycles//Anzahl der Extraktionszyklen""",
        mandatory=False,
        section="Extraction Parameters",
    )


class AdjustPhValue(SynthesisStep):
    defs = ObjectTypeDef(
        code="EXPERIMENTAL_STEP.SYNTHESIS_STEP.ADJUST_PH_VALUE",
        description="""Changing the activity of protons (hydrogen ions) in solution by adding substances such as acids or bases that influence the acidity or basicity of the solution.//Ändern der Protonenaktivität (Aktivität von Wasserstoffionen) in Lösung durch Hinzufügen von Substanzen wie Säuren oder Basen, die den sauren oder basischen Charakter der Lösung ändern.""",
        generated_code_prefix="EXP.SYN_PH",
    )

    target = PropertyTypeAssignment(
        code="ADJUST_PH_VALUE_TARGET",
        data_type="REAL",
        property_label="Target pH value",
        description="""pH value that should be reached//pH-Wert, der erreicht werden sollte""",
        mandatory=False,
        section="pH Adjustment Parameters",
    )

    final = PropertyTypeAssignment(
        code="ADJUST_PH_VALUE_FINAL",
        data_type="REAL",
        property_label="Final pH value",
        description="""pH value that was reached//pH-Wert, der erreicht wurde""",
        mandatory=False,
        section="pH Adjustment Parameters",
    )

    tolerance = PropertyTypeAssignment(
        code="ADJUST_PH_VALUE_TOLERANCE",
        data_type="REAL",
        property_label="Tolerance",
        description="""Accepted deviation from the target pH value//Akzeptierte Abweichung vom Ziel-pH-Wert""",
        mandatory=False,
        section="pH Adjustment Parameters",
    )


class Concentrate(SynthesisStep):
    defs = ObjectTypeDef(
        code="EXPERIMENTAL_STEP.SYNTHESIS_STEP.CONCENTRATE",
        description="""A preparative step where the concentration of one component is increased.//Ein präparativer Schritt, bei dem die Konzentration einer Komponente erhöht wird.""",
        generated_code_prefix="EXP.SYN_CON",
    )

    method = PropertyTypeAssignment(
        code="CONCENTRATE_METHOD",
        data_type="CONTROLLEDVOCABULARY",
        vocabulary_code="CONCENTRATION_METHOD",
        property_label="Method",
        description="""Method used for concentrating//Methode zum Anreichern""",
        mandatory=False,
        section="Concentration Parameters",
    )

    final_volume_ml = PropertyTypeAssignment(
        code="CONCENTRATE_FINAL_VOLUME_ML",
        data_type="REAL",
        property_label="Final volume",
        units="mL",
        description="""Volume after concentrating//Volumen nach dem Anreichern""",
        mandatory=False,
        section="Concentration Parameters",
    )

    factor = PropertyTypeAssignment(
        code="CONCENTRATE_FACTOR",
        data_type="REAL",
        property_label="Concentration factor",
        description="""Factor by which the concentration was increased//Faktor, um den die Konzentration erhöht wurde""",
        mandatory=False,
        section="Concentration Parameters",
    )


class Repeat(SynthesisStep):
    defs = ObjectTypeDef(
        code="EXPERIMENTAL_STEP.SYNTHESIS_STEP.REPEAT",
        description="""The process of conducting a previous action again. The repeated steps are linked as children.//Ein Prozess, bei dem eine vorige Aktion erneut ausgeführt wird. Die wiederholten Schritte werden als Kindobjekte verknüpft.""",
        generated_code_prefix="EXP.SYN_REP",
    )

    count = PropertyTypeAssignment(
        code="REPEAT_COUNT",
        data_type="INTEGER",
        property_label="Number of repetitions",
        description="""How often the steps were repeated//Wie oft die Schritte wiederholt wurden""",
        mandatory=False,
        section="Repetition Parameters",
    )


class QuenchChemically(Add):
    defs = ObjectTypeDef(
        code="EXPERIMENTAL_STEP.SYNTHESIS_STEP.ADD.QUENCH_CHEMICALLY",
        description="""An action that results in stopping or significantly slowing down a physical process or a chemical reaction by adding a substance (a subtype of ADD, as in the WCSO).//Eine Aktion, bei der ein physikalischer Prozess oder eine chemische Reaktion durch Zugabe einer Substanz angehalten oder signifikant verlangsamt wird (ein Untertyp von ADD, wie in der WCSO).""",
        generated_code_prefix="EXP.SYN_QCH",
    )


class HeatAndStir(SynthesisStep):
    defs = ObjectTypeDef(
        code="EXPERIMENTAL_STEP.SYNTHESIS_STEP.HEAT_AND_STIR",
        description="""Heating a sample to a target temperature while stirring it, and optionally cooling it down afterwards (MINERVA method heat()). The parameters are stored in the child objects HEAT, STIR and (optionally) COOL.//Heizen einer Probe auf eine Zieltemperatur unter Rühren und optional anschließendes Abkühlen (MINERVA-Methode heat()). Die Parameter werden in den Kindobjekten HEAT, STIR und (optional) COOL gespeichert.""",
        generated_code_prefix="EXP.SYN_HAS",
    )


class InfuseWhileHeating(SynthesisStep):
    defs = ObjectTypeDef(
        code="EXPERIMENTAL_STEP.SYNTHESIS_STEP.INFUSE_WHILE_HEATING",
        description="""Adding one or more chemicals continuously (e.g., with a syringe pump) to a sample that is heated and stirred, and optionally cooling it down afterwards (MINERVA method infuse_while_heating()). The parameters are stored in the child objects HEAT, STIR, ADD (one per chemical) and (optionally) COOL.//Kontinuierliche Zugabe einer oder mehrerer Chemikalien (z.B. mit einer Spritzenpumpe) zu einer Probe, die geheizt und gerührt wird, und optional anschließendes Abkühlen (MINERVA-Methode infuse_while_heating()). Die Parameter werden in den Kindobjekten HEAT, STIR, ADD (eines pro Chemikalie) und (optional) COOL gespeichert.""",
        generated_code_prefix="EXP.SYN_IWH",
    )


class RemoveSupernatantAndRedisperse(SynthesisStep):
    defs = ObjectTypeDef(
        code="EXPERIMENTAL_STEP.SYNTHESIS_STEP.REMOVE_SUPERNATANT_AND_REDISPERSE",
        description="""Removing the supernatant (e.g., after centrifugation) and redispersing the residue in a liquid, usually with sonication (MINERVA method remove_supernatant_and_redisperse()). The parameters are stored in the child objects REMOVE, ADD and SONICATE.//Entfernen des Überstands (z.B. nach dem Zentrifugieren) und Redispergieren des Rückstands in einer Flüssigkeit, meist mit Ultraschall (MINERVA-Methode remove_supernatant_and_redisperse()). Die Parameter werden in den Kindobjekten REMOVE, ADD und SONICATE gespeichert.""",
        generated_code_prefix="EXP.SYN_RSR",
    )


class TransferContentToContainer(SynthesisStep):
    defs = ObjectTypeDef(
        code="EXPERIMENTAL_STEP.SYNTHESIS_STEP.TRANSFER_CONTENT_TO_CONTAINER",
        description="""Transferring the content (or a part of it) of a container to one or more other containers (MINERVA method transfer_content_to_container()). The parameters are stored in the child objects REMOVE (from the source container) and ADD (one per target container).//Überführen des Inhalts (oder eines Teils davon) eines Behälters in einen oder mehrere andere Behälter (MINERVA-Methode transfer_content_to_container()). Die Parameter werden in den Kindobjekten REMOVE (aus dem Ausgangsbehälter) und ADD (eines pro Zielbehälter) gespeichert.""",
        generated_code_prefix="EXP.SYN_TRA",
    )


class LaboratoryConditions(EnvironmentalConditions):
    defs = ObjectTypeDef(
        code="ENVIRONMENTAL_CONDITIONS.LABORATORY_CONDITIONS",
        description="""Ambient conditions in a laboratory (air temperature, relative humidity and air pressure), e.g., on the day of a synthesis. Linked as parent to the synthesis steps.//Umgebungsbedingungen in einem Labor (Lufttemperatur, relative Luftfeuchtigkeit und Luftdruck), z.B. am Tag einer Synthese. Wird als Elternobjekt mit den Syntheseschritten verknüpft.""",
        generated_code_prefix="ENV_COND.LAB",
    )

    air_pressure_hpa = PropertyTypeAssignment(
        code="AIR_PRESSURE_HPA",
        data_type="REAL",
        property_label="Air pressure",
        units="hPa",
        description="""Ambient air pressure//Umgebungsluftdruck""",
        mandatory=False,
        section="Air Conditions",
    )
