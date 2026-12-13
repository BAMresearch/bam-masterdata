# Generated from OpenBIS_Datatypes/source_definitions.py with generate.py (in the MINERVA repository).

from bam_masterdata.metadata.definitions import VocabularyTerm, VocabularyTypeDef
from bam_masterdata.metadata.entities import VocabularyType


class SynthesisStepExecutionMode(VocabularyType):
    defs = VocabularyTypeDef(
        code="SYNTHESIS_STEP_EXECUTION_MODE",
        description="How a synthesis step was carried out",
        description_de="Wie ein Syntheseschritt ausgeführt wurde",
        prev_versions=["SYNTHESIS_STEP_EXECUTION_MODE:v0"],
    )

    automated = VocabularyTerm(
        code="AUTOMATED",
        label="Automated",
        label_de="Automatisiert",
        description="Carried out by an automated synthesis platform (e.g., MINERVA)",
        description_de="Von einer automatisierten Syntheseplattform ausgeführt (z.B. MINERVA)",
    )

    manual = VocabularyTerm(
        code="MANUAL",
        label="Manual",
        label_de="Manuell",
        description="Carried out manually",
        description_de="Manuell ausgeführt",
    )

    simulated = VocabularyTerm(
        code="SIMULATED",
        label="Simulated",
        label_de="Simuliert",
        description="Only simulated (planned step, e.g., from a dry run of a synthesis script)",
        description_de="Nur simuliert (geplanter Schritt, z.B. aus einem Testlauf eines Syntheseskripts)",
    )


class SynthesisStepAtmosphere(VocabularyType):
    defs = VocabularyTypeDef(
        code="SYNTHESIS_STEP_ATMOSPHERE",
        description="Atmosphere under which a synthesis step was carried out",
        description_de="Atmosphäre, unter der ein Syntheseschritt ausgeführt wurde",
        prev_versions=["SYNTHESIS_STEP_ATMOSPHERE:v0"],
    )

    air = VocabularyTerm(
        code="AIR",
        label="Air",
        label_de="Luft",
        description="Ambient air",
        description_de="Umgebungsluft",
    )

    nitrogen = VocabularyTerm(
        code="NITROGEN",
        label="Nitrogen",
        label_de="Stickstoff",
        description="Nitrogen atmosphere",
        description_de="Stickstoffatmosphäre",
    )

    argon = VocabularyTerm(
        code="ARGON",
        label="Argon",
        label_de="Argon",
        description="Argon atmosphere",
        description_de="Argonatmosphäre",
    )

    vacuum = VocabularyTerm(
        code="VACUUM",
        label="Vacuum",
        label_de="Vakuum",
        description="Reduced pressure or vacuum",
        description_de="Reduzierter Druck oder Vakuum",
    )

    other = VocabularyTerm(
        code="OTHER",
        label="Other",
        label_de="Andere",
        description="Other (please describe in the notes)",
        description_de="Andere (bitte in den Notizen beschreiben)",
    )


class AdditionMode(VocabularyType):
    defs = VocabularyTypeDef(
        code="ADDITION_MODE",
        description="How a chemical was added",
        description_de="Wie eine Chemikalie zugegeben wurde",
        prev_versions=["ADDITION_MODE:v0"],
    )

    all_at_once = VocabularyTerm(
        code="ALL_AT_ONCE",
        label="All at once",
        label_de="Auf einmal",
        description="The whole amount was added at once",
        description_de="Die gesamte Menge wurde auf einmal zugegeben",
    )

    portionwise = VocabularyTerm(
        code="PORTIONWISE",
        label="Portionwise",
        label_de="Portionsweise",
        description="The amount was added in several portions",
        description_de="Die Menge wurde in mehreren Portionen zugegeben",
    )

    dropwise = VocabularyTerm(
        code="DROPWISE",
        label="Dropwise",
        label_de="Tropfenweise",
        description="The amount was added drop by drop",
        description_de="Die Menge wurde tropfenweise zugegeben",
    )

    continuous_infusion = VocabularyTerm(
        code="CONTINUOUS_INFUSION",
        label="Continuous infusion",
        label_de="Kontinuierliche Zugabe",
        description="The amount was added continuously at a defined rate (e.g., with a syringe pump)",
        description_de="Die Menge wurde kontinuierlich mit einer definierten Rate zugegeben (z.B. mit einer Spritzenpumpe)",
    )

    other = VocabularyTerm(
        code="OTHER",
        label="Other",
        label_de="Andere",
        description="Other (please describe in the notes)",
        description_de="Andere (bitte in den Notizen beschreiben)",
    )


