from typing import List, Optional
from enum import Enum, auto
from dataclasses import dataclass
import pandas as pd
import itertools

from src.preprocessing.base.column_handling_method import HandlingMethod


@dataclass(frozen=True)
class ColumnData:
    id: int
    src_name: str
    handling_method: HandlingMethod
    label: str



# Do automatic code couting for the enums
_code_counter = itertools.count(start=0)

# Simpler way to create ColumnData with automatic id
def auto_column(
    src_name: str, 
    handling_method: HandlingMethod, 
    label: str | None = None,
) -> ColumnData:
    
    if (label is None):
        return ColumnData(next(_code_counter), src_name, handling_method, src_name)

    else:
        return ColumnData(next(_code_counter), src_name, handling_method, label)




class ColumnNames(Enum):
    
    ## MATERNAL DETAILS
    DM = auto_column(
        "DM", HandlingMethod.BINARY_1_2, "(M)Had.DM"
    )

    PREECLAMPSIA = auto_column(
        "preeclampsia", HandlingMethod.BINARY_1_2, "(M)Preeclampsia"
    ) 

    HYPOTHYROID = auto_column(
        "hypothyroid", HandlingMethod.BINARY_1_2, "(M)Hypothyroid"
    )

    PROM = auto_column(
        "PROM", HandlingMethod.BINARY_1_2, "(M)PROM"
    )

    IURG = auto_column(
        "IUGR", HandlingMethod.BINARY_1_2, "(M)IURG"
    )

    MOTHER_SONOGARPHY_ABNORMAL = auto_column(
        "mother.sonogarphy.result", HandlingMethod.BINARY_2_1, "(M)Abnormal.Sonography"
    )

    DRUG_MOTHER = auto_column(
        "drug.mother", HandlingMethod.BINARY_1_2, "(M)Drug.Use"
    )
    


    #####################################
    ## BIRTH CONDITIONS OF NEONATES


    LABOR_TYPE = auto_column(
        "laborType", HandlingMethod.SPLIT
    )
    
    
    APGAR1 = auto_column(
        "apgar1", HandlingMethod.SPLIT
    )

    APGAR5 = auto_column(
        "apgar5", HandlingMethod.SPLIT
    )
    
    BIRTH_WEIGHT = auto_column("BirthWeight", HandlingMethod.SPLIT)
    
    # GESTATIONAL_AGE = auto_column(
    #     "gestationalAge", HandlingMethod.SPLIT)
    


    #####################################
    ## HOSPITALIZATION COMPLICATIONS FOR NEONATAL
   
    PREGANCY_COMPLICATIONS = auto_column(
        "pregnancycomplication", HandlingMethod.BINARY_1_2, "(H)All.Complications"
    )

    PNEUMOTHORAX = auto_column(
        "pneumothorax", HandlingMethod.BINARY_1_2, "(H)Pneumothorax"
    )

    NEC = auto_column(
        "NEC", HandlingMethod.BINARY_1_2, "(H)NEC"
    )

    PDA = auto_column(
        "PDA", HandlingMethod.BINARY_1_2, "(H)PDA"
    )

    ICTER = auto_column(
        "icter", HandlingMethod.BINARY_1_2, "(H)Icterus"
    )

    IVH = auto_column(
        "IVH", HandlingMethod.BINARY_1_2, "(H)IVH"
    )

    BPD = auto_column(
        "BPD", HandlingMethod.BINARY_1_2, "(H)BPD"
    )
    

    B_C = auto_column(
        "B.C", HandlingMethod.BINARY_1_2, "(H)B.C"
    )


    SEPSIS = auto_column(
        "sepsis", HandlingMethod.BINARY_1_2, "(H)Sepsis"
    )

    SEPSIS_NEGATIVE_CULTURE = auto_column(
        "SepsisnegativeCulture", HandlingMethod.BINARY_1_2, "(H)Sepsis.Negative.Culture"
    )

    

    #####################################
    ##  Hospitalization Medical Interventions
    ### While still on mother's womb
    



    EHYA_BADYE_TAVALLOD = auto_column(
        "ehya.badve.tavallod", HandlingMethod.BINARY_1_2, "(MI)Ressusitation"
    )
    
    AGRESSIVE_VENTILATION = auto_column(
        "aggressive.ventilation", HandlingMethod.BINARY_1_2, "(MI)Agressive.Ventilation",
    )
    
    TYPE_OF_RESSUCITATION = auto_column(
        "type.of.ressucitation", HandlingMethod.SPLIT
    )

    NOT_AGRESSIVE_VENTILATION = auto_column(
        "notaggressive.ventilation", HandlingMethod.BINARY_1_2, "(MI)Nonaggressive.Ventilation"
    )
    
    SURFACTANT = auto_column(
        "surfactant", HandlingMethod.BINARY_1_2, "(MI)Surfactant"
    )
    
    OXYGEN = auto_column(
        "duration.O2", HandlingMethod.CONTINUOUS_0_REMAINDER, "(MI)Used.Oxygen"
    )
    
   


    ##############################
    # BAYLES SCALES 

    LANGUAGE_DOMAIN_ABNORMAL = auto_column(
        "lang.cat",HandlingMethod.BINARY_0_1, "(BC)Language"
    )
    
    PERCEPTUAL_DOMAIN_ABNORMAL = auto_column(
        "percep.cat", HandlingMethod.BINARY_0_1, "(BC)Perceptual"
    )
    
    FINE_MOTOR_ABNORMAL = auto_column(
        "fine.cat", HandlingMethod.BINARY_0_1, "(BC)Fine.Motor"
    )
    
    COGNITIVE_DOMAIN_ABNORMAL = auto_column(
        "cog.cat", HandlingMethod.BINARY_0_1, "(BC)Cognitive.Domain"
    )
    
    COARSE_MOTOR_ABNORMAL = auto_column(
        "coarse.cat", HandlingMethod.BINARY_0_1, "(BC)Coarse.Motor"
    )
    
    
    
    @classmethod
    def all(cls) -> list[ColumnData]:
        return [member.value for member in cls]
    
    @classmethod
    def all_src_names(cls) -> list[str]:
        return [member.value.src_name for member in cls]
    
    @classmethod
    def all_handling_method(cls) -> list[str]:
        return [member.value.handling_method for member in cls]
    
    @classmethod
    def all_labels(cls) -> list[str]:
        return [member.value.label for member in cls]
    
    @classmethod
    def rename_columns(cls, df: 'pd.DataFrame'):
        """
        Rename columns in the DataFrame based on the src_name and label.
        """
        for col in cls:
            if col.value.label is not None:
                df.rename(columns={col.value.src_name: col.value.label}, inplace=True)


    @classmethod
    def by_handling_method(cls, handling_method: HandlingMethod) -> list[ColumnData]:
        return [
            col.value
            for col in cls
            if col.value.handling_method == handling_method
        ]


    @classmethod
    def label_by_handling_method(cls, handling_method: HandlingMethod) -> list[str]:
        return [
            col.value.label
            for col in cls
            if col.value.handling_method == handling_method
        ]
    
        


    # @classmethod
    # def get_all_rename_labels(cls) -> list[str]:
    #     not_renamed_columns = {
    #         HandlngMethod.IGNORE, 
    #         HandlngMethod.LOW_ENTROPY, 
    #         HandlngMethod.SPLIT, 
    #         HandlngMethod.OTHER
    #     }

    #     return [
    #         col.value.label
    #         for col in cls
    #         if col.value.label is not None 
    #         and col.value.handling_method not in not_renamed_columns
    #     ]
