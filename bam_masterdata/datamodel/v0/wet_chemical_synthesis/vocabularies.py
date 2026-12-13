from bam_masterdata.metadata.definitions import VocabularyTerm, VocabularyTypeDef
from bam_masterdata.metadata.entities import VocabularyType


class SynthesisStepExecutionMode(VocabularyType):
    defs = VocabularyTypeDef(
        code="SYNTHESIS_STEP_EXECUTION_MODE",
        description="""How a synthesis step was carried out//Wie ein Syntheseschritt ausgeführt wurde""",
    )

    automated = VocabularyTerm(
        code="AUTOMATED",
        label="Automated",
        description="""Carried out by an automated synthesis platform (e.g., MINERVA)//Von einer automatisierten Syntheseplattform ausgeführt (z.B. MINERVA)""",
    )

    manual = VocabularyTerm(
        code="MANUAL",
        label="Manual",
        description="""Carried out manually//Manuell ausgeführt""",
    )

    simulated = VocabularyTerm(
        code="SIMULATED",
        label="Simulated",
        description="""Only simulated (planned step, e.g., from a dry run of a synthesis script)//Nur simuliert (geplanter Schritt, z.B. aus einem Testlauf eines Syntheseskripts)""",
    )


class SynthesisStepStatus(VocabularyType):
    defs = VocabularyTypeDef(
        code="SYNTHESIS_STEP_STATUS",
        description="""Status of a synthesis step (the same terms as ACTIVITY_STATUS in v1)//Status eines Syntheseschritts (die gleichen Begriffe wie ACTIVITY_STATUS in v1)""",
    )

    planned = VocabularyTerm(
        code="PLANNED",
        label="Planned",
        description="""The step is defined but has not started yet//Der Schritt ist definiert, wurde aber noch nicht begonnen""",
    )

    in_progress = VocabularyTerm(
        code="IN_PROGRESS",
        label="In progress",
        description="""The step is currently being carried out//Der Schritt wird gerade ausgeführt""",
    )

    completed = VocabularyTerm(
        code="COMPLETED",
        label="Completed",
        description="""The step finished as intended//Der Schritt wurde wie vorgesehen abgeschlossen""",
    )

    failed = VocabularyTerm(
        code="FAILED",
        label="Failed",
        description="""The step ended before completion because of an error or problem//Der Schritt wurde wegen eines Fehlers oder Problems vorzeitig beendet""",
    )

    cancelled = VocabularyTerm(
        code="CANCELLED",
        label="Cancelled",
        description="""The step was deliberately stopped before completion//Der Schritt wurde absichtlich vor dem Abschluss beendet""",
    )


class SynthesisStepAtmosphere(VocabularyType):
    defs = VocabularyTypeDef(
        code="SYNTHESIS_STEP_ATMOSPHERE",
        description="""Atmosphere under which a synthesis step was carried out//Atmosphäre, unter der ein Syntheseschritt ausgeführt wurde""",
    )

    air = VocabularyTerm(
        code="AIR",
        label="Air",
        description="""Ambient air//Umgebungsluft""",
    )

    nitrogen = VocabularyTerm(
        code="NITROGEN",
        label="Nitrogen",
        description="""Nitrogen atmosphere//Stickstoffatmosphäre""",
    )

    argon = VocabularyTerm(
        code="ARGON",
        label="Argon",
        description="""Argon atmosphere//Argonatmosphäre""",
    )

    vacuum = VocabularyTerm(
        code="VACUUM",
        label="Vacuum",
        description="""Reduced pressure or vacuum//Reduzierter Druck oder Vakuum""",
    )

    other = VocabularyTerm(
        code="OTHER",
        label="Other",
        description="""Other (please describe in the notes)//Andere (bitte in den Notizen beschreiben)""",
    )