class RemovedPhase(VocabularyType):
    defs = VocabularyTypeDef(
        code="REMOVED_PHASE",
        description="Part of a mixture that was removed",
        description_de="Teil einer Mischung, der entfernt wurde",
        prev_versions=["REMOVED_PHASE:v0"],
    )

    supernatant = VocabularyTerm(
        code="SUPERNATANT",
        label="Supernatant",
        label_de="Überstand",
        description="The liquid above a sediment (e.g., after centrifugation)",
        description_de="Die Flüssigkeit über einem Sediment (z.B. nach dem Zentrifugieren)",
    )

    sediment = VocabularyTerm(
        code="SEDIMENT",
        label="Sediment",
        label_de="Sediment",
        description="The solid or dense phase that has settled",
        description_de="Die abgesetzte feste oder dichte Phase",
    )

    organic_phase = VocabularyTerm(
        code="ORGANIC_PHASE",
        label="Organic phase",
        label_de="Organische Phase",
        description="The organic phase of a two-phase mixture",
        description_de="Die organische Phase einer Zweiphasenmischung",
    )

    aqueous_phase = VocabularyTerm(
        code="AQUEOUS_PHASE",
        label="Aqueous phase",
        label_de="Wässrige Phase",
        description="The aqueous phase of a two-phase mixture",
        description_de="Die wässrige Phase einer Zweiphasenmischung",
    )

    part = VocabularyTerm(
        code="PART",
        label="Part of the content",
        label_de="Teil des Inhalts",
        description="Part of the content of the container",
        description_de="Teil des Inhalts des Behälters",
    )

    entire_content = VocabularyTerm(
        code="ENTIRE_CONTENT",
        label="Entire content",
        label_de="Gesamter Inhalt",
        description="The entire content of the container",
        description_de="Der gesamte Inhalt des Behälters",
    )

    other = VocabularyTerm(
        code="OTHER",
        label="Other",
        label_de="Andere",
        description="Other (please describe in the notes)",
        description_de="Andere (bitte in den Notizen beschreiben)",
    )


class SonicationMode(VocabularyType):
    defs = VocabularyTypeDef(
        code="SONICATION_MODE",
        description="Type of sonication",
        description_de="Art der Ultraschallbehandlung",
        prev_versions=["SONICATION_MODE:v0"],
    )

    probe = VocabularyTerm(
        code="PROBE",
        label="Probe (sonotrode)",
        label_de="Sonotrode",
        description="Sonication with a probe (sonotrode) immersed in the sample",
        description_de="Ultraschallbehandlung mit einer in die Probe eingetauchten Sonotrode",
    )

    bath = VocabularyTerm(
        code="BATH",
        label="Ultrasonic bath",
        label_de="Ultraschallbad",
        description="Sonication in an ultrasonic bath",
        description_de="Ultraschallbehandlung in einem Ultraschallbad",
    )

    cup_horn = VocabularyTerm(
        code="CUP_HORN",
        label="Cup horn",
        label_de="Becherresonator",
        description="Indirect sonication in a cup horn",
        description_de="Indirekte Ultraschallbehandlung in einem Becherresonator",
    )

    other = VocabularyTerm(
        code="OTHER",
        label="Other",
        label_de="Andere",
        description="Other (please describe in the notes)",
        description_de="Andere (bitte in den Notizen beschreiben)",
    )


