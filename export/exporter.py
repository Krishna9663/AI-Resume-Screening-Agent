import json
import numpy as np
import pandas as pd


def export_to_csv(results):
    dataframe = pd.DataFrame(results)
    return dataframe.to_csv(index=False).encode("utf-8")


def convert_numpy(obj):
    """
    Convert NumPy data types into normal Python types.
    """

    if isinstance(obj, np.float32):
        return float(obj)

    if isinstance(obj, np.float64):
        return float(obj)

    if isinstance(obj, np.int32):
        return int(obj)

    if isinstance(obj, np.int64):
        return int(obj)

    raise TypeError(f"{type(obj)} is not JSON serializable")


def export_to_json(results):
    json_data = json.dumps(
        results,
        indent=4,
        default=convert_numpy
    )

    return json_data.encode("utf-8")