class AdditionMode(VocabularyType):
    defs = VocabularyTypeDef(
        code="ADDITION_MODE",
        description="""How a chemical was added//Wie eine Chemikalie zugegeben wurde""",
    )

    all_at_once = VocabularyTerm(
        code="ALL_AT_ONCE",
        label="All at once",
        description="""The whole amount was added at once//Die gesamte Menge wurde auf einmal zugegeben""",
    )

    portionwise = VocabularyTerm(
        code="PORTIONWISE",
        label="Portionwise",
        description="""The amount was added in several portions//Die Menge wurde in mehreren Portionen zugegeben""",
    )

    dropwise = VocabularyTerm(
        code="DROPWISE",
        label="Dropwise",
        description="""The amount was added drop by drop//Die Menge wurde tropfenweise zugegeben""",
    )

    continuous_infusion = VocabularyTerm(
        code="CONTINUOUS_INFUSION",
        label="Continuous infusion",
        description="""The amount was added continuously at a defined rate (e.g., with a syringe pump)//Die Menge wurde kontinuierlich mit einer definierten Rate zugegeben (z.B. mit einer Spritzenpumpe)""",
    )

    other = VocabularyTerm(
        code="OTHER",
        label="Other",
        description="""Other (please describe in the notes)//Andere (bitte in den Notizen beschreiben)""",
    )


class RemovedPhase(VocabularyType):
    defs = VocabularyTypeDef(
        code="REMOVED_PHASE",
        description="""Part of a mixture that was removed//Teil einer Mischung, der entfernt wurde""",
    )

    supernatant = VocabularyTerm(
        code="SUPERNATANT",
        label="Supernatant",
        description="""The liquid above a sediment (e.g., after centrifugation)//Die Flüssigkeit über einem Sediment (z.B. nach dem Zentrifugieren)""",
    )

    sediment = VocabularyTerm(
        code="SEDIMENT",
        label="Sediment",
        description="""The solid or dense phase that has settled//Die abgesetzte feste oder dichte Phase""",
    )

    organic_phase = VocabularyTerm(
        code="ORGANIC_PHASE",
        label="Organic phase",
        description="""The organic phase of a two-phase mixture//Die organische Phase einer Zweiphasenmischung""",
    )

    aqueous_phase = VocabularyTerm(
        code="AQUEOUS_PHASE",
        label="Aqueous phase",
        description="""The aqueous phase of a two-phase mixture//Die wässrige Phase einer Zweiphasenmischung""",
    )

    part = VocabularyTerm(
        code="PART",
        label="Part of the content",
        description="""Part of the content of the container//Teil des Inhalts des Behälters""",
    )

    entire_content = VocabularyTerm(
        code="ENTIRE_CONTENT",
        label="Entire content",
        description="""The entire content of the container//Der gesamte Inhalt des Behälters""",
    )

    other = VocabularyTerm(
        code="OTHER",
        label="Other",
        description="""Other (please describe in the notes)//Andere (bitte in den Notizen beschreiben)""",
    )


class SonicationMode(VocabularyType):
    defs = VocabularyTypeDef(
        code="SONICATION_MODE",
        description="""Type of sonication//Art der Ultraschallbehandlung""",
    )

    probe = VocabularyTerm(
        code="PROBE",
        label="Probe (sonotrode)",
        description="""Sonication with a probe (sonotrode) immersed in the sample//Ultraschallbehandlung mit einer in die Probe eingetauchten Sonotrode""",
    )

    bath = VocabularyTerm(
        code="BATH",
        label="Ultrasonic bath",
        description="""Sonication in an ultrasonic bath//Ultraschallbehandlung in einem Ultraschallbad""",
    )

    cup_horn = VocabularyTerm(
        code="CUP_HORN",
        label="Cup horn",
        description="""Indirect sonication in a cup horn//Indirekte Ultraschallbehandlung in einem Becherresonator""",
    )

    other = VocabularyTerm(
        code="OTHER",
        label="Other",
        description="""Other (please describe in the notes)//Andere (bitte in den Notizen beschreiben)""",
    )