class DegassingMethod(VocabularyType):
    defs = VocabularyTypeDef(
        code="DEGASSING_METHOD",
        description="Method used for removing dissolved gases",
        description_de="Methode zum Entfernen gelöster Gase",
        prev_versions=["DEGASSING_METHOD:v0"],
    )

    inert_gas_purging = VocabularyTerm(
        code="INERT_GAS_PURGING",
        label="Purging with inert gas",
        label_de="Spülen mit Inertgas",
        description="Bubbling an inert gas through the liquid",
        description_de="Durchleiten eines Inertgases durch die Flüssigkeit",
    )

    vacuum = VocabularyTerm(
        code="VACUUM",
        label="Vacuum",
        label_de="Vakuum",
        description="Applying reduced pressure",
        description_de="Anlegen von reduziertem Druck",
    )

    freeze_pump_thaw = VocabularyTerm(
        code="FREEZE_PUMP_THAW",
        label="Freeze-pump-thaw",
        label_de="Freeze-Pump-Thaw",
        description="Cycles of freezing, evacuating and thawing",
        description_de="Zyklen aus Einfrieren, Evakuieren und Auftauen",
    )

    sonication = VocabularyTerm(
        code="SONICATION",
        label="Sonication",
        label_de="Ultraschall",
        description="Degassing by sonication",
        description_de="Entgasen mit Ultraschall",
    )

    other = VocabularyTerm(
        code="OTHER",
        label="Other",
        label_de="Andere",
        description="Other (please describe in the notes)",
        description_de="Andere (bitte in den Notizen beschreiben)",
    )


class PurgeGas(VocabularyType):
    defs = VocabularyTypeDef(
        code="PURGE_GAS",
        description="Gas used for purging",
        description_de="Zum Spülen verwendetes Gas",
        prev_versions=["PURGE_GAS:v0"],
    )

    nitrogen = VocabularyTerm(
        code="NITROGEN",
        label="Nitrogen",
        label_de="Stickstoff",
        description="Nitrogen",
        description_de="Stickstoff",
    )

    argon = VocabularyTerm(
        code="ARGON",
        label="Argon",
        label_de="Argon",
        description="Argon",
        description_de="Argon",
    )

    helium = VocabularyTerm(
        code="HELIUM",
        label="Helium",
        label_de="Helium",
        description="Helium",
        description_de="Helium",
    )

    other = VocabularyTerm(
        code="OTHER",
        label="Other",
        label_de="Andere",
        description="Other (please describe in the notes)",
        description_de="Andere (bitte in den Notizen beschreiben)",
    )


class PrecipitationMethod(VocabularyType):
    defs = VocabularyTypeDef(
        code="PRECIPITATION_METHOD",
        description="How a precipitation was induced",
        description_de="Wie eine Fällung ausgelöst wurde",
        prev_versions=["PRECIPITATION_METHOD:v0"],
    )

    antisolvent_addition = VocabularyTerm(
        code="ANTISOLVENT_ADDITION",
        label="Addition of an antisolvent",
        label_de="Zugabe eines Antisolvens",
        description="Adding a solvent in which the product is poorly soluble",
        description_de="Zugabe eines Lösungsmittels, in dem das Produkt schlecht löslich ist",
    )

    cooling = VocabularyTerm(
        code="COOLING",
        label="Cooling",
        label_de="Abkühlen",
        description="Lowering the temperature",
        description_de="Absenken der Temperatur",
    )

    ph_change = VocabularyTerm(
        code="PH_CHANGE",
        label="Change of the pH value",
        label_de="Änderung des pH-Werts",
        description="Adding an acid or a base",
        description_de="Zugabe einer Säure oder Base",
    )

    salting_out = VocabularyTerm(
        code="SALTING_OUT",
        label="Salting out",
        label_de="Aussalzen",
        description="Adding a salt",
        description_de="Zugabe eines Salzes",
    )

    chemical_reaction = VocabularyTerm(
        code="CHEMICAL_REACTION",
        label="Chemical reaction",
        label_de="Chemische Reaktion",
        description="Formation of an insoluble product by a chemical reaction",
        description_de="Bildung eines unlöslichen Produkts durch eine chemische Reaktion",
    )

    other = VocabularyTerm(
        code="OTHER",
        label="Other",
        label_de="Andere",
        description="Other (please describe in the notes)",
        description_de="Andere (bitte in den Notizen beschreiben)",
    )


