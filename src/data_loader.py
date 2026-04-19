"""
Data loader module for poll results visualizer.
Handles loading and initial validation of survey data.
"""

import pandas as pd
import os
from typing import Optional, Dict, Any


class DataLoader:
    """Class to handle loading of survey data from various sources."""
    
    def __init__(self, data_dir: str = "data"):
        """
        Initialize the DataLoader.
        
        Args:
            data_dir: Base directory containing data files
        """
        self.data_dir = data_dir
        self.raw_data_path = os.path.join(data_dir, "raw", "survey_data.csv")
        self.processed_data_path = os.path.join(data_dir, "processed", "cleaned_data.csv")
    
    def load_raw_data(self) -> pd.DataFrame:
        """
        Load raw survey data.
        
        Returns:
            DataFrame containing raw survey data
            
        Raises:
            FileNotFoundError: If raw data file doesn't exist
            pd.errors.EmptyDataError: If file is empty
        """
        if not os.path.exists(self.raw_data_path):
            raise FileNotFoundError(f"Raw data file not found: {self.raw_data_path}")
        
        try:
            df = pd.read_csv(self.raw_data_path)
            print(f"Loaded {len(df)} records from raw data")
            return df
        except pd.errors.EmptyDataError:
            raise pd.errors.EmptyDataError("Raw data file is empty")
        except Exception as e:
            raise Exception(f"Error loading raw data: {str(e)}")
    
    def load_processed_data(self) -> pd.DataFrame:
        """
        Load processed/cleaned survey data.
        
        Returns:
            DataFrame containing processed survey data
            
        Raises:
            FileNotFoundError: If processed data file doesn't exist
            pd.errors.EmptyDataError: If file is empty
        """
        if not os.path.exists(self.processed_data_path):
            raise FileNotFoundError(f"Processed data file not found: {self.processed_data_path}")
        
        try:
            df = pd.read_csv(self.processed_data_path)
            print(f"Loaded {len(df)} records from processed data")
            return df
        except pd.errors.EmptyDataError:
            raise pd.errors.EmptyDataError("Processed data file is empty")
        except Exception as e:
            raise Exception(f"Error loading processed data: {str(e)}")
    
    def validate_data_structure(self, df: pd.DataFrame) -> Dict[str, Any]:
        """
        Validate the structure and content of the survey data.
        
        Args:
            df: DataFrame to validate
            
        Returns:
            Dictionary containing validation results
        """
        validation_results = {
            "is_valid": True,
            "errors": [],
            "warnings": [],
            "info": {}
        }
        
        # Check required columns
        required_columns = ['respondent_id', 'age', 'gender', 'location', 'satisfaction', 'recommendation', 'comments']
        missing_columns = [col for col in required_columns if col not in df.columns]
        
        if missing_columns:
            validation_results["is_valid"] = False
            validation_results["errors"].append(f"Missing required columns: {missing_columns}")
        
        # Check data types
        expected_types = {
            'respondent_id': 'int64',
            'age': 'int64',
            'gender': 'object',
            'location': 'object',
            'satisfaction': 'int64',
            'recommendation': 'int64',
            'comments': 'object'
        }
        
        for col, expected_type in expected_types.items():
            if col in df.columns:
                actual_type = str(df[col].dtype)
                if actual_type != expected_type:
                    validation_results["warnings"].append(
                        f"Column '{col}' has type '{actual_type}', expected '{expected_type}'"
                    )
        
        # Basic data quality checks
        validation_results["info"] = {
            "total_records": len(df),
            "columns": len(df.columns),
            "missing_values": df.isnull().sum().to_dict(),
            "duplicate_ids": df['respondent_id'].duplicated().sum() if 'respondent_id' in df.columns else 0
        }
        
        # Check for duplicate respondent IDs
        if 'respondent_id' in df.columns and validation_results["info"]["duplicate_ids"] > 0:
            validation_results["warnings"].append(
                f"Found {validation_results['info']['duplicate_ids']} duplicate respondent IDs"
            )
        
        return validation_results
    
    def get_data_summary(self, df: pd.DataFrame) -> Dict[str, Any]:
        """
        Get a summary of the survey data.
        
        Args:
            df: DataFrame to summarize
            
        Returns:
            Dictionary containing data summary
        """
        summary = {
            "basic_stats": df.describe().to_dict(),
            "categorical_summary": {},
            "data_types": df.dtypes.to_dict()
        }
        
        # Summarize categorical columns
        categorical_cols = df.select_dtypes(include=['object']).columns
        for col in categorical_cols:
            summary["categorical_summary"][col] = {
                "unique_values": df[col].nunique(),
                "value_counts": df[col].value_counts().to_dict()
            }
        
        return summary


if __name__ == "__main__":
    # Example usage
    loader = DataLoader()
    
    try:
        # Load and validate processed data
        data = loader.load_processed_data()
        validation = loader.validate_data_structure(data)
        summary = loader.get_data_summary(data)
        
        print("Data Validation Results:")
        print(f"Valid: {validation['is_valid']}")
        if validation['errors']:
            print(f"Errors: {validation['errors']}")
        if validation['warnings']:
            print(f"Warnings: {validation['warnings']}")
        
        print(f"\nData Summary: {len(data)} records, {len(data.columns)} columns")
        
    except Exception as e:
        print(f"Error: {str(e)}")
