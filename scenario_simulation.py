# -*- coding: utf-8 -*-
"""
Created on Fri Apr 25 15:42:23 2025

@author: enls0001
"""

"""
Description...
"""


class Scenario:
    def __init__(self, name, biogas, gas, el, carbon, distance, time, conversion, distribution, end_use):
        """
        Description...

        Parameters
        ----------
        name : TYPE
            DESCRIPTION.
        biogas : TYPE
            DESCRIPTION.
        gas : TYPE
            DESCRIPTION.
        el : TYPE
            DESCRIPTION.
        carbon : TYPE
            DESCRIPTION.
        distance : TYPE
            DESCRIPTION.
        time : TYPE
            DESCRIPTION.
        conversion : TYPE
            DESCRIPTION.
        distribution : TYPE
            DESCRIPTION.
        end_use : TYPE
            DESCRIPTION.

        Returns
        -------
        None.

        """
        # Definition
        self.name = name
        self.biogas = biogas
        self.gas = gas
        self.el = el
        self.carbon = carbon
        self.distance = distance
        self.time = time
        # Pathways
        self.conversion = conversion
        self.distribution = distribution
        self.end_use = end_use
        

    def describe(self):
        return f"{self.name}: Biogas: {self.biogas}, Gas infrastructure: {self.gas}, Electricity: {self.el}, Carbon: {self.carbon}, Distance: {self.distance}, Time: {self.time}"

    
    # Define functions for calculating what is now in "pathways_v1"
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    