class WashingMethod(VocabularyType):
    defs = VocabularyTypeDef(
        code="WASHING_METHOD",
        description="Method used for washing",
        description_de="Methode zum Waschen",
        prev_versions=["WASHING_METHOD:v0"],
    )

    centrifugation_redispersion = VocabularyTerm(
        code="CENTRIFUGATION_REDISPERSION",
        label="Centrifugation and redispersion",
        label_de="Zentrifugation und Redispergierung",
        description="Cycles of centrifugation, removal of the supernatant and redispersion",
        description_de="Zyklen aus Zentrifugation, Entfernen des Überstands und Redispergierung",
    )

    filtration = VocabularyTerm(
        code="FILTRATION",
        label="Filtration",
        label_de="Filtration",
        description="Washing on a filter",
        description_de="Waschen auf einem Filter",
    )

    decantation = VocabularyTerm(
        code="DECANTATION",
        label="Decantation",
        label_de="Dekantieren",
        description="Settling and decanting the liquid",
        description_de="Absetzen lassen und Abgießen der Flüssigkeit",
    )

    dialysis = VocabularyTerm(
        code="DIALYSIS",
        label="Dialysis",
        label_de="Dialyse",
        description="Dialysis against a washing solution",
        description_de="Dialyse gegen eine Waschlösung",
    )

    magnetic_separation = VocabularyTerm(
        code="MAGNETIC_SEPARATION",
        label="Magnetic separation",
        label_de="Magnetische Abtrennung",
        description="Separation with a magnet and exchange of the liquid",
        description_de="Abtrennung mit einem Magneten und Austausch der Flüssigkeit",
    )

    other = VocabularyTerm(
        code="OTHER",
        label="Other",
        label_de="Andere",
        description="Other (please describe in the notes)",
        description_de="Andere (bitte in den Notizen beschreiben)",
    )


class CoolingMethod(VocabularyType):
    defs = VocabularyTypeDef(
        code="COOLING_METHOD",
        description="Method used for cooling",
        description_de="Methode zum Abkühlen",
        prev_versions=["COOLING_METHOD:v0"],
    )

    ambient = VocabularyTerm(
        code="AMBIENT",
        label="Passive (ambient)",
        label_de="Passiv (Umgebung)",
        description="Cooling down passively at ambient conditions",
        description_de="Passives Abkühlen unter Umgebungsbedingungen",
    )

    fan = VocabularyTerm(
        code="FAN",
        label="Fan",
        label_de="Lüfter",
        description="Cooling with a fan",
        description_de="Kühlen mit einem Lüfter",
    )

    ice_bath = VocabularyTerm(
        code="ICE_BATH",
        label="Ice bath",
        label_de="Eisbad",
        description="Cooling in an ice bath",
        description_de="Kühlen in einem Eisbad",
    )

    cooling_bath = VocabularyTerm(
        code="COOLING_BATH",
        label="Cooling bath or cryostat",
        label_de="Kühlbad oder Kryostat",
        description="Cooling with a cooling bath or a cryostat",
        description_de="Kühlen mit einem Kühlbad oder einem Kryostaten",
    )

    other = VocabularyTerm(
        code="OTHER",
        label="Other",
        label_de="Andere",
        description="Other (please describe in the notes)",
        description_de="Andere (bitte in den Notizen beschreiben)",
    )


class QuenchingMethod(VocabularyType):
    defs = VocabularyTypeDef(
        code="QUENCHING_METHOD",
        description="Method used for stopping a process or reaction",
        description_de="Methode zum Stoppen eines Prozesses oder einer Reaktion",
        prev_versions=["QUENCHING_METHOD:v0"],
    )

    rapid_cooling = VocabularyTerm(
        code="RAPID_COOLING",
        label="Rapid cooling",
        label_de="Schnelles Abkühlen",
        description="Rapidly lowering the temperature",
        description_de="Schnelles Absenken der Temperatur",
    )

    dilution = VocabularyTerm(
        code="DILUTION",
        label="Dilution",
        label_de="Verdünnung",
        description="Diluting the reaction mixture",
        description_de="Verdünnen der Reaktionsmischung",
    )

    quenching_agent = VocabularyTerm(
        code="QUENCHING_AGENT",
        label="Addition of a quenching agent",
        label_de="Zugabe eines Quenchmittels",
        description="Adding a substance that stops the reaction",
        description_de="Zugabe einer Substanz, die die Reaktion stoppt",
    )

    other = VocabularyTerm(
        code="OTHER",
        label="Other",
        label_de="Andere",
        description="Other (please describe in the notes)",
        description_de="Andere (bitte in den Notizen beschreiben)",
    )