class DegassingMethod(VocabularyType):
    defs = VocabularyTypeDef(
        code="DEGASSING_METHOD",
        description="""Method used for removing dissolved gases//Methode zum Entfernen gelöster Gase""",
    )

    inert_gas_purging = VocabularyTerm(
        code="INERT_GAS_PURGING",
        label="Purging with inert gas",
        description="""Bubbling an inert gas through the liquid//Durchleiten eines Inertgases durch die Flüssigkeit""",
    )

    vacuum = VocabularyTerm(
        code="VACUUM",
        label="Vacuum",
        description="""Applying reduced pressure//Anlegen von reduziertem Druck""",
    )

    freeze_pump_thaw = VocabularyTerm(
        code="FREEZE_PUMP_THAW",
        label="Freeze-pump-thaw",
        description="""Cycles of freezing, evacuating and thawing//Zyklen aus Einfrieren, Evakuieren und Auftauen""",
    )

    sonication = VocabularyTerm(
        code="SONICATION",
        label="Sonication",
        description="""Degassing by sonication//Entgasen mit Ultraschall""",
    )

    other = VocabularyTerm(
        code="OTHER",
        label="Other",
        description="""Other (please describe in the notes)//Andere (bitte in den Notizen beschreiben)""",
    )


class PurgeGas(VocabularyType):
    defs = VocabularyTypeDef(
        code="PURGE_GAS",
        description="""Gas used for purging//Zum Spülen verwendetes Gas""",
    )

    nitrogen = VocabularyTerm(
        code="NITROGEN",
        label="Nitrogen",
        description="""Nitrogen//Stickstoff""",
    )

    argon = VocabularyTerm(
        code="ARGON",
        label="Argon",
        description="""Argon//Argon""",
    )

    helium = VocabularyTerm(
        code="HELIUM",
        label="Helium",
        description="""Helium//Helium""",
    )

    other = VocabularyTerm(
        code="OTHER",
        label="Other",
        description="""Other (please describe in the notes)//Andere (bitte in den Notizen beschreiben)""",
    )


class PrecipitationMethod(VocabularyType):
    defs = VocabularyTypeDef(
        code="PRECIPITATION_METHOD",
        description="""How a precipitation was induced//Wie eine Fällung ausgelöst wurde""",
    )

    antisolvent_addition = VocabularyTerm(
        code="ANTISOLVENT_ADDITION",
        label="Addition of an antisolvent",
        description="""Adding a solvent in which the product is poorly soluble//Zugabe eines Lösungsmittels, in dem das Produkt schlecht löslich ist""",
    )

    cooling = VocabularyTerm(
        code="COOLING",
        label="Cooling",
        description="""Lowering the temperature//Absenken der Temperatur""",
    )

    ph_change = VocabularyTerm(
        code="PH_CHANGE",
        label="Change of the pH value",
        description="""Adding an acid or a base//Zugabe einer Säure oder Base""",
    )

    salting_out = VocabularyTerm(
        code="SALTING_OUT",
        label="Salting out",
        description="""Adding a salt//Zugabe eines Salzes""",
    )

    chemical_reaction = VocabularyTerm(
        code="CHEMICAL_REACTION",
        label="Chemical reaction",
        description="""Formation of an insoluble product by a chemical reaction//Bildung eines unlöslichen Produkts durch eine chemische Reaktion""",
    )

    other = VocabularyTerm(
        code="OTHER",
        label="Other",
        description="""Other (please describe in the notes)//Andere (bitte in den Notizen beschreiben)""",
    )


