# -*- coding: utf-8 -*-
"""
Created on Sun Jun 29 18:26:22 2025

@author: enls0001
"""

"""
Script for other, non-simulation functions.
"""

import pandas as pd

def dict_to_df(dictionary, kpi_name):
    """
    Converts dictionary containing another dictionary of optimal KPI data into dataframes per end-use category.

    Parameters
    ----------
    dictionary : dict
        Dictionary for specific KPI (CAC or NCI).
    

    Returns
    -------
    df : DataFrame
        DataFrame version of input data.

    """
    df = {}
    for scen, data in dictionary.items():
        for end_use, (pw, kpi) in data.items():
            if end_use not in df:
                df[end_use] = []
            df[end_use].append({
                'Scenario': scen,
                'Best pathway': pw,
                kpi_name: kpi
            })
    for end_use, data in df.items():
        df[end_use] = pd.DataFrame(data)
        
    return df