class TemperatureSensorPosition(VocabularyType):
    defs = VocabularyTypeDef(
        code="TEMPERATURE_SENSOR_POSITION",
        description="Position of the temperature sensor used for controlling the temperature",
        description_de="Position des für die Temperaturregelung verwendeten Temperatursensors",
        prev_versions=["TEMPERATURE_SENSOR_POSITION:v0"],
    )

    external_sample = VocabularyTerm(
        code="EXTERNAL_SAMPLE",
        label="External (in the sample)",
        label_de="Extern (in der Probe)",
        description="An external sensor immersed in the sample",
        description_de="Ein externer Sensor in der Probe",
    )

    external_heating_medium = VocabularyTerm(
        code="EXTERNAL_HEATING_MEDIUM",
        label="External (in the heating medium)",
        label_de="Extern (im Heizmedium)",
        description="An external sensor immersed in the heating bath or heating block",
        description_de="Ein externer Sensor im Heizbad oder im Heizblock",
    )

    internal = VocabularyTerm(
        code="INTERNAL",
        label="Internal (in the device)",
        label_de="Intern (im Gerät)",
        description="The internal sensor of the heating device (e.g., in the heating plate)",
        description_de="Der interne Sensor des Heizgeräts (z.B. in der Heizplatte)",
    )


class StirringMethod(VocabularyType):
    defs = VocabularyTypeDef(
        code="STIRRING_METHOD",
        description="Method used for stirring",
        description_de="Methode zum Rühren",
        prev_versions=["STIRRING_METHOD:v0"],
    )

    magnetic_stir_bar = VocabularyTerm(
        code="MAGNETIC_STIR_BAR",
        label="Magnetic stir bar",
        label_de="Magnetrührstab",
        description="Stirring with a magnetic stir bar",
        description_de="Rühren mit einem Magnetrührstab",
    )

    overhead_stirrer = VocabularyTerm(
        code="OVERHEAD_STIRRER",
        label="Overhead stirrer",
        label_de="Rührwerk",
        description="Stirring with an overhead stirrer",
        description_de="Rühren mit einem Rührwerk",
    )

    shaker = VocabularyTerm(
        code="SHAKER",
        label="Shaker",
        label_de="Schüttler",
        description="Agitation on a shaker",
        description_de="Bewegen auf einem Schüttler",
    )

    other = VocabularyTerm(
        code="OTHER",
        label="Other",
        label_de="Andere",
        description="Other (please describe in the notes)",
        description_de="Andere (bitte in den Notizen beschreiben)",
    )


class MixingMethod(VocabularyType):
    defs = VocabularyTypeDef(
        code="MIXING_METHOD",
        description="Method used for mixing",
        description_de="Methode zum Mischen",
        prev_versions=["MIXING_METHOD:v0"],
    )

    stirring = VocabularyTerm(
        code="STIRRING",
        label="Stirring",
        label_de="Rühren",
        description="Mixing by stirring",
        description_de="Mischen durch Rühren",
    )

    shaking = VocabularyTerm(
        code="SHAKING",
        label="Shaking",
        label_de="Schütteln",
        description="Mixing by shaking",
        description_de="Mischen durch Schütteln",
    )

    vortexing = VocabularyTerm(
        code="VORTEXING",
        label="Vortexing",
        label_de="Vortexen",
        description="Mixing with a vortex mixer",
        description_de="Mischen mit einem Vortexmischer",
    )

    inversion = VocabularyTerm(
        code="INVERSION",
        label="Inverting the container",
        label_de="Umschwenken",
        description="Mixing by repeatedly inverting the container",
        description_de="Mischen durch wiederholtes Umschwenken des Behälters",
    )

    sonication = VocabularyTerm(
        code="SONICATION",
        label="Sonication",
        label_de="Ultraschall",
        description="Mixing by sonication",
        description_de="Mischen mit Ultraschall",
    )

    other = VocabularyTerm(
        code="OTHER",
        label="Other",
        label_de="Andere",
        description="Other (please describe in the notes)",
        description_de="Andere (bitte in den Notizen beschreiben)",
    )