class WashingMethod(VocabularyType):
    defs = VocabularyTypeDef(
        code="WASHING_METHOD",
        description="""Method used for washing//Methode zum Waschen""",
    )

    centrifugation_redispersion = VocabularyTerm(
        code="CENTRIFUGATION_REDISPERSION",
        label="Centrifugation and redispersion",
        description="""Cycles of centrifugation, removal of the supernatant and redispersion//Zyklen aus Zentrifugation, Entfernen des Überstands und Redispergierung""",
    )

    filtration = VocabularyTerm(
        code="FILTRATION",
        label="Filtration",
        description="""Washing on a filter//Waschen auf einem Filter""",
    )

    decantation = VocabularyTerm(
        code="DECANTATION",
        label="Decantation",
        description="""Settling and decanting the liquid//Absetzen lassen und Abgießen der Flüssigkeit""",
    )

    dialysis = VocabularyTerm(
        code="DIALYSIS",
        label="Dialysis",
        description="""Dialysis against a washing solution//Dialyse gegen eine Waschlösung""",
    )

    magnetic_separation = VocabularyTerm(
        code="MAGNETIC_SEPARATION",
        label="Magnetic separation",
        description="""Separation with a magnet and exchange of the liquid//Abtrennung mit einem Magneten und Austausch der Flüssigkeit""",
    )

    other = VocabularyTerm(
        code="OTHER",
        label="Other",
        description="""Other (please describe in the notes)//Andere (bitte in den Notizen beschreiben)""",
    )


class CoolingMethod(VocabularyType):
    defs = VocabularyTypeDef(
        code="COOLING_METHOD",
        description="""Method used for cooling//Methode zum Abkühlen""",
    )

    ambient = VocabularyTerm(
        code="AMBIENT",
        label="Passive (ambient)",
        description="""Cooling down passively at ambient conditions//Passives Abkühlen unter Umgebungsbedingungen""",
    )

    fan = VocabularyTerm(
        code="FAN",
        label="Fan",
        description="""Cooling with a fan//Kühlen mit einem Lüfter""",
    )

    ice_bath = VocabularyTerm(
        code="ICE_BATH",
        label="Ice bath",
        description="""Cooling in an ice bath//Kühlen in einem Eisbad""",
    )

    cooling_bath = VocabularyTerm(
        code="COOLING_BATH",
        label="Cooling bath or cryostat",
        description="""Cooling with a cooling bath or a cryostat//Kühlen mit einem Kühlbad oder einem Kryostaten""",
    )

    other = VocabularyTerm(
        code="OTHER",
        label="Other",
        description="""Other (please describe in the notes)//Andere (bitte in den Notizen beschreiben)""",
    )


class QuenchingMethod(VocabularyType):
    defs = VocabularyTypeDef(
        code="QUENCHING_METHOD",
        description="""Method used for stopping a process or reaction//Methode zum Stoppen eines Prozesses oder einer Reaktion""",
    )

    rapid_cooling = VocabularyTerm(
        code="RAPID_COOLING",
        label="Rapid cooling",
        description="""Rapidly lowering the temperature//Schnelles Absenken der Temperatur""",
    )

    dilution = VocabularyTerm(
        code="DILUTION",
        label="Dilution",
        description="""Diluting the reaction mixture//Verdünnen der Reaktionsmischung""",
    )

    quenching_agent = VocabularyTerm(
        code="QUENCHING_AGENT",
        label="Addition of a quenching agent",
        description="""Adding a substance that stops the reaction//Zugabe einer Substanz, die die Reaktion stoppt""",
    )

    other = VocabularyTerm(
        code="OTHER",
        label="Other",
        description="""Other (please describe in the notes)//Andere (bitte in den Notizen beschreiben)""",
    )


class TemperatureSensorPosition(VocabularyType):
    defs = VocabularyTypeDef(
        code="TEMPERATURE_SENSOR_POSITION",
        description="""Position of the temperature sensor used for controlling the temperature//Position des für die Temperaturregelung verwendeten Temperatursensors""",
    )

    external_sample = VocabularyTerm(
        code="EXTERNAL_SAMPLE",
        label="External (in the sample)",
        description="""An external sensor immersed in the sample//Ein externer Sensor in der Probe""",
    )

    external_heating_medium = VocabularyTerm(
        code="EXTERNAL_HEATING_MEDIUM",
        label="External (in the heating medium)",
        description="""An external sensor immersed in the heating bath or heating block//Ein externer Sensor im Heizbad oder im Heizblock""",
    )

    internal = VocabularyTerm(
        code="INTERNAL",
        label="Internal (in the device)",
        description="""The internal sensor of the heating device (e.g., in the heating plate)//Der interne Sensor des Heizgeräts (z.B. in der Heizplatte)""",
    )


