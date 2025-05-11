# -*- coding: utf-8 -*-
"""
Created on Fri Apr 25 15:42:23 2025

@author: enls0001
"""

"""
Description...
"""

import pathways as paths



class Carbon():
    """
    Description...
    """
    
    
    def __init__(self, scenario):
        """
        Class containing carbon scenario parameters (and later modelling?)
        
        Comments:
            - Could be more specific for different technologies?
            - Clarify CCS vs. CCU cases (if included)

        Parameters
        ----------
        scenario : str
            DESCRIPTION.

        Returns
        -------
        None.

        """
        # Carbon infrastructure
        if scenario == "low":
            # Gaseous
            self.co2_value = 100 # [€/tCO2]
            self.co2_chain_leakage = 0.01
            self.co2_cdr_cost = 70 # [€/tCO2]
            self.co2_ems = 0 # [tCO2/tCO2eq]
            # Solid
            self.mpc_value = self.co2_value * 44/12 # [€/tMPC]
            self.mpc_chain_leakage = 0.1
            self.mpc_cdr_cost = 10 # [€/tMPC] 
            self.mpc_ems = 0 # [tCO2/tMPC]
        elif scenario == "hgh":
            # Gaseous
            self.co2_value = 200 # [€/tCO2]
            self.co2_chain_leakage = 0.01
            self.co2_cdr_cost = 50 # [€/tCO2]
            self.co2_ems = 0 # [tCO2/tCO2eq]
            # Solid
            self.mpc_value = self.co2_value * 44/12 # [€/tMPC]
            self.mpc_chain_leakage = 0.1
            self.mpc_cdr_cost = 10 # [€/tMPC]
            self.mpc_ems = 0 # [tCO2/tMPC]