class DryingMethod(VocabularyType):
    defs = VocabularyTypeDef(
        code="DRYING_METHOD",
        description="Method used for drying",
        description_de="Methode zum Trocknen",
        prev_versions=["DRYING_METHOD:v0"],
    )

    oven = VocabularyTerm(
        code="OVEN",
        label="Oven",
        label_de="Ofen",
        description="Drying in an oven",
        description_de="Trocknen in einem Ofen",
    )

    vacuum = VocabularyTerm(
        code="VACUUM",
        label="Vacuum",
        label_de="Vakuum",
        description="Drying under reduced pressure (e.g., in a vacuum oven or desiccator)",
        description_de="Trocknen unter reduziertem Druck (z.B. im Vakuumofen oder Exsikkator)",
    )

    freeze_drying = VocabularyTerm(
        code="FREEZE_DRYING",
        label="Freeze-drying",
        label_de="Gefriertrocknung",
        description="Freeze-drying (lyophilization)",
        description_de="Gefriertrocknung (Lyophilisierung)",
    )

    air = VocabularyTerm(
        code="AIR",
        label="Air drying",
        label_de="Lufttrocknung",
        description="Drying at ambient conditions",
        description_de="Trocknen unter Umgebungsbedingungen",
    )

    gas_stream = VocabularyTerm(
        code="GAS_STREAM",
        label="Gas stream",
        label_de="Gasstrom",
        description="Drying in a stream of gas (e.g., nitrogen)",
        description_de="Trocknen in einem Gasstrom (z.B. Stickstoff)",
    )

    rotary_evaporation = VocabularyTerm(
        code="ROTARY_EVAPORATION",
        label="Rotary evaporation",
        label_de="Rotationsverdampfung",
        description="Removing the solvent with a rotary evaporator",
        description_de="Entfernen des Lösungsmittels mit einem Rotationsverdampfer",
    )

    other = VocabularyTerm(
        code="OTHER",
        label="Other",
        label_de="Andere",
        description="Other (please describe in the notes)",
        description_de="Andere (bitte in den Notizen beschreiben)",
    )


class FiltrationMethod(VocabularyType):
    defs = VocabularyTypeDef(
        code="FILTRATION_METHOD",
        description="Method used for filtering",
        description_de="Methode zum Filtern",
        prev_versions=["FILTRATION_METHOD:v0"],
    )

    gravity = VocabularyTerm(
        code="GRAVITY",
        label="Gravity filtration",
        label_de="Schwerkraftfiltration",
        description="Filtration driven by gravity",
        description_de="Filtration durch Schwerkraft",
    )

    vacuum = VocabularyTerm(
        code="VACUUM",
        label="Vacuum filtration",
        label_de="Vakuumfiltration",
        description="Filtration with suction",
        description_de="Filtration mit Unterdruck",
    )

    pressure = VocabularyTerm(
        code="PRESSURE",
        label="Pressure filtration",
        label_de="Druckfiltration",
        description="Filtration with overpressure",
        description_de="Filtration mit Überdruck",
    )

    syringe_filter = VocabularyTerm(
        code="SYRINGE_FILTER",
        label="Syringe filter",
        label_de="Spritzenfilter",
        description="Filtration through a syringe filter",
        description_de="Filtration durch einen Spritzenfilter",
    )

    centrifugal_filter = VocabularyTerm(
        code="CENTRIFUGAL_FILTER",
        label="Centrifugal filter",
        label_de="Zentrifugalfilter",
        description="Filtration in a centrifugal filter unit",
        description_de="Filtration in einer Zentrifugalfiltereinheit",
    )

    dialysis = VocabularyTerm(
        code="DIALYSIS",
        label="Dialysis",
        label_de="Dialyse",
        description="Separation through a dialysis membrane (see also the object type DIALYZE)",
        description_de="Trennung durch eine Dialysemembran (siehe auch den Objekttyp DIALYZE)",
    )

    other = VocabularyTerm(
        code="OTHER",
        label="Other",
        label_de="Andere",
        description="Other (please describe in the notes)",
        description_de="Andere (bitte in den Notizen beschreiben)",
    )