class StirringMethod(VocabularyType):
    defs = VocabularyTypeDef(
        code="STIRRING_METHOD",
        description="""Method used for stirring//Methode zum Rühren""",
    )

    magnetic_stir_bar = VocabularyTerm(
        code="MAGNETIC_STIR_BAR",
        label="Magnetic stir bar",
        description="""Stirring with a magnetic stir bar//Rühren mit einem Magnetrührstab""",
    )

    overhead_stirrer = VocabularyTerm(
        code="OVERHEAD_STIRRER",
        label="Overhead stirrer",
        description="""Stirring with an overhead stirrer//Rühren mit einem Rührwerk""",
    )

    shaker = VocabularyTerm(
        code="SHAKER",
        label="Shaker",
        description="""Agitation on a shaker//Bewegen auf einem Schüttler""",
    )

    other = VocabularyTerm(
        code="OTHER",
        label="Other",
        description="""Other (please describe in the notes)//Andere (bitte in den Notizen beschreiben)""",
    )


class MixingMethod(VocabularyType):
    defs = VocabularyTypeDef(
        code="MIXING_METHOD",
        description="""Method used for mixing//Methode zum Mischen""",
    )

    stirring = VocabularyTerm(
        code="STIRRING",
        label="Stirring",
        description="""Mixing by stirring//Mischen durch Rühren""",
    )

    shaking = VocabularyTerm(
        code="SHAKING",
        label="Shaking",
        description="""Mixing by shaking//Mischen durch Schütteln""",
    )

    vortexing = VocabularyTerm(
        code="VORTEXING",
        label="Vortexing",
        description="""Mixing with a vortex mixer//Mischen mit einem Vortexmischer""",
    )

    inversion = VocabularyTerm(
        code="INVERSION",
        label="Inverting the container",
        description="""Mixing by repeatedly inverting the container//Mischen durch wiederholtes Umschwenken des Behälters""",
    )

    sonication = VocabularyTerm(
        code="SONICATION",
        label="Sonication",
        description="""Mixing by sonication//Mischen mit Ultraschall""",
    )

    other = VocabularyTerm(
        code="OTHER",
        label="Other",
        description="""Other (please describe in the notes)//Andere (bitte in den Notizen beschreiben)""",
    )


class DryingMethod(VocabularyType):
    defs = VocabularyTypeDef(
        code="DRYING_METHOD",
        description="""Method used for drying//Methode zum Trocknen""",
    )

    oven = VocabularyTerm(
        code="OVEN",
        label="Oven",
        description="""Drying in an oven//Trocknen in einem Ofen""",
    )

    vacuum = VocabularyTerm(
        code="VACUUM",
        label="Vacuum",
        description="""Drying under reduced pressure (e.g., in a vacuum oven or desiccator)//Trocknen unter reduziertem Druck (z.B. im Vakuumofen oder Exsikkator)""",
    )

    freeze_drying = VocabularyTerm(
        code="FREEZE_DRYING",
        label="Freeze-drying",
        description="""Freeze-drying (lyophilization)//Gefriertrocknung (Lyophilisierung)""",
    )

    air = VocabularyTerm(
        code="AIR",
        label="Air drying",
        description="""Drying at ambient conditions//Trocknen unter Umgebungsbedingungen""",
    )

    gas_stream = VocabularyTerm(
        code="GAS_STREAM",
        label="Gas stream",
        description="""Drying in a stream of gas (e.g., nitrogen)//Trocknen in einem Gasstrom (z.B. Stickstoff)""",
    )

    rotary_evaporation = VocabularyTerm(
        code="ROTARY_EVAPORATION",
        label="Rotary evaporation",
        description="""Removing the solvent with a rotary evaporator//Entfernen des Lösungsmittels mit einem Rotationsverdampfer""",
    )

    other = VocabularyTerm(
        code="OTHER",
        label="Other",
        description="""Other (please describe in the notes)//Andere (bitte in den Notizen beschreiben)""",
    )