class Scenario():
    """
    Description...
    
    Attributes
    ----------
    
    
    Returns
    -------
    None
    
    """
    # Class attributes (general parameters)
    
    # Biogas
    bg_flh = 8000 # [hrs/yr]
    bg_co2_frac = 0.37

    # Emissions
    bg_ems = 50 # [kgCO2eq/MWh]
    diesel_ems = 2.7 # [kgCO2eq/l]

    # Techno-economics
    lifetime = 20 # [years]
    discount = 8 # [%]
    
    # Biogas storage
    bg_st_capex_cost = 7500 # [€/t] (biogas or biomethane?)
    bg_st_opex_fix = 2 # [% of CAPEX]
    
    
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
        self.biogas_scen = biogas
        self.gas_scen = gas
        self.el_scen = el
        self.carbon_scen = carbon
        self.distance_scen = distance
        self.time_scen = time
        self.full_scenario = name+'_'+biogas+'_'+gas+'_'+el+'_'+carbon+'_'+distance+'_'+time
        # Pathways
        self.conversion = conversion
        self.distribution = distribution
        self.end_use = end_use
        

    def describe(self):
        return f"{self.name}: Biogas: {self.biogas_scen}, Gas infrastructure: {self.gas_scen}, Electricity: {self.el_scen}, Carbon: {self.carbon_scen}, Distance: {self.distance_scen}, Time: {self.time_scen}"

    
    # Define functions for calculating what is now in "pathways_v1"
    def analysis(self):
        """
        Function for initiating pathway performance calculations.
        
        Comments:
            - Need to include "Time" if it is supposed to impact parameters!

        Returns
        -------
        None.

        """
        # Define scenario-specific parameters (COULD BE INDIVIDUAL CLASSES WITHIN DICTIONARY IN THIS SCRIPT?)
        # Biogas
        if self.biogas_scen == "sml":
            self.bg_size = 250 # [Nm3/h]
            self.bg_ch4_hr = self.bg_size * (1-self.bg_co2_frac) / 0.0224 # [mol/h]
            self.bg_co2_hr = self.bg_size * self.bg_co2_frac / 0.0224 # [mol/h]
            self.bg_ch4_yr = self.bg_ch4_hr * self.bg_flh * 16 / 1000 # [kg/yr]
            self.bg_co2_yr = self.bg_co2_hr * self.bg_flh * 44 / 1000 # [kg/yr]
            self.bg_price = 75 # [€/MWh]
        elif self.biogas_scen == "lrg":
            self.bg_size = 1500 # [Nm3/h]
            self.bg_ch4_hr = self.bg_size * (1-self.bg_co2_frac) / 0.0224 # [mol/h]
            self.bg_co2_hr = self.bg_size * self.bg_co2_frac / 0.0224 # [mol/h]
            self.bg_ch4_yr = self.bg_ch4_hr * self.bg_flh * 16 / 1000 # [kg/yr]
            self.bg_co2_yr = self.bg_co2_hr * self.bg_flh * 44 / 1000 # [kg/yr]
            self.bg_price = 50 # [€/MWh]
            
        # Gas infrastructure
        if self.gas_scen == "ch4":
            a=0
            # Could also include values for CAPEX estimation, e.g. regarding technology deployment?
        elif self.gas_scen == "h2":
            a=0
    
        # Electricity system (CONSIDER WHEN/IF BIOGAS STORAGE MAKES SENSE)
        if self.el_scen == "li":
            self.el_price = 60 # [€/MWh]
            self.el_ems = 30 # [kgCO2eq/MWh]
            self.flh = self.bg_flh # [hrs/yr]
            self.bg_st_days = 0 # [days]
        elif self.el_scen == "hi":
            self.el_price = 30 # [€/MWh]
            self.el_ems = 30 # [kgCO2eq/MWh]
            self.flh = 4000 # [hrs/yr]
            self.bg_st_days = 5 # [days]
            
        # Carbon infrastructure (Could be more specific for different technologies?)
        self.carbon = Carbon(self.carbon_scen)
        # if self.carbon == "low":
        #     # Gaseous
        #     self.co2_value = 100 # [€/tCO2]
        #     self.co2_chain_leakage = 0.01
        #     self.co2_cdr_cost = 70 # [€/tCO2]
        #     # Solid
        #     self.mpc_value = self.co2_value * 44/12 # [€/tMPC]
        #     self.mpc_chain_leakage = 0.1
        #     self.mpc_cdr_cost = 10 # [€/tMPC]            
        # elif self.carbon == "hgh":
        #     # Gaseous
        #     self.co2_value = 200 # [€/tCO2]
        #     self.co2_chain_leakage = 0.01
        #     self.co2_cdr_cost = 50 # [€/tCO2]
        #     # Solid
        #     self.mpc_value = self.co2_value * 44/12 # [€/tMPC]
        #     self.mpc_chain_leakage = 0.1
        #     self.mpc_cdr_cost = 10 # [€/tMPC] 
    
        # Distance (currently not using distances directly)
        if self.distance_scen == "ons":
            self.distr_dist = 0 # [km]
        elif self.distance_scen == "srt":
            self.distr_dist = 50 # [km]
        elif self.distance_scen == "lng":
            self.distr_dist = 300 # [km]
    
        # Time
        if self.time_scen == "st":
            self.years = 0 # [years] Years into the future
        elif self.time_scen == "mt":
            self.years = 10 # [years]
        elif self.time_scen == "lt":
            self.years = 25 # [years]
            
        
        # Create conversion technologies
        self.conversions = {}
        for conv in self.conversion:
            # Biogas upgrading
            if 'upgr' in conv:
                upgr_tech = conv.split('_')[1] # What upgrading technology?
                self.conversions[conv] = paths.Upgrading(upgr_tech)
            # Methanation
            elif 'meth' in conv:
                meth_tech = conv.split('_')[1] # What methanation technology?
                meth_co2 = conv.split('_')[2] # What CO2 source?
                meth_elz = conv.split('_')[3] # What electrolyzer?
                self.conversions[conv] = paths.Methanation(meth_tech, meth_co2, meth_elz)
            # SMR
            elif 'smr' in conv:
                smr_tech = conv.split('_')[1] # What SMR technology?
                smr_gas = conv.split('_')[2] # What concept (upgraded biogas or not)?
                self.conversions[conv] = paths.Reforming(smr_tech, smr_gas)
            # Methane pyrolysis
            elif 'mp' in conv:
                mp_tech = conv.split('_')[1] # What MP technology?
                self.conversions[conv] = paths.Pyrolysis(mp_tech)
                
            
        # Create distribution technologies
        self.distributions = {}
        for dist in self.distribution: # THIS COULD BE BASED ON GAS SCENARIO INSTEAD
            # Liquefied road distribution
            if 'road' in dist:
                road_tech = dist.split('_')[1]
                self.distributions[dist] = paths.Road(road_tech, self.distance_scen)
            # Compressed gas distribution
            
            # Gas grid distribution
            
            # On-site use
            
            
        # Create end-uses
        self.end_uses = {}
        for use in self.end_use:
            # Heavy-duty road transport
            if 'hdr' in use:
                self.end_uses[use] = paths.Trucks()
            # Maritime transport
            
            # Etc...
                        
        
        self.pathways = {}
        # Calculate pathway cost and climate impact (consider what data to save in dictionary)
        for conv in self.conversions:
            for dist in self.distributions:
                for use in self.end_uses:
                    # Simulate conversion system operation
                    self.conversions[conv].operation(self.flh, self.bg_flh, self.bg_size, self.bg_ch4_hr, self.bg_co2_hr)            
                    # Calculate conversion cost
                    self.conversions[conv].economics(self.el_price, self.bg_price, self.bg_st_days, self.bg_st_capex_cost, self.bg_st_opex_fix, self.lifetime, self.discount, self.carbon)
                    # Calculate conversion climate impact
                    self.conversions[conv].emissions(self.el_ems, self.bg_ems, self.carbon)
                    # Calculate distribution cost
                    self.distributions[dist].economics(self.conversions[conv].gas_type, self.flh, self.bg_flh, self.conversions[conv].gas_hr, self.conversions[conv].gas_yr, self.el_price, self.lifetime, self.discount)
                    # Calculate distribution climate impact
                    self.distributions[dist].emissions()
                    # Calculate end-use cost (not implemented)
                    use_lcoe = 0
                    # Calculate end-use climate impact
                    use_nci = 0
                    # Calculate total LCOE and NCI
                    total_lcoe = self.conversions[conv].prod_lcoe + self.distributions[dist].dist_lcoe
                    total_nci =  self.conversions[conv].prod_nci + self.distributions[dist].dist_nci
                    # Calculate carbon abatement cost for end use
                    self.end_uses[use].carbon_abatement(self.conversions[conv].gas_type, total_lcoe, total_nci, self.diesel_ems)
                
                    pathway = f"{conv}__{dist}"
                    self.pathways[pathway] = {
                        'CAC': self.end_uses[use].cac,
                        'Cost change': self.end_uses[use].d_cost,
                        'CI reduction': self.end_uses[use].d_ems,
                        'LCOE': total_lcoe,
                        'LCOE conv': self.conversions[conv].prod_lcoe,
                        'LCOE dist': self.distributions[dist].dist_lcoe,
                        'LCOE use': use_lcoe,
                        'NCI' : total_nci,
                        'NCI conv': self.conversions[conv].prod_nci,
                        'NCI dist': self.distributions[dist].dist_nci,
                        'NCI use': use_nci
                    }
        

        
        
                






     

                    


                    
        
        
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    