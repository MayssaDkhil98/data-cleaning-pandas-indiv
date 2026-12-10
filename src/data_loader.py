
import pandas as pd
from pathlib import Path


def load_data():

    file_path = Path(__file__).parent.parent / "data" / "Shark_attacks_file.xls"

    df = pd.read_excel(file_path)

    return df