class FiltrationMethod(VocabularyType):
    defs = VocabularyTypeDef(
        code="FILTRATION_METHOD",
        description="""Method used for filtering//Methode zum Filtern""",
    )

    gravity = VocabularyTerm(
        code="GRAVITY",
        label="Gravity filtration",
        description="""Filtration driven by gravity//Filtration durch Schwerkraft""",
    )

    vacuum = VocabularyTerm(
        code="VACUUM",
        label="Vacuum filtration",
        description="""Filtration with suction//Filtration mit Unterdruck""",
    )

    pressure = VocabularyTerm(
        code="PRESSURE",
        label="Pressure filtration",
        description="""Filtration with overpressure//Filtration mit Überdruck""",
    )

    syringe_filter = VocabularyTerm(
        code="SYRINGE_FILTER",
        label="Syringe filter",
        description="""Filtration through a syringe filter//Filtration durch einen Spritzenfilter""",
    )

    centrifugal_filter = VocabularyTerm(
        code="CENTRIFUGAL_FILTER",
        label="Centrifugal filter",
        description="""Filtration in a centrifugal filter unit//Filtration in einer Zentrifugalfiltereinheit""",
    )

    dialysis = VocabularyTerm(
        code="DIALYSIS",
        label="Dialysis",
        description="""Separation through a dialysis membrane (see also the object type DIALYZE)//Trennung durch eine Dialysemembran (siehe auch den Objekttyp DIALYZE)""",
    )

    other = VocabularyTerm(
        code="OTHER",
        label="Other",
        description="""Other (please describe in the notes)//Andere (bitte in den Notizen beschreiben)""",
    )


class DissolvingMethod(VocabularyType):
    defs = VocabularyTypeDef(
        code="DISSOLVING_METHOD",
        description="""Method used for dissolving or dispersing//Methode zum Auflösen oder Dispergieren""",
    )

    stirring = VocabularyTerm(
        code="STIRRING",
        label="Stirring",
        description="""Dissolving by stirring//Auflösen durch Rühren""",
    )

    sonication = VocabularyTerm(
        code="SONICATION",
        label="Sonication",
        description="""Dissolving or dispersing with ultrasound//Auflösen oder Dispergieren mit Ultraschall""",
    )

    shaking = VocabularyTerm(
        code="SHAKING",
        label="Shaking",
        description="""Dissolving by shaking//Auflösen durch Schütteln""",
    )

    heating = VocabularyTerm(
        code="HEATING",
        label="Heating",
        description="""Dissolving at elevated temperature//Auflösen bei erhöhter Temperatur""",
    )

    other = VocabularyTerm(
        code="OTHER",
        label="Other",
        description="""Other (please describe in the notes)//Andere (bitte in den Notizen beschreiben)""",
    )


class PartitionPhase(VocabularyType):
    defs = VocabularyTypeDef(
        code="PARTITION_PHASE",
        description="""Phase of a two-phase mixture//Phase einer Zweiphasenmischung""",
    )

    organic_phase = VocabularyTerm(
        code="ORGANIC_PHASE",
        label="Organic phase",
        description="""The organic phase//Die organische Phase""",
    )

    aqueous_phase = VocabularyTerm(
        code="AQUEOUS_PHASE",
        label="Aqueous phase",
        description="""The aqueous phase//Die wässrige Phase""",
    )

    other = VocabularyTerm(
        code="OTHER",
        label="Other",
        description="""Other (please describe in the notes)//Andere (bitte in den Notizen beschreiben)""",
    )


