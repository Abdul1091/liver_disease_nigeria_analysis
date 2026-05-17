from pathlib import Path
import pandas as pd
from typing import Union

def load_data(file_path: Union[str, Path]) -> pd.DataFrame:
    """Loads a CSV dataset safely using Pathlib.
    
    Args:
        file_path: The path to the CSV file (str or Path object).
        
    Returns:
        pd.DataFrame: The loaded pandas DataFrame.
    """
    file_path = Path(file_path)

    if not file_path.exists():
        raise FileNotFoundError(f"File not found: {file_path}")

    return pd.read_csv(file_path)