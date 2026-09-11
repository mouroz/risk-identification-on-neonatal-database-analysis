from enum import Enum
from dataclasses import dataclass
import itertools
import pandas as pd
import numpy as np


from src.preprocessing.base.columns import *
from src.preprocessing.base.constants import *



@dataclass(frozen=True)
class SplitColumnData:
    id: int
    source: ColumnData
    label: str

_split_code_counter = itertools.count(start=0)
def auto_split_column(src: ColumnData,  label: str) -> ColumnData:
    return SplitColumnData(next(_split_code_counter), src, label)


# Define new enum for columns created after split, tied down to the original ColumnNames
class ColumnsAfterSplit(Enum):
    
    HAD_CARTESIAN = auto_split_column(ColumnNames.LABOR_TYPE, "(BC)Had.Cartesian")
    HAD_NORMAL_DELIVERY = auto_split_column(ColumnNames.LABOR_TYPE, "(BC)Had.Normal.Delivery")
    
    APGAR1_ABNORMAL = auto_split_column(ColumnNames.APGAR1, "(BC)Apgar1.Abnormal")
    APGAR1_MODERATELY_ABNORMAL = auto_split_column(ColumnNames.APGAR1, "(BC)Apgar1.Mod.Abnormal")
    APGAR1_NORMAL = auto_split_column(ColumnNames.APGAR1, "(BC)Apgar1.Normal")
    
    APGAR5_ABNORMAL = auto_split_column(ColumnNames.APGAR5, "(BC)Apgar5.Abnormal")
    APGAR5_MODERATELY_ABNORMAL = auto_split_column(ColumnNames.APGAR5, "(BC)Apgar5.Mod.Abnormal")
    APGAR5_NORMAL = auto_split_column(ColumnNames.APGAR5, "(BC)Apgar5.Normal")
    
    POSITIVE_PRESSURE_VENTILATION = auto_split_column(ColumnNames.TYPE_OF_RESSUCITATION, "(MI)PP.Ventilation")
    ADVANCED_VENTILATION = auto_split_column(ColumnNames.TYPE_OF_RESSUCITATION, "(MI)Advanced.Ventilation")
 
    LOW_BIRTH_WEIGHT = auto_split_column(ColumnNames.BIRTH_WEIGHT, "(BC)Low.Birth.Weight")
    VERY_LOW_BIRTH_WEIGHT = auto_split_column(ColumnNames.BIRTH_WEIGHT, "(BC)Very.Low.Birth.Weight")
    EXTREMELY_LOW_BIRTH_WEIGHT = auto_split_column(ColumnNames.BIRTH_WEIGHT, "(BC)Extremely.Low.Birth.Weight")

    # VERY_PRETERM = auto_split_column(ColumnNames.GESTATIONAL_AGE, "(BC)Very.Preterm")
    # PRETERM = auto_split_column(ColumnNames.GESTATIONAL_AGE, "(BC)Preterm")
    
    def apgar1_split(df: pd.DataFrame):
        name = ColumnNames.APGAR1.value.label
        normal = ColumnsAfterSplit.APGAR1_NORMAL.value.label
        mod_abnormal = ColumnsAfterSplit.APGAR1_MODERATELY_ABNORMAL.value.label
        abnormal = ColumnsAfterSplit.APGAR1_ABNORMAL.value.label
        df[normal] = np.where(df[name] >= 7, YES, NO)
        df[mod_abnormal] = np.where((df[name] >= 4) & (df[name] <= 6), YES, NO)
        df[abnormal] = np.where(df[name] <= 3, YES, NO)
        df = df.drop(columns=[name], inplace=True)
        
    def apgar5_split(df: pd.DataFrame):
        name = ColumnNames.APGAR5.value.label
        normal = ColumnsAfterSplit.APGAR5_NORMAL.value.label
        mod_abnormal = ColumnsAfterSplit.APGAR5_MODERATELY_ABNORMAL.value.label
        abnormal = ColumnsAfterSplit.APGAR5_ABNORMAL.value.label
        df[normal] = np.where(df[name] >= 7, YES, NO)
        df[mod_abnormal] = np.where((df[name] >= 4) & (df[name] <= 6), YES, NO)
        df[abnormal] = np.where(df[name] <= 3, YES, NO)
        df = df.drop(columns=[name], inplace=True)

    def split_type_of_ressucitation(df: pd.DataFrame):
        name = ColumnNames.TYPE_OF_RESSUCITATION.value.src_name
        ppv = ColumnsAfterSplit.POSITIVE_PRESSURE_VENTILATION.value.label
        av = ColumnsAfterSplit.ADVANCED_VENTILATION.value.label
        
        # Since this column has #NULL, it was readas text
        df[ppv] = np.where(df[name] == "1,00", YES, NO)
        df[av] = np.where(df[name] == "2,00", YES, NO)
        df = df.drop(columns=[name], inplace=True)
    
    def split_labor_type(df: pd.DataFrame):
        name = ColumnNames.LABOR_TYPE.value.label
        cs = ColumnsAfterSplit.HAD_CARTESIAN.value.label
        nvd = ColumnsAfterSplit.HAD_NORMAL_DELIVERY.value.label
        df[cs] = df[name].replace({2: YES, 1: NO}) 
        df[nvd] = df[name].replace({1: YES, 2: NO})
        df = df.drop(columns=[name], inplace=True)
        
    def split_birth_weight(df: pd.DataFrame):
        name = ColumnNames.BIRTH_WEIGHT.value.label
        low = ColumnsAfterSplit.LOW_BIRTH_WEIGHT.value.label
        very_low = ColumnsAfterSplit.VERY_LOW_BIRTH_WEIGHT.value.label
        extremely_low = ColumnsAfterSplit.EXTREMELY_LOW_BIRTH_WEIGHT.value.label
    
        #https://iris.who.int/bitstream/handle/10665/108284/E68459.pdf
        df[low] = np.where((df[name] >= 1500) & (df[name] < 2500), YES, NO)
        df[very_low] = np.where((df[name] >= 1000) & (df[name] < 1500), YES, NO)
        df[extremely_low] = np.where(df[name] < 1000, YES, NO)
        df = df.drop(columns=[name], inplace=True)
       
    # ESTIMATED USE OF PRAGNANCYAGE COLUMN, BUT NOT PRESENT ON DATASET DESCRIPTION 
    # def split_gestational_age(df: pd.DataFrame): 
    #     name = ColumnNames.GESTATIONAL_AGE.value.label
    #     very_preterm = ColumnsAfterSplit.VERY_PRETERM.value.label
    #     preterm = ColumnsAfterSplit.PRETERM.value.label
        
    #     #https://iris.who.int/bitstream/handle/10665/363697/9789240058262-eng.pdf
    #     df[very_preterm] = np.where((df[name] >= 28) & (df[name] < 32), YES, NO)
    #     df[preterm] = np.where((df[name] >= 32) & (df[name] < 37), YES, NO)
    #     df = df.drop(columns=[name], inplace=True)
    
    def split_all(df: pd.DataFrame):
        ColumnsAfterSplit.apgar1_split(df)
        ColumnsAfterSplit.apgar5_split(df)
        ColumnsAfterSplit.split_type_of_ressucitation(df)
        ColumnsAfterSplit.split_labor_type(df)
        ColumnsAfterSplit.split_birth_weight(df)
        # ColumnsAfterSplit.split_gestational_age(df)
        

