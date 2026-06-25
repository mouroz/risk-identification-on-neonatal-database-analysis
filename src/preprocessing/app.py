import pandas as pd

from enum import Enum
from pathlib import Path


from src.preprocessing.base.columns import *
from src.preprocessing.base.column_handling_split import *
from src.preprocessing.base.column_handling_operations import *
from src.preprocessing.additional.bayles_merge import *
from src.preprocessing.additional.bayles_split import *
from src.preprocessing.base.app import general_extract_pipeline

import src.preprocessing.lat.gen_lattice_slf as lat
import src.statistical_analysis.base.column_distribution as cd


class AdditionalFrameOperations(Enum):
    NONE = 0
    MERGE = 1,
    SPLIT_FRAME = 2
    



def _create_files_from_base_frame(
    df: pd.DataFrame,
    additional_op: AdditionalFrameOperations,
    distribution_folder: Path,
    csv_folder: Path,
    lat_folder: Path,
):
    
    match additional_op:
        case AdditionalFrameOperations.MERGE:
            dest_csv = csv_folder / 'cleaned_merge.csv'
            dest_lattice = lat_folder / "cleaned_merge.slf"
            BaylesMerge.merge_columns(df) 
            cd.generate_binary_distribution_report(
                df, 
                distribution_folder / 'merge_distribution_report.txt'
            )
            df.to_csv(dest_csv, index=False)
            lat.frame_to_slf(df, dest_lattice)
                    
        case AdditionalFrameOperations.SPLIT_FRAME:
            frames:dict[str, pd.DataFrame] = BaylesPostFrameSplit.split_and_keep_true(df)
            for i, (name, frame) in enumerate(frames.items()):
                cd.generate_binary_distribution_report(
                    frame, 
                    distribution_folder / f'{name}{i}_distribution_report.txt'
                )
                frame.to_csv(csv_folder / f'{name}{i}.csv', index=False)
                lat.frame_to_slf(frame, lat_folder / f'{name}{i}.slf')
            
        case AdditionalFrameOperations.NONE:
            dest_csv = csv_folder / 'base.csv'
            dest_lattice = lat_folder / "base.slf"
            cd.generate_binary_distribution_report(
                df, 
                distribution_folder / 'base_distribution_report.txt'
            )
            df.to_csv(dest_csv, index=False)
            lat.frame_to_slf(df, dest_lattice)




class BaseFrame:
    def __init__(self, csv_path, raw_distribution_report_path=None):
        self.df = general_extract_pipeline(csv_path, raw_distribution_report_path)
    
        
    def create_files(self, additional_op: AdditionalFrameOperations, distribution_folder: Path, csv_folder: Path, lat_folder: Path):
        _create_files_from_base_frame(
            self.df.copy(),
            additional_op,
            distribution_folder,
            csv_folder,
            lat_folder,
        )
            
        

    