class DissolvingMethod(VocabularyType):
    defs = VocabularyTypeDef(
        code="DISSOLVING_METHOD",
        description="Method used for dissolving or dispersing",
        description_de="Methode zum Auflösen oder Dispergieren",
        prev_versions=["DISSOLVING_METHOD:v0"],
    )

    stirring = VocabularyTerm(
        code="STIRRING",
        label="Stirring",
        label_de="Rühren",
        description="Dissolving by stirring",
        description_de="Auflösen durch Rühren",
    )

    sonication = VocabularyTerm(
        code="SONICATION",
        label="Sonication",
        label_de="Ultraschall",
        description="Dissolving or dispersing with ultrasound",
        description_de="Auflösen oder Dispergieren mit Ultraschall",
    )

    shaking = VocabularyTerm(
        code="SHAKING",
        label="Shaking",
        label_de="Schütteln",
        description="Dissolving by shaking",
        description_de="Auflösen durch Schütteln",
    )

    heating = VocabularyTerm(
        code="HEATING",
        label="Heating",
        label_de="Erhitzen",
        description="Dissolving at elevated temperature",
        description_de="Auflösen bei erhöhter Temperatur",
    )

    other = VocabularyTerm(
        code="OTHER",
        label="Other",
        label_de="Andere",
        description="Other (please describe in the notes)",
        description_de="Andere (bitte in den Notizen beschreiben)",
    )


class PartitionPhase(VocabularyType):
    defs = VocabularyTypeDef(
        code="PARTITION_PHASE",
        description="Phase of a two-phase mixture",
        description_de="Phase einer Zweiphasenmischung",
        prev_versions=["PARTITION_PHASE:v0"],
    )

    organic_phase = VocabularyTerm(
        code="ORGANIC_PHASE",
        label="Organic phase",
        label_de="Organische Phase",
        description="The organic phase",
        description_de="Die organische Phase",
    )

    aqueous_phase = VocabularyTerm(
        code="AQUEOUS_PHASE",
        label="Aqueous phase",
        label_de="Wässrige Phase",
        description="The aqueous phase",
        description_de="Die wässrige Phase",
    )

    other = VocabularyTerm(
        code="OTHER",
        label="Other",
        label_de="Andere",
        description="Other (please describe in the notes)",
        description_de="Andere (bitte in den Notizen beschreiben)",
    )


class PurificationMethod(VocabularyType):
    defs = VocabularyTypeDef(
        code="PURIFICATION_METHOD",
        description="Method used for purification",
        description_de="Methode zur Aufreinigung",
        prev_versions=["PURIFICATION_METHOD:v0"],
    )

    washing = VocabularyTerm(
        code="WASHING",
        label="Washing",
        label_de="Waschen",
        description="Purification by washing",
        description_de="Aufreinigung durch Waschen",
    )

    dialysis = VocabularyTerm(
        code="DIALYSIS",
        label="Dialysis",
        label_de="Dialyse",
        description="Purification by dialysis",
        description_de="Aufreinigung durch Dialyse",
    )

    chromatography = VocabularyTerm(
        code="CHROMATOGRAPHY",
        label="Chromatography",
        label_de="Chromatographie",
        description="Purification by chromatography",
        description_de="Aufreinigung durch Chromatographie",
    )

    recrystallization = VocabularyTerm(
        code="RECRYSTALLIZATION",
        label="Recrystallization",
        label_de="Umkristallisation",
        description="Purification by recrystallization",
        description_de="Aufreinigung durch Umkristallisation",
    )

    filtration = VocabularyTerm(
        code="FILTRATION",
        label="Filtration",
        label_de="Filtration",
        description="Purification by filtration",
        description_de="Aufreinigung durch Filtration",
    )

    extraction = VocabularyTerm(
        code="EXTRACTION",
        label="Extraction",
        label_de="Extraktion",
        description="Purification by extraction",
        description_de="Aufreinigung durch Extraktion",
    )

    distillation = VocabularyTerm(
        code="DISTILLATION",
        label="Distillation",
        label_de="Destillation",
        description="Purification by distillation",
        description_de="Aufreinigung durch Destillation",
    )

    other = VocabularyTerm(
        code="OTHER",
        label="Other",
        label_de="Andere",
        description="Other (please describe in the notes)",
        description_de="Andere (bitte in den Notizen beschreiben)",
    )