class PurificationMethod(VocabularyType):
    defs = VocabularyTypeDef(
        code="PURIFICATION_METHOD",
        description="""Method used for purification//Methode zur Aufreinigung""",
    )

    washing = VocabularyTerm(
        code="WASHING",
        label="Washing",
        description="""Purification by washing//Aufreinigung durch Waschen""",
    )

    dialysis = VocabularyTerm(
        code="DIALYSIS",
        label="Dialysis",
        description="""Purification by dialysis//Aufreinigung durch Dialyse""",
    )

    chromatography = VocabularyTerm(
        code="CHROMATOGRAPHY",
        label="Chromatography",
        description="""Purification by chromatography//Aufreinigung durch Chromatographie""",
    )

    recrystallization = VocabularyTerm(
        code="RECRYSTALLIZATION",
        label="Recrystallization",
        description="""Purification by recrystallization//Aufreinigung durch Umkristallisation""",
    )

    filtration = VocabularyTerm(
        code="FILTRATION",
        label="Filtration",
        description="""Purification by filtration//Aufreinigung durch Filtration""",
    )

    extraction = VocabularyTerm(
        code="EXTRACTION",
        label="Extraction",
        description="""Purification by extraction//Aufreinigung durch Extraktion""",
    )

    distillation = VocabularyTerm(
        code="DISTILLATION",
        label="Distillation",
        description="""Purification by distillation//Aufreinigung durch Destillation""",
    )

    other = VocabularyTerm(
        code="OTHER",
        label="Other",
        description="""Other (please describe in the notes)//Andere (bitte in den Notizen beschreiben)""",
    )


class ExtractionMethod(VocabularyType):
    defs = VocabularyTypeDef(
        code="EXTRACTION_METHOD",
        description="""Method used for extraction//Methode zur Extraktion""",
    )

    liquid_liquid = VocabularyTerm(
        code="LIQUID_LIQUID",
        label="Liquid-liquid extraction",
        description="""Extraction between two immiscible liquids//Extraktion zwischen zwei nicht mischbaren Flüssigkeiten""",
    )

    solid_liquid = VocabularyTerm(
        code="SOLID_LIQUID",
        label="Solid-liquid extraction",
        description="""Extraction of a component from a solid with a liquid (e.g., removal of a template)//Extraktion einer Komponente aus einem Feststoff mit einer Flüssigkeit (z.B. Entfernen eines Templats)""",
    )

    ion_exchange = VocabularyTerm(
        code="ION_EXCHANGE",
        label="Ion exchange",
        description="""Extraction by ion exchange (e.g., removal of CTAB with ammonium nitrate)//Extraktion durch Ionenaustausch (z.B. Entfernen von CTAB mit Ammoniumnitrat)""",
    )

    soxhlet = VocabularyTerm(
        code="SOXHLET",
        label="Soxhlet extraction",
        description="""Continuous extraction in a Soxhlet extractor//Kontinuierliche Extraktion in einem Soxhlet-Extraktor""",
    )

    other = VocabularyTerm(
        code="OTHER",
        label="Other",
        description="""Other (please describe in the notes)//Andere (bitte in den Notizen beschreiben)""",
    )


class ConcentrationMethod(VocabularyType):
    defs = VocabularyTypeDef(
        code="CONCENTRATION_METHOD",
        description="""Method used for concentrating//Methode zum Anreichern""",
    )

    evaporation = VocabularyTerm(
        code="EVAPORATION",
        label="Evaporation",
        description="""Evaporating part of the solvent//Verdampfen eines Teils des Lösungsmittels""",
    )

    rotary_evaporation = VocabularyTerm(
        code="ROTARY_EVAPORATION",
        label="Rotary evaporation",
        description="""Evaporating part of the solvent with a rotary evaporator//Verdampfen eines Teils des Lösungsmittels mit einem Rotationsverdampfer""",
    )

    centrifugation_redispersion = VocabularyTerm(
        code="CENTRIFUGATION_REDISPERSION",
        label="Centrifugation and redispersion",
        description="""Centrifugation and redispersion in a smaller volume//Zentrifugation und Redispergierung in einem kleineren Volumen""",
    )

    ultrafiltration = VocabularyTerm(
        code="ULTRAFILTRATION",
        label="Ultrafiltration",
        description="""Concentrating with an ultrafiltration membrane//Anreichern mit einer Ultrafiltrationsmembran""",
    )

    other = VocabularyTerm(
        code="OTHER",
        label="Other",
        description="""Other (please describe in the notes)//Andere (bitte in den Notizen beschreiben)""",
    )
