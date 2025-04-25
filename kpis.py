# -*- coding: utf-8 -*-
"""
Created on Thu Apr 24 12:44:19 2025

@author: enls0001
"""

"""
Script containing key performance indicator (KPI) calculations.
"""


def lcoe(energy, capex, opex, income, lt, dr):
    """
    Calculates the levelized cost of energy

    Parameters
    ----------
    energy : TYPE
        DESCRIPTION.
    capex : TYPE
        DESCRIPTION.
    opex : TYPE
        DESCRIPTION.
    lifetime : TYPE
        DESCRIPTION.
    discount : TYPE
        DESCRIPTION.

    Returns
    -------
    None.

    """
    op = 0
    en = 0
    for i in range(1,lt+1):
        op += (opex - income) / ((1+dr)**i)
        en += energy / ((1+dr)**i)
    lcoe = (capex + op) / en
    
    return lcoe
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    