class ExtractionMethod(VocabularyType):
    defs = VocabularyTypeDef(
        code="EXTRACTION_METHOD",
        description="Method used for extraction",
        description_de="Methode zur Extraktion",
        prev_versions=["EXTRACTION_METHOD:v0"],
    )

    liquid_liquid = VocabularyTerm(
        code="LIQUID_LIQUID",
        label="Liquid-liquid extraction",
        label_de="Flüssig-flüssig-Extraktion",
        description="Extraction between two immiscible liquids",
        description_de="Extraktion zwischen zwei nicht mischbaren Flüssigkeiten",
    )

    solid_liquid = VocabularyTerm(
        code="SOLID_LIQUID",
        label="Solid-liquid extraction",
        label_de="Fest-flüssig-Extraktion",
        description="Extraction of a component from a solid with a liquid (e.g., removal of a template)",
        description_de="Extraktion einer Komponente aus einem Feststoff mit einer Flüssigkeit (z.B. Entfernen eines Templats)",
    )

    ion_exchange = VocabularyTerm(
        code="ION_EXCHANGE",
        label="Ion exchange",
        label_de="Ionenaustausch",
        description="Extraction by ion exchange (e.g., removal of CTAB with ammonium nitrate)",
        description_de="Extraktion durch Ionenaustausch (z.B. Entfernen von CTAB mit Ammoniumnitrat)",
    )

    soxhlet = VocabularyTerm(
        code="SOXHLET",
        label="Soxhlet extraction",
        label_de="Soxhlet-Extraktion",
        description="Continuous extraction in a Soxhlet extractor",
        description_de="Kontinuierliche Extraktion in einem Soxhlet-Extraktor",
    )

    other = VocabularyTerm(
        code="OTHER",
        label="Other",
        label_de="Andere",
        description="Other (please describe in the notes)",
        description_de="Andere (bitte in den Notizen beschreiben)",
    )


class ConcentrationMethod(VocabularyType):
    defs = VocabularyTypeDef(
        code="CONCENTRATION_METHOD",
        description="Method used for concentrating",
        description_de="Methode zum Anreichern",
        prev_versions=["CONCENTRATION_METHOD:v0"],
    )

    evaporation = VocabularyTerm(
        code="EVAPORATION",
        label="Evaporation",
        label_de="Verdampfen",
        description="Evaporating part of the solvent",
        description_de="Verdampfen eines Teils des Lösungsmittels",
    )

    rotary_evaporation = VocabularyTerm(
        code="ROTARY_EVAPORATION",
        label="Rotary evaporation",
        label_de="Rotationsverdampfung",
        description="Evaporating part of the solvent with a rotary evaporator",
        description_de="Verdampfen eines Teils des Lösungsmittels mit einem Rotationsverdampfer",
    )

    centrifugation_redispersion = VocabularyTerm(
        code="CENTRIFUGATION_REDISPERSION",
        label="Centrifugation and redispersion",
        label_de="Zentrifugation und Redispergierung",
        description="Centrifugation and redispersion in a smaller volume",
        description_de="Zentrifugation und Redispergierung in einem kleineren Volumen",
    )

    ultrafiltration = VocabularyTerm(
        code="ULTRAFILTRATION",
        label="Ultrafiltration",
        label_de="Ultrafiltration",
        description="Concentrating with an ultrafiltration membrane",
        description_de="Anreichern mit einer Ultrafiltrationsmembran",
    )

    other = VocabularyTerm(
        code="OTHER",
        label="Other",
        label_de="Andere",
        description="Other (please describe in the notes)",
        description_de="Andere (bitte in den Notizen beschreiben)",
    )
