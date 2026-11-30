# -*- coding: utf-8 -*-
"""
Created on Fri Apr 25 15:42:23 2025

@author: enls0001
"""

"""
Description...
"""

import pathways as paths
import kpis as kpi
import copy
import pandas as pd
import numpy as np


class Biogas():
    """
    Description...
    """
    # Class attributes
    bg_flh = 8000
    bg_co2_frac = 0.4

    
    def __init__(self, scenario, time):
        """
        Class containing biogas scenario parameters (and later modelling?)

        Parameters
        ----------
        scenario : str
            DESCRIPTION.

        Returns
        -------
        None.

        """
        # Carbon infrastructure
        if scenario == "sml":
            if time == 'st':
                self.bg_size = 250 # [Nm3/h]
                self.bg_ch4_hr = self.bg_size * (1-self.bg_co2_frac) / 0.0224 # [mol/h]
                self.bg_co2_hr = self.bg_size * self.bg_co2_frac / 0.0224 # [mol/h]
                self.bg_ch4_yr = self.bg_ch4_hr * self.bg_flh * 16 / 1000 # [kg/yr]
                self.bg_co2_yr = self.bg_co2_hr * self.bg_flh * 44 / 1000 # [kg/yr]
                self.price = 60 # [€/MWh]
                self.ems = 50 # [kgCO2eq/MWh]
            elif time == 'lt':
                self.bg_size = 250 # [Nm3/h]
                self.bg_ch4_hr = self.bg_size * (1-self.bg_co2_frac) / 0.0224 # [mol/h]
                self.bg_co2_hr = self.bg_size * self.bg_co2_frac / 0.0224 # [mol/h]
                self.bg_ch4_yr = self.bg_ch4_hr * self.bg_flh * 16 / 1000 # [kg/yr]
                self.bg_co2_yr = self.bg_co2_hr * self.bg_flh * 44 / 1000 # [kg/yr]
                self.price = 60 # [€/MWh]
                self.ems = 50 # [kgCO2eq/MWh]
        elif scenario == "lrg":
            if time == 'st':
                self.bg_size = 1500 # [Nm3/h]
                self.bg_ch4_hr = self.bg_size * (1-self.bg_co2_frac) / 0.0224 # [mol/h]
                self.bg_co2_hr = self.bg_size * self.bg_co2_frac / 0.0224 # [mol/h]
                self.bg_ch4_yr = self.bg_ch4_hr * self.bg_flh * 16 / 1000 # [kg/yr]
                self.bg_co2_yr = self.bg_co2_hr * self.bg_flh * 44 / 1000 # [kg/yr]
                self.price = 60 # [€/MWh]
                self.ems = 50 # [kgCO2eq/MWh]
            elif time == 'lt':
                self.bg_size = 1500 # [Nm3/h]
                self.bg_ch4_hr = self.bg_size * (1-self.bg_co2_frac) / 0.0224 # [mol/h]
                self.bg_co2_hr = self.bg_size * self.bg_co2_frac / 0.0224 # [mol/h]
                self.bg_ch4_yr = self.bg_ch4_hr * self.bg_flh * 16 / 1000 # [kg/yr]
                self.bg_co2_yr = self.bg_co2_hr * self.bg_flh * 44 / 1000 # [kg/yr]
                self.price = 60 # [€/MWh]
                self.ems = 50 # [kgCO2eq/MWh]
        
        # Biogas storage (short- and long-term?)
        self.bg_st_capex_cost = 7500 # [€/t] (biogas or biomethane?)
        self.bg_st_opex_fix = 2 # [% of CAPEX]


class Carbon():
    """
    Description...
    """
    
    
    def __init__(self, scenario, time):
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
            if time == 'st':
                # Gaseous
                self.co2_value = 150 # [€/tCO2]
                self.co2_chain_leakage = 0.01
                self.co2_cdr_cost = 160 # [€/tCO2]
                self.co2_cdr_cost_use = 160 # [€/tCO2]
                self.co2_ems = 0.055 # [tCO2/tCO2eq]
                self.co2_ems_use = 0.055 # [tCO2/tCO2eq]
                # Solid
                self.mpc_value = self.co2_value * 44/12 # [€/tMPC]
                self.mpc_chain_leakage = 0.1 # Assuming soil storage
                self.mpc_cdr_cost = 45 # [€/tMPC] 
                self.mpc_ems = 0.025 # [tCO2/tMPC]
            elif time == 'lt':
                # Gaseous
                self.co2_value = 150 # [€/tCO2]
                self.co2_chain_leakage = 0.01
                self.co2_cdr_cost = 100 # [€/tCO2]
                self.co2_cdr_cost_use = 100 # [€/tCO2]
                self.co2_ems = 0.055 # [tCO2/tCO2eq]
                self.co2_ems_use = 0.055 # [tCO2/tCO2eq]
                # Solid
                self.mpc_value = self.co2_value * 44/12 # [€/tMPC]
                self.mpc_chain_leakage = 0.1 # Assuming soil storage
                self.mpc_cdr_cost = 45 # [€/tMPC] 
                self.mpc_ems = 0.025 # [tCO2/tMPC]
        elif scenario == "hgh":
            if time == 'st':
                # Gaseous
                self.co2_value = 200 # [€/tCO2]
                self.co2_chain_leakage = 0.01
                self.co2_cdr_cost = 160 # [€/tCO2]
                self.co2_cdr_cost_use = 150 # [€/tCO2]
                self.co2_ems = 0.055 # [tCO2/tCO2eq]
                self.co2_ems_use = 0.055 # [tCO2/tCO2eq]
                # Solid
                self.mpc_value = self.co2_value * 44/12 # [€/tMPC]
                self.mpc_chain_leakage = 0.1 # Assuming soil storage
                self.mpc_cdr_cost = 45 # [€/tMPC]
                self.mpc_ems = 0.025 # [tCO2/tMPC]
            if time == 'lt':
                # Gaseous
                self.co2_value = 200 # [€/tCO2]
                self.co2_chain_leakage = 0.01
                self.co2_cdr_cost = 100 # [€/tCO2]
                self.co2_cdr_cost_use = 80 # [€/tCO2]
                self.co2_ems = 0.045 # [tCO2/tCO2eq]
                self.co2_ems_use = 0.045 # [tCO2/tCO2eq]
                # Solid
                self.mpc_value = self.co2_value * 44/12 # [€/tMPC]
                self.mpc_chain_leakage = 0.1 # Assuming soil storage
                self.mpc_cdr_cost = 40 # [€/tMPC]
                self.mpc_ems = 0.01 # [tCO2/tMPC]
            

class Electricity():
    """
    Description...
    
    Comments:
        - Consider including payment for balancing services?
    """
    
    def __init__(self, scenario, bg_flh, time):
        """
        Class containing electricity system scenario parameters.

        Parameters
        ----------
        scenario : str
            DESCRIPTION.

        Returns
        -------
        None.

        """
        # Electricity system (CONSIDER WHEN/IF BIOGAS STORAGE MAKES SENSE)
        if scenario == "li":
            if time == 'st':
                self.price_flex = 30 # [€/MWh]
                self.price_base = 50 # [€/MWh] Price for non-flexible end-use
                self.price_balance = 0 # [€/MWx?] Payment for balancing services
                self.ems = 25 # [kgCO2eq/MWh]
                self.flh_flex = 4000 # [hrs/yr]
                self.bg_st_days_base = 0 # [days]
                self.bg_st_days_flex = 5 # [days]
            elif time == 'lt':
                self.price_flex = 30 # [€/MWh]
                self.price_base = 50 # [€/MWh] Price for non-flexible end-use
                self.price_balance = 0 # [€/MWx?] Payment for balancing services
                self.ems = 25 # [kgCO2eq/MWh]
                self.flh_flex = 4000 # [hrs/yr]
                self.bg_st_days_base = 0 # [days]
                self.bg_st_days_flex = 5 # [days]
        elif scenario == "hi":
            if time == 'st':
                self.price_flex = 30 # [€/MWh]
                self.price_base = 50 # [€/MWh] Price for non-flexible end-use
                self.price_balance = 0 # [€/MWx?] Payment for balancing services
                self.ems = 25 # [kgCO2eq/MWh]
                self.flh_flex = 4000 # [hrs/yr]
                self.bg_st_days_base = 0 # [days]
                self.bg_st_days_flex = 5 # [days]
            elif time == 'lt':
                self.price_flex = 30 # [€/MWh]
                self.price_base = 50 # [€/MWh] Price for non-flexible end-use
                self.price_balance = 0 # [€/MWx?] Payment for balancing services
                self.ems = 25 # [kgCO2eq/MWh]
                self.flh_flex = 4000 # [hrs/yr]
                self.bg_st_days_base = 0 # [days]
                self.bg_st_days_flex = 5 # [days]
            

class Gas():
    """
    Description
    """
    
    def __init__(self, scenario):
        """
        Class containing gas infrastructure scenario parameters (not implemented).
        
        Comments:
            - Could also include values for CAPEX estimation if using learning rates, e.g. regarding technology deployment?
            - Could implement something for using methane as a hydrogen carrier? But maybe this happens in 
        
        Parameters
        ----------
        scenario : str
            DESCRIPTION.

        Returns
        -------
        None.

        """
        if scenario == "ch4":
            # Included distribution technologies in methane scenario
            self.scen = 'ch4'
            self.ch4_dist = ['grid_ext']
            self.h2_dist = ['road_cmp']
        elif scenario == "h2":
            # Included distribution technologies in hydrogen scenario
            self.scen = 'h2'
            self.ch4_dist = ['road_liq']
            self.h2_dist = ['grid_ext']
        elif scenario == "nan":
            # Included distribution technologies in no grid scenario
            self.scen = 'nan'
            self.ch4_dist = ['road_liq']
            self.h2_dist = ['road_cmp']
            
            
class Distribution():
    """
    Description
    """
    
    def __init__(self, scenario):
        """
        Class containing distribution distance scenario parameters (not used, could maybe be combined with Gas).

        Parameters
        ----------
        scenario : str
            DESCRIPTION.

        Returns
        -------
        None.

        """
        self.scenario = scenario
        if scenario == "ons":
            self.distance = 0 # [km]
        elif scenario == "srt":
            self.distance = 100 # [km]
        elif scenario == "lng":
            self.distance = 300 # [km]
            
            
class Time():
    """
    Description
    """
    
    def __init__(self, scenario):
        """
        Class containing time-horizon scenario parameters.
        Sets techno-economic parameter values.

        Parameters
        ----------
        scenario : str
            DESCRIPTION.

        Returns
        -------
        None.

        """
        if scenario == "st":
            self.years = 0 # [years] Years into the future
        elif scenario == "mt":
            self.years = 10 # [years]
        elif scenario == "lt":
            self.years = 25 # [years]
            

class DAC():
    """
    Description...
    """
    
    def __init__(self, time):
        """
        Class containing direct air capture parameters.
        
        Comments:
            - Electricity consumption not implemented

        Parameters
        ----------
        time : TYPE
            DESCRIPTION.

        Returns
        -------
        None.

        """
        if time == 'st':
            self.cost = 100 # [€/tCO2]
            self.el = 0 # [kWh/tCO2]
        elif time == 'lt':
            self.cost = 200 # [€/tCO2]
            self.el = 0 # [kWh/tCO2]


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
    # Techno-economics
    lifetime = 25 # [years]
    discount = 8 # [%]
    
    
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

    
    def analysis(self, cac_mode):
        """
        Function for initiating pathway performance calculations.
        
        Parameters
        ----------
        cac_mode : str
            Sets how carbon abatement cost is calculated, either assuming existing infrastructure (opex) or assuming new infrastructure must be constructed depending on gas scenario (capex)

        Returns
        -------
        None.

        """
        # Define scenario-specific parameters
        self.time = Time(self.time_scen) # Time horizon 
        self.biogas = Biogas(self.biogas_scen, self.time_scen) # Biogas system
        self.gas = Gas(self.gas_scen) # Gas infrastructure
        self.electricity = Electricity(self.el_scen, self.biogas.bg_flh, self.time_scen) # Electricity system (could be both intermittency and overall price level, if the latter is not implicit in future?)
        self.carbon = Carbon(self.carbon_scen, self.time_scen) # Carbon infrastructure (Could be more specific for different technologies?)
        self.gas_distribution = Distribution(self.distance_scen) # Distance (currently not using distances directly, could be combined with gas infrastructure)
        # self.techno_economics = TechnoEconomics(time_scen) (This could replace the time class if not used for anything else)
        # Define auxiliary technologies
        self.dac = DAC(self.time_scen)
        # self.cdr = CDR(self.time_scen) (maybe Carbon class is enough?)
        
        # Create conversion technologies
        self.conversions = {}
        for conv in self.conversion:
            # Biogas upgrading
            if 'upgr' in conv:
                upgr_tech = conv.split('_')[1] # What upgrading technology?
                upgr_mode = conv.split('_')[2] # What operational mode?
                self.conversions[conv] = paths.Upgrading(upgr_tech, upgr_mode, self.time_scen)
            # Methanation
            elif 'meth' in conv:
                meth_tech = conv.split('_')[1] # What methanation technology?
                meth_co2 = conv.split('_')[2] # What CO2 source?
                meth_elz = conv.split('_')[3] # What electrolyzer?
                meth_mode = conv.split('_')[4] # What operational mode?
                self.conversions[conv] = paths.Methanation(meth_tech, meth_co2, meth_elz, meth_mode, self.time_scen, self.dac)
            # SMR
            elif 'smr' in conv:
                smr_tech = conv.split('_')[1] # What SMR technology?
                smr_gas = conv.split('_')[2] # What concept (upgraded biogas or not)?
                smr_mode = conv.split('_')[3] # What operational mode?
                self.conversions[conv] = paths.Reforming(smr_tech, smr_gas, smr_mode, self.time_scen)
            # Methane pyrolysis
            elif 'mp' in conv:
                mp_tech = conv.split('_')[1] # What MP technology?
                mp_mode = conv.split('_')[2] # What operational mode?
                self.conversions[conv] = paths.Pyrolysis(mp_tech, mp_mode, self.time_scen)
            # Electrolysis
            elif 'elz' in conv and 'meth' not in conv:
                elz_tech = conv.split('_')[1] # What electrolyzer technology?
                elz_mode = conv.split('_')[2] # What operational mode?
                self.conversions[conv] = paths.Electrolysis(elz_tech, elz_mode, self.time_scen)
                
            
        # PUT FLEXIBILITY MODE(?) IN DISTRIBUTION BASED ON CONVERSION (HOW?)
        # Create distribution technologies (based on pathway or gas scenario)
        self.distributions = {}
        # if 
        for dist in self.distribution:
            # Road distribution
            if 'road' in dist:
                road_tech = dist.split('_')[1]
                self.distributions[dist] = paths.Road(road_tech, self.gas_distribution, self.time_scen)            
            # Gas grid distribution
            if 'grid' in dist:
                grid_tech = dist.split('_')[1]
                self.distributions[dist] = paths.Grid(grid_tech, self.gas_distribution, self.time_scen) 
            
            
        # Create end-uses (Gas infrastructure could be relevant to implement into end-uses, e.g. CH4- or H2-based processes. Or should we simply assume that both options exist regardless?)
        self.end_uses = {}
        for use in self.end_use:
            # Heavy-duty road transport (assuming gaseous H2)
            if 'hdr' in use:
                self.end_uses[use] = paths.Trucks(self.time_scen, self.gas_scen, self.electricity, cac_mode)
            # Maritime transport
            if 'shp' in use:
                self.end_uses[use] = paths.Shipping(self.time_scen, self.gas_scen, cac_mode)
            # Steel
            if 'stl' in use:
                if 'ccs' in use:
                    self.end_uses[use] = paths.Steel(self.gas_scen, cac_mode, use_ccs='yes') 
                else:
                    self.end_uses[use] = paths.Steel(self.gas_scen, cac_mode, use_ccs='no')  
            # Ammonia
            if 'nh3' in use:
                if 'ccs' in use:
                    self.end_uses[use] = paths.Ammonia(self.time_scen, self.electricity, self.gas_scen, cac_mode, use_ccs='yes') 
                else:
                    self.end_uses[use] = paths.Ammonia(self.time_scen, self.electricity, self.gas_scen, cac_mode, use_ccs='no')   
            # Methanol
            if 'meoh' in use:
                if 'ccs' in use:
                    self.end_uses[use] = paths.Methanol(self.time_scen, self.electricity, self.dac, self.gas_scen, cac_mode, use_ccs='yes')
                else:
                    self.end_uses[use] = paths.Methanol(self.time_scen, self.electricity, self.dac, self.gas_scen, cac_mode, use_ccs='no')
            # Industrial heating
            # if 'ht' in use:
                # self.end_uses[use] = paths.Heating(self.time_scen, self.gas_scen, cac_mode)  
            # Electricity generation
            if 'pow' in use:
                if 'ccs' in use:
                    self.end_uses[use] = paths.Power(self.time_scen, self.gas_scen, cac_mode, use_ccs='yes')
                else:
                    self.end_uses[use] = paths.Power(self.time_scen, self.gas_scen, cac_mode, use_ccs='no')
            # Combined heat and power generation
            if 'chp' in use:
                if 'ccs' in use:
                    self.end_uses[use] = paths.CHP(self.time_scen, self.gas_scen, self.carbon, cac_mode, use_ccs='yes')
                else:
                    self.end_uses[use] = paths.CHP(self.time_scen, self.gas_scen, self.carbon, cac_mode, use_ccs='no')

        
        # Create alternative low-carbon technologies
        self.alternatives = {}
        # Electrolytic hydrogen (large-scale, on-site?)
        self.alternatives['elz_h2'] = paths.Electrolysis(tech='pem', mode='alt', time=self.time_scen) # Create alternative class instance
        self.alternatives['elz_h2'].operation(self.electricity, self.biogas) # Simulate operation
        self.alternatives['elz_h2'].economics(self.lifetime, self.discount, self.carbon) # Calculate conversion cost
        self.alternatives['elz_h2'].emissions(self.electricity.ems, self.carbon) # Calculate conversion climate impact
        # E-methane based on electrolytic hydrogen, catalytic methanation and direct air capture
        self.alternatives['e-ch4'] = paths.Methanation(tech='cat', co2='dac', elz='pem', mode='alt', time=self.time_scen, dac=self.dac)                        
        self.alternatives['e-ch4'].operation(self.electricity, self.biogas) # Simulate operation
        self.alternatives['e-ch4'].economics(self.lifetime, self.discount, self.carbon) # Calculate conversion cost
        self.alternatives['e-ch4'].emissions(self.electricity.ems, self.carbon) # Calculate conversion climate impact


        # Calculate pathway cost and climate impact
        self.pathways = {}
        for conv_name, conv_cls in self.conversions.items():
            for dist_name, dist_cls in self.distributions.items():
                for use_name, use_cls in self.end_uses.items():
                    # Create dataframe for storing process data
                    supply_chain = pd.DataFrame
                    # Skip infeasible pathway combinations
                    if conv_cls.gas_type == 'ch4' and dist_name == 'grid_ref': # Refurbished methane grid not investigated
                        continue
                    # Skip distribution pathways due to gas scenario
                    if conv_cls.gas_type == 'ch4' and dist_name not in self.gas.ch4_dist:
                        continue
                    elif conv_cls.gas_type == 'h2' and dist_name not in self.gas.h2_dist:
                        continue
                    # Create a copy of distribution class for the specific pathway
                    pw_conv = copy.deepcopy(conv_cls)
                    # Simulate conversion system operation
                    pw_conv.operation(self.electricity, self.biogas)
                    # Calculate conversion cost
                    pw_conv.economics(self.lifetime, self.discount, self.carbon)
                    # Calculate conversion climate impact
                    pw_conv.emissions(self.electricity.ems, self.carbon)
                    # Create a copy of distribution class for the specific pathway
                    pw_dist = copy.deepcopy(dist_cls)
                    # Calculate distribution cost
                    pw_dist.economics(pw_conv.gas_type, pw_conv.mode, pw_conv.gas_hr, pw_conv.gas_yr, self.electricity.price_base, self.biogas.bg_flh, self.electricity.flh_flex, pw_conv.p_out, self.lifetime, self.discount, pw_conv.bg_energy_factor)
                    # Calculate distribution climate impact
                    pw_dist.emissions(self.electricity.ems, self.biogas)
                    # Create a copy of distribution class for the specific pathway
                    pw_use = copy.deepcopy(use_cls)
                    # Calculate end-use cost (not implemented, could be used if we need storage etc. due to electricity/gas scenarios)
                    use_lcoe = 0
                    use_npc = 0
                    # pw_use.economics(pw_conv.gas_type)
                    # Calculate end-use climate impact
                    use_nci = 0
                    use_nci_life = 0
                    # Calculate distributed LCOE, NCI, NPC and lifetime NCI
                    """ Recalculate total GHG savings with new method to be sure """
                    deli_lcoe = pw_conv.prod_lcoe + pw_dist.dist_lcoe
                    deli_nci =  pw_conv.prod_nci + pw_dist.dist_nci  
                    deli_npc = pw_conv.prod_npc + pw_dist.dist_npc
                    deli_nci_life = pw_conv.prod_nci_life + pw_dist.dist_nci_life
                    deli_bcmp_prod = pw_conv.bcmp_prod + pw_dist.bcmp_prod
                    # Calculate carbon abatement cost for end use and substitution cost for alternative low-carbon pathway
                    test_gas = pw_conv.gas_yr
                    pw_use.carbon_abatement(pw_conv.gas_type, deli_lcoe, deli_nci, pw_conv.bg_eff, deli_npc, deli_nci_life, pw_conv.gas_yr, self.lifetime, self.electricity.price_base, pw_dist.p_o, self.carbon)
                    total_lcoe = deli_lcoe
                    total_nci =  deli_nci
                    total_npc = pw_use.tot_npc
                    total_nci_life = deli_nci_life
                    total_bcmp_prod = deli_bcmp_prod
                    e_pw, e_bd, __, __, __ = kpi.pw_eff(bg_in=self.biogas.bg_ch4_yr*13.9, g_ot=pw_conv.gas_yr_en, c_el=pw_conv.el_cons_yr, c_ht=pw_conv.ht_cons_yr, d_el=pw_dist.el_cons_yr, d_fl=pw_dist.fuel_cons_yr, u_el=pw_use.el_yr, service=pw_use.service, use=use_name)
                    # Store initial process data
                    sc_data = kpi.supplychain(pw_conv, pw_dist, pw_use)
                    # Run alternatives
                    pw_use.competitiveness(self.alternatives, pw_conv.bg_energy_factor)
                    # Store pathway data
                    pathway = f"{conv_name}__{dist_name}__{use_name}"
                    self.pathways[pathway] = {
                        'LCOE': total_lcoe,
                        'SC data': sc_data,
                        'LCOX': pw_use.pw_lcox,
                        'NPC deli': deli_npc,
                        'NPC total': pw_use.pw_npc,
                        'NPC ref': pw_use.pw_ref_npc,
                        'NPC diff': pw_use.pw_npc - pw_use.pw_ref_npc,
                        'NPC breakdown % (low)': np.round((np.array([pw_conv.prod_npc_bg, pw_conv.prod_npc_tech, pw_dist.dist_npc-pw_dist.dist_npc_el, pw_use.pw_use_capex, pw_conv.prod_npc_cdr+pw_use.pw_tot_cdr_cost, pw_conv.prod_npc_el+pw_dist.dist_npc_el+pw_use.pw_tot_el_cost, pw_conv.prod_npc_bp, pw_use.pw_tot_co2_cost, pw_conv.prod_npc_co2-pw_use.pw_tot_co2_income]) / (pw_conv.prod_npc_bg+pw_conv.prod_npc_tech+pw_dist.dist_npc+pw_use.pw_use_capex+pw_conv.prod_npc_cdr+pw_use.pw_tot_cdr_cost+pw_conv.prod_npc_el+pw_use.pw_tot_el_cost) * 100), 2), #[Biogas, conversion tech, distribution (non-el), use CAPEX, CDR, el, O2, CO2 purchase] #pw_use.pw_npc_breakdown,
                        'NPC breakdown % (high)': np.round((np.array([pw_conv.prod_npc_bg, pw_conv.prod_npc_tech, pw_dist.dist_npc-pw_dist.dist_npc_el, pw_use.pw_use_capex, pw_conv.prod_npc_cdr+pw_use.pw_tot_cdr_cost, (pw_conv.prod_npc_el+pw_dist.dist_npc_el+pw_use.pw_tot_el_cost)*2, pw_conv.prod_npc_bp, pw_use.pw_tot_co2_cost, (pw_conv.prod_npc_co2-pw_use.pw_tot_co2_income)*2]) / (pw_conv.prod_npc_bg+pw_conv.prod_npc_tech+pw_dist.dist_npc-pw_dist.dist_npc_el+pw_use.pw_use_capex+pw_conv.prod_npc_cdr+pw_use.pw_tot_cdr_cost+((pw_conv.prod_npc_el+pw_dist.dist_npc_el+pw_use.pw_tot_el_cost)*2)) * 100), 2), #[Biogas, conversion tech, distribution (non-el), use CAPEX, CDR, el, O2, CO2 purchase] #pw_use.pw_npc_breakdown,
                        'NPC breakdown MWh (low)': np.round((np.array([pw_conv.prod_npc_bg, pw_conv.prod_npc_tech, pw_dist.dist_npc-pw_dist.dist_npc_el, pw_use.pw_use_capex, pw_conv.prod_npc_cdr+pw_use.pw_tot_cdr_cost, pw_conv.prod_npc_el+pw_dist.dist_npc_el+pw_use.pw_tot_el_cost, pw_conv.prod_npc_bp, pw_use.pw_tot_co2_cost, pw_conv.prod_npc_co2-pw_use.pw_tot_co2_income]) * pw_conv.bg_energy_factor), 2), #[Biogas, conversion tech, distribution (non-el), use CAPEX, CDR, el, O2, CO2 purchase] #pw_use.pw_npc_breakdown,
                        'NPC breakdown MWh (high)': np.round((np.array([pw_conv.prod_npc_bg, pw_conv.prod_npc_tech, pw_dist.dist_npc-pw_dist.dist_npc_el, pw_use.pw_use_capex, pw_conv.prod_npc_cdr+pw_use.pw_tot_cdr_cost, (pw_conv.prod_npc_el+pw_dist.dist_npc_el+pw_use.pw_tot_el_cost)*2, pw_conv.prod_npc_bp, pw_use.pw_tot_co2_cost, (pw_conv.prod_npc_co2-pw_use.pw_tot_co2_income)*2]) * pw_conv.bg_energy_factor), 2), #[Biogas, conversion tech, distribution (non-el), use CAPEX, CDR, el, O2, CO2 purchase] #pw_use.pw_npc_breakdown,
                        'NPC ref breakdown': pw_use.pw_ref_npc_breakdown,
                        'NPC breakdown BG': pw_use.pw_npc_breakdown_bg,
                        'Ems breakdown tot': {'Biogas':pw_conv.bcmp_biogas, 'Heat':pw_conv.bcmp_heat, 'El':pw_conv.bcmp_el, 'CDR conv':pw_conv.bcmp_cdr, 'CDR conv neg':-pw_conv.bcmp_cdr_neg, 'Dist el':pw_dist.bcmp_el, 'Dist fuel':pw_dist.bcmp_fuel, 'Use el':pw_use.annual_el_emissions*1000 / (self.biogas.bg_ch4_yr*13.9/1000), 'Use CDR':pw_use.annual_cdr_emissions*1000 / (self.biogas.bg_ch4_yr*13.9/1000), 'Use stored':-pw_use.pw_co2_cap*1000/ (self.biogas.bg_ch4_yr*13.9/1000), 'Sub':-pw_use.pw_ref_co2_ems*1000/ (self.biogas.bg_ch4_yr*13.9/1000)},
                        'Energy per service': e_pw,
                        'Energy breakdown': e_bd,
                        'NCI': total_nci,
                        'NCI life': total_nci_life,
                        'CO2eq stored': pw_conv.co2eq_stored / 1000,
                        'Avoided CO2': pw_use.pw_co2_avoided,
                        'Carbon balance': {'Prod CDR':pw_conv.prod_cdr_npc, 'Use CDR':-pw_use.pw_use_cdr, 'Use buy':pw_use.pw_use_buy, 'Ref ems':-pw_use.pw_ref_ems},
                        'CAC': pw_use.pw_cac,
                        'LCCA': pw_use.pw_lcca,
                        'BCMP': pw_use.pw_d_ems_bg,
                        'BCMP prod': total_bcmp_prod,
                        'CAC diff (EL)': pw_use.cac_diff[0],
                        'CAC diff (e-H2)': pw_use.cac_diff[1],
                        'CAC diff (e-CH4)': pw_use.cac_diff[2],
                        'BCI (EL)': pw_use.bci[0],
                        'BCI (e-H2)': pw_use.bci[1],
                        'BCI (e-CH4)': pw_use.bci[2],
                        'Conversion': pw_conv,
                        'Distribution': pw_dist,
                        'End-use': pw_use
                    }
        
    def sensitivity_ep(self, uses, kpi, ep_min, ep_max, cv_min, cv_max, bg_min, bg_max, cac_mode):
        """
        Function for sensitivity analysis of pathways.
        
        Included aspects:
            - 2D plot of electricity and carbon value variations for specific end-use (scenario defined through calling).
            - Floating bar charts showing break-even value between CH4 and H2 for electricity and carbon price (this needs multiple scenarios?).
            - Show how preference between CH4 and H2 changes with road transport distance (if distance is included in model).
            - Somehow show how the CAC changes with biogas cost and technology CAPEX (separately).
            
        Is it more clear if a specific end-use is chosen?

        Returns
        -------
        None.

        """
        # Save original values
        scen_ep_base = self.electricity.price_base # [€/MWh]
        scen_ep_flex = self.electricity.price_flex # [€/MWh]
        # scen_co2_value = self.carbon.co2_value # [€/tCO2eq]
        # scen_mpc_value = self.carbon.mpc_value # [€/tMPC]
        
        # Determine break-even values (electricity, carbon)
        # Electricity
        self.total_be_ep = {}
        self.be_ep = {}
        for ep in range(ep_min,ep_max+1):
            # Set parameter values    
            self.electricity.price_base = ep # [€/MWh]
            self.electricity.price_flex = ep # [€/MWh]
            
            # Re-create conversion technologies
            self.conversions_ep = {}
            for conv in self.conversion:
                # Biogas upgrading
                if 'upgr' in conv:
                    upgr_tech = conv.split('_')[1] # What upgrading technology?
                    upgr_mode = conv.split('_')[2] # What operational mode?
                    self.conversions_ep[conv] = paths.Upgrading(upgr_tech, upgr_mode, self.time_scen)
                # Methanation
                elif 'meth' in conv:
                    meth_tech = conv.split('_')[1] # What methanation technology?
                    meth_co2 = conv.split('_')[2] # What CO2 source?
                    meth_elz = conv.split('_')[3] # What electrolyzer?
                    meth_mode = conv.split('_')[4] # What operational mode?
                    self.conversions_ep[conv] = paths.Methanation(meth_tech, meth_co2, meth_elz, meth_mode, self.time_scen, self.dac)
                # SMR
                elif 'smr' in conv:
                    smr_tech = conv.split('_')[1] # What SMR technology?
                    smr_gas = conv.split('_')[2] # What concept (upgraded biogas or not)?
                    smr_mode = conv.split('_')[3] # What operational mode?
                    self.conversions_ep[conv] = paths.Reforming(smr_tech, smr_gas, smr_mode, self.time_scen)
                # Methane pyrolysis
                elif 'mp' in conv:
                    mp_tech = conv.split('_')[1] # What MP technology?
                    mp_mode = conv.split('_')[2] # What operational mode?
                    self.conversions_ep[conv] = paths.Pyrolysis(mp_tech, mp_mode, self.time_scen)
                # Electrolysis
                elif 'elz' in conv and 'meth' not in conv:
                    elz_tech = conv.split('_')[1] # What electrolyzer technology?
                    elz_mode = conv.split('_')[2] # What operational mode?
                    self.conversions_ep[conv] = paths.Electrolysis(elz_tech, elz_mode, self.time_scen)
                    
                
            # PUT FLEXIBILITY MODE(?) IN DISTRIBUTION BASED ON CONVERSION (HOW?)
            # Create distribution technologies (based on pathway or gas scenario)
            self.distributions_ep = {}
            # if 
            for dist in self.distribution:
                # Road distribution
                if 'road' in dist:
                    road_tech = dist.split('_')[1]
                    self.distributions_ep[dist] = paths.Road(road_tech, self.gas_distribution, self.time_scen)            
                # Gas grid distribution
                if 'grid' in dist:
                    grid_tech = dist.split('_')[1]
                    self.distributions_ep[dist] = paths.Grid(grid_tech, self.gas_distribution, self.time_scen) 
                
                
            # Create end-uses (Gas infrastructure could be relevant to implement into end-uses, e.g. CH4- or H2-based processes. Or should we simply assume that both options exist regardless?)
            self.end_uses_ep = {}
            for use in self.end_use:
                # Heavy-duty road transport (assuming gaseous H2)
                if 'hdr' in use:
                    self.end_uses_ep[use] = paths.Trucks(self.time_scen, self.gas_scen, self.electricity, cac_mode)
                # Maritime transport
                if 'shp' in use:
                    self.end_uses_ep[use] = paths.Shipping(self.time_scen, self.gas_scen, cac_mode)
                # Steel
                if 'stl' in use:
                    if 'ccs' in use:
                        self.end_uses_ep[use] = paths.Steel(self.gas_scen, cac_mode, use_ccs='yes') 
                    else:
                        self.end_uses_ep[use] = paths.Steel(self.gas_scen, cac_mode, use_ccs='no')  
                # Ammonia
                if 'nh3' in use:
                    if 'ccs' in use:
                        self.end_uses_ep[use] = paths.Ammonia(self.time_scen, self.electricity, self.gas_scen, cac_mode, use_ccs='yes') 
                    else:
                        self.end_uses_ep[use] = paths.Ammonia(self.time_scen, self.electricity, self.gas_scen, cac_mode, use_ccs='no')   
                # Methanol
                if 'meoh' in use:
                    if 'ccs' in use:
                        self.end_uses_ep[use] = paths.Methanol(self.time_scen, self.electricity, self.dac, self.gas_scen, cac_mode, use_ccs='yes')
                    else:
                        self.end_uses_ep[use] = paths.Methanol(self.time_scen, self.electricity, self.dac, self.gas_scen, cac_mode, use_ccs='no')
                # Industrial heating
                # if 'ht' in use:
                    # self.end_uses[use] = paths.Heating(self.time_scen, self.gas_scen, cac_mode)  
                # Electricity generation
                if 'pow' in use:
                    if 'ccs' in use:
                        self.end_uses_ep[use] = paths.Power(self.time_scen, self.gas_scen, cac_mode, use_ccs='yes')
                    else:
                        self.end_uses_ep[use] = paths.Power(self.time_scen, self.gas_scen, cac_mode, use_ccs='no')
                # Combined heat and power generation
                if 'chp' in use:
                    if 'ccs' in use:
                        self.end_uses_ep[use] = paths.CHP(self.time_scen, self.gas_scen, self.carbon, cac_mode, use_ccs='yes')
                    else:
                        self.end_uses_ep[use] = paths.CHP(self.time_scen, self.gas_scen, self.carbon, cac_mode, use_ccs='no')
            
            # Re-create alternative low-carbon technologies
            alternatives_be_ep = {}
            # Electrolytic hydrogen (large-scale, on-site?)
            alternatives_be_ep['elz_h2'] = paths.Electrolysis(tech='pem', mode='alt', time=self.time_scen) # Create alternative class instance
            alternatives_be_ep['elz_h2'].operation(self.electricity, self.biogas) # Simulate operation
            alternatives_be_ep['elz_h2'].economics(self.lifetime, self.discount, self.carbon) # Calculate conversion cost
            alternatives_be_ep['elz_h2'].emissions(self.electricity.ems, self.carbon) # Calculate conversion climate impact
            # E-methane based on electrolytic hydrogen, catalytic methanation and direct air capture
            alternatives_be_ep['e-ch4'] = paths.Methanation(tech='cat', co2='dac', elz='pem', mode='alt', time=self.time_scen, dac=self.dac)                        
            alternatives_be_ep['e-ch4'].operation(self.electricity, self.biogas) # Simulate operation
            alternatives_be_ep['e-ch4'].economics(self.lifetime, self.discount, self.carbon) # Calculate conversion cost
            alternatives_be_ep['e-ch4'].emissions(self.electricity.ems, self.carbon) # Calculate conversion climate impact
            
            # Re-calculate pathway cost and climate impact
            pathways_be_ep = {}
            for conv_name, conv_cls in self.conversions_ep.items():
                for dist_name, dist_cls in self.distributions_ep.items():
                    for use_name, use_cls in self.end_uses_ep.items():
                        # Skip infeasible pathway combinations
                        if conv_cls.gas_type == 'ch4' and dist_name == 'grid_ref': # Refurbished methane grid not investigated
                            continue
                        # Skip distribution pathways due to gas scenario
                        if conv_cls.gas_type == 'ch4' and dist_name not in self.gas.ch4_dist:
                            continue
                        elif conv_cls.gas_type == 'h2' and dist_name not in self.gas.h2_dist:
                            continue
                        # Create a copy of distribution class for the specific pathway
                        pw_conv = copy.deepcopy(conv_cls)
                        # Simulate conversion system operation
                        pw_conv.operation(self.electricity, self.biogas)
                        # Calculate conversion cost
                        pw_conv.economics(self.lifetime, self.discount, self.carbon)
                        # Calculate conversion climate impact
                        pw_conv.emissions(self.electricity.ems, self.carbon)
                        # Create a copy of distribution class for the specific pathway
                        pw_dist = copy.deepcopy(dist_cls)
                        # Calculate distribution cost
                        pw_dist.economics(pw_conv.gas_type, pw_conv.mode, pw_conv.gas_hr, pw_conv.gas_yr, self.electricity.price_base, self.biogas.bg_flh, self.electricity.flh_flex, pw_conv.p_out, self.lifetime, self.discount)
                        # Calculate distribution climate impact
                        pw_dist.emissions(self.electricity.ems, self.biogas)
                        # Create a copy of distribution class for the specific pathway
                        pw_use = copy.deepcopy(use_cls)
                        # Calculate end-use cost (not implemented, could be used if we need storage etc. due to electricity/gas scenarios)
                        use_lcoe = 0
                        # pw_use.economics(pw_conv.gas_type)
                        # Calculate end-use climate impact
                        use_nci = 0
                        # Calculate distributed LCOE, NCI, NPC and lifetime NCI
                        deli_lcoe = pw_conv.prod_lcoe + pw_dist.dist_lcoe
                        deli_nci =  pw_conv.prod_nci + pw_dist.dist_nci  
                        deli_npc = pw_conv.prod_npc + pw_dist.dist_npc
                        deli_nci_life = pw_conv.prod_nci_life + pw_dist.dist_nci_life
                        deli_bcmp_prod = pw_conv.bcmp_prod + pw_dist.bcmp_prod
                        # Calculate carbon abatement cost for end use and substitution cost for alternative low-carbon pathway
                        pw_use.carbon_abatement(pw_conv.gas_type, deli_lcoe, deli_nci, pw_conv.bg_eff, deli_npc, deli_nci_life, pw_conv.gas_yr, self.lifetime, self.electricity.price_base, pw_dist.p_o, self.carbon)
                        total_lcoe = deli_lcoe
                        total_nci =  deli_nci
                        total_npc = pw_use.tot_npc
                        total_nci_life = deli_nci_life
                        total_bcmp_prod = deli_bcmp_prod
                        pw_use.competitiveness(alternatives_be_ep)
                        # Store pathway data
                        pathway = f"{conv_name}__{dist_name}__{use_name}"
                        pathways_be_ep[pathway] = {
                            'LCOE': total_lcoe,
                            'LCOX': pw_use.pw_lcox,
                            'NPC deli': deli_npc,
                            'NPC total': pw_use.pw_npc,
                            'NPC ref': pw_use.pw_ref_npc,
                            'NPC diff': pw_use.pw_npc - pw_use.pw_ref_npc,
                            # 'NCI': total_nci,
                            # 'NCI life': total_nci_life,
                            'CAC': pw_use.pw_cac,
                            'LCCA': pw_use.pw_lcca,
                            'Avoided CO2': pw_use.pw_co2_avoided,
                            # 'BCMP': pw_use.pw_d_ems_bg,
                            # 'BCMP prod': total_bcmp_prod,
                            'CAC diff (EL)': pw_use.cac_diff[0],
                            'CAC diff (e-H2)': pw_use.cac_diff[1],
                            'CAC diff (e-CH4)': pw_use.cac_diff[2],
                            'BCI (EL)': pw_use.bci[0],
                            'BCI (e-H2)': pw_use.bci[1],
                            'BCI (e-CH4)': pw_use.bci[2],
                            # 'Conversion': pw_conv,
                            # 'Distribution': pw_dist,
                            # 'End-use': pw_use
                        }
                        
                        # Store KPI based on end-use and electricity price
                        if use_name not in self.total_be_ep:
                            self.total_be_ep[use_name] = {}   # Prepare a sub-sub-dictionary for end-use
                        key = f'EP: {ep}'
                        if key not in self.total_be_ep[use_name]:
                            self.total_be_ep[use_name][key] = {}   # Prepare a sub-dictionary for electricity price
                        self.total_be_ep[use_name][key][conv_name] = pathways_be_ep[pathway][kpi]
            
            # Find when H2 surpasses CH4 for each end-use
            for eu in self.end_use:
                # Identify cheapest conversion at each electricity price
                min_key, min_val = min(self.total_be_ep[eu][key].items(), key=lambda x: x[1])
                # Store cheapest option for each end-use and electricity price
                if use_name not in self.be_ep:
                    self.be_ep[eu] = {}   # Prepare a sub-sub-dictionary for end-use
                # key = f'EP: {ep}'
                # if key not in self.be_ep[eu]:
                    # self.be_ep[eu][key] = {}   # Prepare a sub-dictionary for electricity price
                self.be_ep[eu][key] = (min_key, min_val)

        # Convert dictionary to dataframe for simpler plotting         
        rows = []
        for use_key, em_key in self.total_be_ep.items():
            # Extract biogas price from key string
            use = use_key
            # bg = map(int, bg_key.replace("EP:", ""))
            for em_factor, conversion in em_key.items():
                 
                for tech, kpis in conversion.items():
                    row = {'Scenario': self.name, 'End-use': use_key, 'Electricity price': em_factor, 'Conversion': tech, f'{kpi}': kpis}
                # row.update(metrics)  # add KPI columns
                    rows.append(row)

        self.ep_sens = pd.DataFrame(rows)

        # Analyze break-even point for each end-use
        be_ep_list = []
        be_ep_list_tech = []
        be_ep_list_use = []
        for eu in self.end_use:
            prev_min = None
            be_test = 0
            for ep in range(ep_min,ep_max+1):
                current_min = self.be_ep[eu][f'EP: {ep}'][0].split('__')[0]
                # If minimum has changed from CH4 to H2 tech or vice versa
                if (prev_min is not None and ((current_min.split('_')[0] in ['upgr', 'meth'] and prev_min.split('_')[0] in ['smr', 'mp']) or (prev_min.split('_')[0] in ['upgr', 'meth'] and current_min.split('_')[0] in ['smr', 'mp']))):
                    switch = (prev_min.split('_')[0] + ' to ' + current_min.split('_')[0])
                    be_ep_list.append(ep)
                    be_ep_list_tech.append(switch)
                    be_ep_list_use.append(eu)
                    be_test = 1
                prev_min = current_min
            if be_test == 0:
                be_ep_list.append(0)
                be_ep_list_tech.append(current_min.split('_')[0])
                be_ep_list_use.append(eu)
        self.be_ep_values = pd.DataFrame({'Break-even price': be_ep_list,
                                          'Switch': be_ep_list_tech},
                                         index=be_ep_list_use)
        self.be_ep_values.index.name = 'end_use'
        self.be_ep_values = self.be_ep_values.reset_index()
        summary = []
        for eu, group in self.be_ep_values.groupby("end_use"): # Re-processing (could be done more efficiently?)
            # drop rows with no switch
            valid = group.dropna(subset=["Switch"])
            break_even_vals = valid["Break-even price"].tolist()
            crossings = len(valid)
            switches = valid["Switch"].tolist()
            dominance = switches
    
            summary.append({
                "End use": eu,
                "Scenario": self.name,
                "Switches": crossings,
                "Break-even": break_even_vals,
                "Gas dominance": dominance
                })

        self.be_ep_value = pd.DataFrame(summary)
        # Restore original EP
        self.electricity.price_base = scen_ep_base # [€/MWh]
        self.electricity.price_flex = scen_ep_flex # [€/MWh]
    
    def sensitivity_cv(self, uses, kpi, ep_min, ep_max, cv_min, cv_max, bg_min, bg_max, cac_mode):
        """
        Function for sensitivity analysis of pathways.
        
        Included aspects:
            - 2D plot of electricity and carbon value variations for specific end-use (scenario defined through calling).
            - Floating bar charts showing break-even value between CH4 and H2 for electricity and carbon price (this needs multiple scenarios?).
            - Show how preference between CH4 and H2 changes with road transport distance (if distance is included in model).
            - Somehow show how the CAC changes with biogas cost and technology CAPEX (separately).
            
        Is it more clear if a specific end-use is chosen?

        Returns
        -------
        None.

        """
        scen_co2_value = self.carbon.co2_value # [€/tCO2eq]
        scen_mpc_value = self.carbon.mpc_value # [€/tMPC]
        
        # Carbon
        self.total_be_cv = {}
        self.be_cv = {}
        for cv in range(cv_min,cv_max+1):
            # Set parameter values    
            self.carbon.co2_value = cv # [€/MWh]
            self.carbon.mpc_value = cv * 44/12 # [€/MWh]
            
            # Re-create conversion technologies
            self.conversions_cv = {}
            for conv in self.conversion:
                # Biogas upgrading
                if 'upgr' in conv:
                    upgr_tech = conv.split('_')[1] # What upgrading technology?
                    upgr_mode = conv.split('_')[2] # What operational mode?
                    self.conversions_cv[conv] = paths.Upgrading(upgr_tech, upgr_mode, self.time_scen)
                # Methanation
                elif 'meth' in conv:
                    meth_tech = conv.split('_')[1] # What methanation technology?
                    meth_co2 = conv.split('_')[2] # What CO2 source?
                    meth_elz = conv.split('_')[3] # What electrolyzer?
                    meth_mode = conv.split('_')[4] # What operational mode?
                    self.conversions_cv[conv] = paths.Methanation(meth_tech, meth_co2, meth_elz, meth_mode, self.time_scen, self.dac)
                # SMR
                elif 'smr' in conv:
                    smr_tech = conv.split('_')[1] # What SMR technology?
                    smr_gas = conv.split('_')[2] # What concept (upgraded biogas or not)?
                    smr_mode = conv.split('_')[3] # What operational mode?
                    self.conversions_cv[conv] = paths.Reforming(smr_tech, smr_gas, smr_mode, self.time_scen)
                # Methane pyrolysis
                elif 'mp' in conv:
                    mp_tech = conv.split('_')[1] # What MP technology?
                    mp_mode = conv.split('_')[2] # What operational mode?
                    self.conversions_cv[conv] = paths.Pyrolysis(mp_tech, mp_mode, self.time_scen)
                # Electrolysis
                elif 'elz' in conv and 'meth' not in conv:
                    elz_tech = conv.split('_')[1] # What electrolyzer technology?
                    elz_mode = conv.split('_')[2] # What operational mode?
                    self.conversions_cv[conv] = paths.Electrolysis(elz_tech, elz_mode, self.time_scen)
                    
                
            # PUT FLEXIBILITY MODE(?) IN DISTRIBUTION BASED ON CONVERSION (HOW?)
            # Create distribution technologies (based on pathway or gas scenario)
            self.distributions_cv = {}
            # if 
            for dist in self.distribution:
                # Road distribution
                if 'road' in dist:
                    road_tech = dist.split('_')[1]
                    self.distributions_cv[dist] = paths.Road(road_tech, self.gas_distribution, self.time_scen)            
                # Gas grid distribution
                if 'grid' in dist:
                    grid_tech = dist.split('_')[1]
                    self.distributions_cv[dist] = paths.Grid(grid_tech, self.gas_distribution, self.time_scen) 
                
                
            # Create end-uses (Gas infrastructure could be relevant to implement into end-uses, e.g. CH4- or H2-based processes. Or should we simply assume that both options exist regardless?)
            self.end_uses_cv = {}
            for use in self.end_use:
                # Heavy-duty road transport (assuming gaseous H2)
                if 'hdr' in use:
                    self.end_uses_cv[use] = paths.Trucks(self.time_scen, self.gas_scen, self.electricity, cac_mode)
                # Maritime transport
                if 'shp' in use:
                    self.end_uses_cv[use] = paths.Shipping(self.time_scen, self.gas_scen, cac_mode)
                # Steel
                if 'stl' in use:
                    if 'ccs' in use:
                        self.end_uses_cv[use] = paths.Steel(self.gas_scen, cac_mode, use_ccs='yes') 
                    else:
                        self.end_uses_cv[use] = paths.Steel(self.gas_scen, cac_mode, use_ccs='no')  
                # Ammonia
                if 'nh3' in use:
                    if 'ccs' in use:
                        self.end_uses_cv[use] = paths.Ammonia(self.time_scen, self.electricity, self.gas_scen, cac_mode, use_ccs='yes') 
                    else:
                        self.end_uses_cv[use] = paths.Ammonia(self.time_scen, self.electricity, self.gas_scen, cac_mode, use_ccs='no')   
                # Methanol
                if 'meoh' in use:
                    if 'ccs' in use:
                        self.end_uses_cv[use] = paths.Methanol(self.time_scen, self.electricity, self.dac, self.gas_scen, cac_mode, use_ccs='yes')
                    else:
                        self.end_uses_cv[use] = paths.Methanol(self.time_scen, self.electricity, self.dac, self.gas_scen, cac_mode, use_ccs='no')
                # Industrial heating
                # if 'ht' in use:
                    # self.end_uses[use] = paths.Heating(self.time_scen, self.gas_scen, cac_mode)  
                # Electricity generation
                if 'pow' in use:
                    if 'ccs' in use:
                        self.end_uses_cv[use] = paths.Power(self.time_scen, self.gas_scen, cac_mode, use_ccs='yes')
                    else:
                        self.end_uses_cv[use] = paths.Power(self.time_scen, self.gas_scen, cac_mode, use_ccs='no')
                # Combined heat and power generation
                if 'chp' in use:
                    if 'ccs' in use:
                        self.end_uses_cv[use] = paths.CHP(self.time_scen, self.gas_scen, self.carbon, cac_mode, use_ccs='yes')
                    else:
                        self.end_uses_cv[use] = paths.CHP(self.time_scen, self.gas_scen, self.carbon, cac_mode, use_ccs='no')
            
            # Re-create alternative low-carbon technologies
            alternatives_be_cv = {}
            # Electrolytic hydrogen (large-scale, on-site?)
            alternatives_be_cv['elz_h2'] = paths.Electrolysis(tech='pem', mode='alt', time=self.time_scen) # Create alternative class instance
            alternatives_be_cv['elz_h2'].operation(self.electricity, self.biogas) # Simulate operation
            alternatives_be_cv['elz_h2'].economics(self.lifetime, self.discount, self.carbon) # Calculate conversion cost
            alternatives_be_cv['elz_h2'].emissions(self.electricity.ems, self.carbon) # Calculate conversion climate impact
            # E-methane based on electrolytic hydrogen, catalytic methanation and direct air capture
            alternatives_be_cv['e-ch4'] = paths.Methanation(tech='cat', co2='dac', elz='pem', mode='alt', time=self.time_scen, dac=self.dac)                        
            alternatives_be_cv['e-ch4'].operation(self.electricity, self.biogas) # Simulate operation
            alternatives_be_cv['e-ch4'].economics(self.lifetime, self.discount, self.carbon) # Calculate conversion cost
            alternatives_be_cv['e-ch4'].emissions(self.electricity.ems, self.carbon) # Calculate conversion climate impact
            
            # Re-calculate pathway cost and climate impact
            pathways_be_cv= {}
            for conv_name, conv_cls in self.conversions_cv.items():
                for dist_name, dist_cls in self.distributions_cv.items():
                    for use_name, use_cls in self.end_uses_cv.items():
                        # Skip infeasible pathway combinations
                        if conv_cls.gas_type == 'ch4' and dist_name == 'grid_ref': # Refurbished methane grid not investigated
                            continue
                        # Skip distribution pathways due to gas scenario
                        if conv_cls.gas_type == 'ch4' and dist_name not in self.gas.ch4_dist:
                            continue
                        elif conv_cls.gas_type == 'h2' and dist_name not in self.gas.h2_dist:
                            continue
                        # Create a copy of distribution class for the specific pathway
                        pw_conv = copy.deepcopy(conv_cls)
                        # Simulate conversion system operation
                        pw_conv.operation(self.electricity, self.biogas)
                        # Calculate conversion cost
                        pw_conv.economics(self.lifetime, self.discount, self.carbon)
                        # Calculate conversion climate impact
                        pw_conv.emissions(self.electricity.ems, self.carbon)
                        # Create a copy of distribution class for the specific pathway
                        pw_dist = copy.deepcopy(dist_cls)
                        # Calculate distribution cost
                        pw_dist.economics(pw_conv.gas_type, pw_conv.mode, pw_conv.gas_hr, pw_conv.gas_yr, self.electricity.price_base, self.biogas.bg_flh, self.electricity.flh_flex, pw_conv.p_out, self.lifetime, self.discount)
                        # Calculate distribution climate impact
                        pw_dist.emissions(self.electricity.ems, self.biogas)
                        # Create a copy of distribution class for the specific pathway
                        pw_use = copy.deepcopy(use_cls)
                        # Calculate end-use cost (not implemented, could be used if we need storage etc. due to electricity/gas scenarios)
                        use_lcoe = 0
                        # pw_use.economics(pw_conv.gas_type)
                        # Calculate end-use climate impact
                        use_nci = 0
                        # Calculate distributed LCOE, NCI, NPC and lifetime NCI
                        deli_lcoe = pw_conv.prod_lcoe + pw_dist.dist_lcoe
                        deli_nci =  pw_conv.prod_nci + pw_dist.dist_nci  
                        deli_npc = pw_conv.prod_npc + pw_dist.dist_npc
                        deli_nci_life = pw_conv.prod_nci_life + pw_dist.dist_nci_life
                        deli_bcmp_prod = pw_conv.bcmp_prod + pw_dist.bcmp_prod
                        # Calculate carbon abatement cost for end use and substitution cost for alternative low-carbon pathway
                        pw_use.carbon_abatement(pw_conv.gas_type, deli_lcoe, deli_nci, pw_conv.bg_eff, deli_npc, deli_nci_life, pw_conv.gas_yr, self.lifetime, self.electricity.price_base, pw_dist.p_o, self.carbon)
                        total_lcoe = deli_lcoe
                        total_nci =  deli_nci
                        total_npc = pw_use.tot_npc
                        total_nci_life = deli_nci_life
                        total_bcmp_prod = deli_bcmp_prod
                        pw_use.competitiveness(alternatives_be_cv)
                        # Store pathway data
                        pathway = f"{conv_name}__{dist_name}__{use_name}"
                        pathways_be_cv[pathway] = {
                            'LCOE': total_lcoe,
                            'LCOX': pw_use.pw_lcox,
                            'NPC deli': deli_npc,
                            'NPC total': pw_use.pw_npc,
                            'NPC ref': pw_use.pw_ref_npc,
                            'NPC diff': pw_use.pw_npc - pw_use.pw_ref_npc,
                            # 'NCI': total_nci,
                            # 'NCI life': total_nci_life,
                            'CAC': pw_use.pw_cac,
                            'LCCA': pw_use.pw_lcca,
                            'Avoided CO2': pw_use.pw_co2_avoided,
                            # 'BCMP': pw_use.pw_d_ems_bg,
                            # 'BCMP prod': total_bcmp_prod,
                            'CAC diff (EL)': pw_use.cac_diff[0],
                            'CAC diff (e-H2)': pw_use.cac_diff[1],
                            'CAC diff (e-CH4)': pw_use.cac_diff[2],
                            'BCI (EL)': pw_use.bci[0],
                            'BCI (e-H2)': pw_use.bci[1],
                            'BCI (e-CH4)': pw_use.bci[2],
                            # 'Conversion': pw_conv,
                            # 'Distribution': pw_dist,
                            # 'End-use': pw_use
                        }
                        
                        # Store KPI based on end-use and electricity price
                        if use_name not in self.total_be_cv:
                            self.total_be_cv[use_name] = {}   # Prepare a sub-sub-dictionary for end-use
                        key = f'CV: {cv}'
                        if key not in self.total_be_cv[use_name]:
                            self.total_be_cv[use_name][key] = {}   # Prepare a sub-dictionary for electricity price
                        self.total_be_cv[use_name][key][conv_name] = pathways_be_cv[pathway][kpi]
            
            # Find when H2 surpasses CH4 for each end-use
            for eu in self.end_use:
                # Identify cheapest conversion at each electricity price
                min_key, min_val = min(self.total_be_cv[eu][key].items(), key=lambda x: x[1])
                # Store cheapest option for each end-use and electricity price
                if use_name not in self.be_cv:
                    self.be_cv[eu] = {}   # Prepare a sub-sub-dictionary for end-use
                self.be_cv[eu][key] = (min_key, min_val)

        # Convert dictionary to dataframe for simpler plotting         
        rows = []
        for use_key, em_key in self.total_be_cv.items():
            # Extract biogas price from key string
            use = use_key
            # bg = map(int, bg_key.replace("EP:", ""))
            for em_factor, conversion in em_key.items():
                 
                for tech, kpis in conversion.items():
                    row = {'Scenario': self.name, 'End-use': use_key, 'Carbon value': em_factor, 'Conversion': tech, f'{kpi}': kpis}
                # row.update(metrics)  # add KPI columns
                    rows.append(row)

        self.cv_sens = pd.DataFrame(rows)

        # Analyze break-even point for each end-use
        be_cv_list = []
        be_cv_list_tech = []
        be_cv_list_use = []
        for eu in self.end_use:
            prev_min = None
            be_test = 0
            for cv in range(cv_min,cv_max+1):
                current_min = self.be_cv[eu][f'CV: {cv}'][0].split('__')[0]
                # If minimum has changed from CH4 to H2 tech or vice versa
                if (prev_min is not None and ((current_min.split('_')[0] in ['upgr', 'meth'] and prev_min.split('_')[0] in ['smr', 'mp']) or (prev_min.split('_')[0] in ['upgr', 'meth'] and current_min.split('_')[0] in ['smr', 'mp']))):
                    switch = (prev_min.split('_')[0] + ' to ' + current_min.split('_')[0])
                    be_cv_list.append(cv)
                    be_cv_list_tech.append(switch)
                    be_cv_list_use.append(eu)
                    be_test = 1
                prev_min = current_min
            if be_test == 0:
                be_cv_list.append(0)
                be_cv_list_tech.append(current_min.split('_')[0])
                be_cv_list_use.append(eu)
        self.be_cv_values = pd.DataFrame({'Break-even price': be_cv_list,
                                          'Switch': be_cv_list_tech},
                                         index=be_cv_list_use)
        self.be_cv_values.index.name = 'end_use'
        self.be_cv_values = self.be_cv_values.reset_index()
        summary = []
        for eu, group in self.be_cv_values.groupby("end_use"):
            # Drop rows with no switch
            valid = group.dropna(subset=["Switch"])
    
            crossings = len(valid)
            break_even_vals = valid["Break-even price"].tolist()
            switches = valid["Switch"].tolist()
    
            # (Optional) build dominance intervals from the switches
            # Here I'll just store switches for now
            dominance = switches  # you can parse them further into intervals
    
            summary.append({
                "End use": eu,
                "Scenario": self.name,
                "Switches": crossings,
                "Break-even": break_even_vals,
                "Gas dominance": dominance
                })

        self.be_cv_value = pd.DataFrame(summary)
        # Restore original CV
        self.carbon.co2_value = scen_co2_value # [€/tCO2eq]
        self.carbon.mpc_value = scen_mpc_value # [€/tMPC]
        
        
    def sensitivity_ep_cv(self, uses, kpi, ep_min, ep_max, cv_min, cv_max, bg_min, bg_max, cac_mode):
        """
        Function for sensitivity analysis of pathways.
        
        Included aspects:
            - 2D plot of electricity and carbon value variations for specific end-use (scenario defined through calling).
            - Floating bar charts showing break-even value between CH4 and H2 for electricity and carbon price (this needs multiple scenarios?).
            - Show how preference between CH4 and H2 changes with road transport distance (if distance is included in model).
            - Somehow show how the CAC changes with biogas cost and technology CAPEX (separately).
            
        Is it more clear if a specific end-use is chosen?

        Returns
        -------
        None.

        """
        scen_ep_base = self.electricity.price_base # [€/MWh]
        scen_ep_flex = self.electricity.price_flex # [€/MWh]
        scen_co2_value = self.carbon.co2_value # [€/tCO2eq]
        scen_mpc_value = self.carbon.mpc_value # [€/tMPC]
        
        # Vary electricity price and carbon value simultaneously
        self.total_sens = {}
        ep_step = 10#int(round((ep_max-ep_min)/50))
        cv_step = 10#int(round((cv_max-cv_min)/50))
        for ep in range(ep_min,ep_max+1,ep_step): # Electricity price variation
            for cv in range(cv_min,cv_max+1,cv_step): # Carbon value variation
                # Set parameter values    
                self.electricity.price_base = ep # [€/MWh]
                self.electricity.price_flex = ep # [€/MWh]
                self.carbon.co2_value = cv # [€/tCO2eq]
                self.carbon.mpc_value = self.carbon.co2_value * 44/12 # [€/tMPC]
                
                # Re-create conversion technologies
                self.conversions_sens = {}
                for conv in self.conversion:
                    # Biogas upgrading
                    if 'upgr' in conv:
                        upgr_tech = conv.split('_')[1] # What upgrading technology?
                        upgr_mode = conv.split('_')[2] # What operational mode?
                        self.conversions_sens[conv] = paths.Upgrading(upgr_tech, upgr_mode, self.time_scen)
                    # Methanation
                    elif 'meth' in conv:
                        meth_tech = conv.split('_')[1] # What methanation technology?
                        meth_co2 = conv.split('_')[2] # What CO2 source?
                        meth_elz = conv.split('_')[3] # What electrolyzer?
                        meth_mode = conv.split('_')[4] # What operational mode?
                        self.conversions_sens[conv] = paths.Methanation(meth_tech, meth_co2, meth_elz, meth_mode, self.time_scen, self.dac)
                    # SMR
                    elif 'smr' in conv:
                        smr_tech = conv.split('_')[1] # What SMR technology?
                        smr_gas = conv.split('_')[2] # What concept (upgraded biogas or not)?
                        smr_mode = conv.split('_')[3] # What operational mode?
                        self.conversions_sens[conv] = paths.Reforming(smr_tech, smr_gas, smr_mode, self.time_scen)
                    # Methane pyrolysis
                    elif 'mp' in conv:
                        mp_tech = conv.split('_')[1] # What MP technology?
                        mp_mode = conv.split('_')[2] # What operational mode?
                        self.conversions_sens[conv] = paths.Pyrolysis(mp_tech, mp_mode, self.time_scen)
                    # Electrolysis
                    elif 'elz' in conv and 'meth' not in conv:
                        elz_tech = conv.split('_')[1] # What electrolyzer technology?
                        elz_mode = conv.split('_')[2] # What operational mode?
                        self.conversions_sens[conv] = paths.Electrolysis(elz_tech, elz_mode, self.time_scen)
                    
                # PUT FLEXIBILITY MODE(?) IN DISTRIBUTION BASED ON CONVERSION (HOW?)
                # Re-create distribution technologies (based on pathway or gas scenario)
                self.distributions_sens = {}
                # if 
                for dist in self.distribution:
                    # Road distribution
                    if 'road' in dist:
                        road_tech = dist.split('_')[1]
                        self.distributions_sens[dist] = paths.Road(road_tech, self.gas_distribution, self.time_scen)            
                    # Gas grid distribution
                    if 'grid' in dist:
                        grid_tech = dist.split('_')[1]
                        self.distributions_sens[dist] = paths.Grid(grid_tech, self.gas_distribution, self.time_scen) 
                    
                # Create end-uses (Gas infrastructure could be relevant to implement into end-uses, e.g. CH4- or H2-based processes. Or should we simply assume that both options exist regardless?)
                self.end_uses_sens = {}
                for use in self.end_use:
                    # Heavy-duty road transport (assuming gaseous H2)
                    if 'hdr' in use:
                        self.end_uses_sens[use] = paths.Trucks(self.time_scen, self.gas_scen, self.electricity, cac_mode)
                    # Maritime transport
                    if 'shp' in use:
                        self.end_uses_sens[use] = paths.Shipping(self.time_scen, self.gas_scen, cac_mode)
                    # Steel
                    if 'stl' in use:
                        if 'ccs' in use:
                            self.end_uses_sens[use] = paths.Steel(self.gas_scen, cac_mode, use_ccs='yes') 
                        else:
                            self.end_uses_sens[use] = paths.Steel(self.gas_scen, cac_mode, use_ccs='no')  
                    # Ammonia
                    if 'nh3' in use:
                        if 'ccs' in use:
                            self.end_uses_sens[use] = paths.Ammonia(self.time_scen, self.electricity, self.gas_scen, cac_mode, use_ccs='yes') 
                        else:
                            self.end_uses_sens[use] = paths.Ammonia(self.time_scen, self.electricity, self.gas_scen, cac_mode, use_ccs='no')   
                    # Methanol
                    if 'meoh' in use:
                        if 'ccs' in use:
                            self.end_uses_sens[use] = paths.Methanol(self.time_scen, self.electricity, self.dac, self.gas_scen, cac_mode, use_ccs='yes')
                        else:
                            self.end_uses_sens[use] = paths.Methanol(self.time_scen, self.electricity, self.dac, self.gas_scen, cac_mode, use_ccs='no')
                    # Industrial heating
                    # if 'ht' in use:
                        # self.end_uses[use] = paths.Heating(self.time_scen, self.gas_scen, cac_mode)  
                    # Electricity generation
                    if 'pow' in use:
                        if 'ccs' in use:
                            self.end_uses_sens[use] = paths.Power(self.time_scen, self.gas_scen, cac_mode, use_ccs='yes')
                        else:
                            self.end_uses_sens[use] = paths.Power(self.time_scen, self.gas_scen, cac_mode, use_ccs='no')
                    # Combined heat and power generation
                    if 'chp' in use:
                        if 'ccs' in use:
                            self.end_uses_sens[use] = paths.CHP(self.time_scen, self.gas_scen, self.carbon, cac_mode, use_ccs='yes')
                        else:
                            self.end_uses_sens[use] = paths.CHP(self.time_scen, self.gas_scen, self.carbon, cac_mode, use_ccs='no')
                
                # Re-create alternative low-carbon technologies
                alternatives_sens = {}
                # Electrolytic hydrogen (large-scale, on-site?)
                alternatives_sens['elz_h2'] = paths.Electrolysis(tech='pem', mode='alt', time=self.time_scen) # Create alternative class instance
                alternatives_sens['elz_h2'].operation(self.electricity, self.biogas) # Simulate operation
                alternatives_sens['elz_h2'].economics(self.lifetime, self.discount, self.carbon) # Calculate conversion cost
                alternatives_sens['elz_h2'].emissions(self.electricity.ems, self.carbon) # Calculate conversion climate impact
                # E-methane based on electrolytic hydrogen, catalytic methanation and direct air capture
                alternatives_sens['e-ch4'] = paths.Methanation(tech='cat', co2='dac', elz='pem', mode='alt', time=self.time_scen, dac=self.dac)                        
                alternatives_sens['e-ch4'].operation(self.electricity, self.biogas) # Simulate operation
                alternatives_sens['e-ch4'].economics(self.lifetime, self.discount, self.carbon) # Calculate conversion cost
                alternatives_sens['e-ch4'].emissions(self.electricity.ems, self.carbon) # Calculate conversion climate impact
                
                # Re-calculate pathway cost and climate impact
                pathways_sens = {}
                for conv_name, conv_cls in self.conversions_sens.items():
                    for dist_name, dist_cls in self.distributions_sens.items():
                        for use_name, use_cls in self.end_uses_sens.items():
                            # Skip infeasible pathway combinations
                            if conv_cls.gas_type == 'ch4' and dist_name == 'grid_ref': # Refurbished methane grid not investigated
                                continue
                            # Skip distribution pathways due to gas scenario
                            if conv_cls.gas_type == 'ch4' and dist_name not in self.gas.ch4_dist:
                                continue
                            elif conv_cls.gas_type == 'h2' and dist_name not in self.gas.h2_dist:
                                continue
                            # Create a copy of distribution class for the specific pathway
                            pw_conv = copy.deepcopy(conv_cls)
                            # Simulate conversion system operation
                            pw_conv.operation(self.electricity, self.biogas)
                            # Calculate conversion cost
                            pw_conv.economics(self.lifetime, self.discount, self.carbon)
                            # Calculate conversion climate impact
                            pw_conv.emissions(self.electricity.ems, self.carbon)
                            # Create a copy of distribution class for the specific pathway
                            pw_dist = copy.deepcopy(dist_cls)
                            # Calculate distribution cost
                            pw_dist.economics(pw_conv.gas_type, pw_conv.mode, pw_conv.gas_hr, pw_conv.gas_yr, self.electricity.price_base, self.biogas.bg_flh, self.electricity.flh_flex, pw_conv.p_out, self.lifetime, self.discount)
                            # Calculate distribution climate impact
                            pw_dist.emissions(self.electricity.ems, self.biogas)
                            # Create a copy of distribution class for the specific pathway
                            pw_use = copy.deepcopy(use_cls)
                            # Calculate end-use cost (not implemented, could be used if we need storage etc. due to electricity/gas scenarios)
                            use_lcoe = 0
                            # pw_use.economics(pw_conv.gas_type)
                            # Calculate end-use climate impact
                            use_nci = 0
                            # Calculate distributed LCOE, NCI, NPC and lifetime NCI
                            deli_lcoe = pw_conv.prod_lcoe + pw_dist.dist_lcoe
                            deli_nci =  pw_conv.prod_nci + pw_dist.dist_nci  
                            deli_npc = pw_conv.prod_npc + pw_dist.dist_npc
                            deli_nci_life = pw_conv.prod_nci_life + pw_dist.dist_nci_life
                            deli_bcmp_prod = pw_conv.bcmp_prod + pw_dist.bcmp_prod
                            # Calculate carbon abatement cost for end use and substitution cost for alternative low-carbon pathway
                            pw_use.carbon_abatement(pw_conv.gas_type, deli_lcoe, deli_nci, pw_conv.bg_eff, deli_npc, deli_nci_life, pw_conv.gas_yr, self.lifetime, self.electricity.price_base, pw_dist.p_o, self.carbon)
                            total_lcoe = deli_lcoe
                            total_nci =  deli_nci
                            total_npc = pw_use.tot_npc
                            total_nci_life = deli_nci_life
                            total_bcmp_prod = deli_bcmp_prod
                            pw_use.competitiveness(alternatives_sens)
                            # Store pathway data
                            pathway = f"{conv_name}__{dist_name}__{use_name}"
                            pathways_sens[pathway] = {
                                'LCOE': total_lcoe,
                                'LCOX': pw_use.pw_lcox,
                                'NPC deli': deli_npc,
                                'NPC total': pw_use.pw_npc,
                                'NPC ref': pw_use.pw_ref_npc,
                                'NPC diff': pw_use.pw_npc - pw_use.pw_ref_npc,
                                # 'NCI': total_nci,
                                # 'NCI life': total_nci_life,
                                'CAC': pw_use.pw_cac,
                                'LCCA': pw_use.pw_lcca,
                                'Avoided CO2': pw_use.pw_co2_avoided,
                                # 'BCMP': pw_use.pw_d_ems_bg,
                                # 'BCMP prod': total_bcmp_prod,
                                'CAC diff': pw_use.cac_diff[0],
                                'CAC diff': pw_use.cac_diff[1],
                                'CAC diff': pw_use.cac_diff[2],
                                'BCI (EL)': pw_use.bci[0],
                                'BCI (e-H2)': pw_use.bci[1],
                                'BCI (e-CH4)': pw_use.bci[2],
                                # 'Conversion': pw_conv,
                                # 'Distribution': pw_dist,
                                # 'End-use': pw_use
                            }
                            
                            # Store in main dictionary
                            key = f'EP: {ep}, CV: {cv}'
                            if key not in self.total_sens:
                                self.total_sens[key] = {}   # Prepare a sub-dictionary
                            self.total_sens[key][pathway] = pathways_sens[pathway][kpi]
                                            
        # Restore original values
        self.electricity.price_base = scen_ep_base # [€/MWh]
        self.electricity.price_flex = scen_ep_flex # [€/MWh]
        self.carbon.co2_value = scen_co2_value # [€/tCO2eq]
        self.carbon.mpc_value = scen_mpc_value # [€/tMPC]
        
    def sensitivity_bg(self, uses, kpi, ep_min, ep_max, cv_min, cv_max, bg_min, bg_max, cac_mode):
        """
        Function for sensitivity analysis of pathways.
        
        Included aspects:
            - 2D plot of electricity and carbon value variations for specific end-use (scenario defined through calling).
            - Floating bar charts showing break-even value between CH4 and H2 for electricity and carbon price (this needs multiple scenarios?).
            - Show how preference between CH4 and H2 changes with road transport distance (if distance is included in model).
            - Somehow show how the CAC changes with biogas cost and technology CAPEX (separately).
            
        Is it more clear if a specific end-use is chosen?

        Returns
        -------
        None.

        """
        
        # Biogas cost analysis
        # Save original value
        scen_bg_price = self.biogas.price
        self.total_bg = {}
        for bg in range(bg_min, bg_max+1, 10):
            # Set parameter values    
            self.biogas.price = bg # [€/MWh]
            
            # Re-create conversion technologies
            self.conversions_bg = {}
            for conv in self.conversion:
                # Biogas upgrading
                if 'upgr' in conv:
                    upgr_tech = conv.split('_')[1] # What upgrading technology?
                    upgr_mode = conv.split('_')[2] # What operational mode?
                    self.conversions_bg[conv] = paths.Upgrading(upgr_tech, upgr_mode, self.time_scen)
                # Methanation
                elif 'meth' in conv:
                    meth_tech = conv.split('_')[1] # What methanation technology?
                    meth_co2 = conv.split('_')[2] # What CO2 source?
                    meth_elz = conv.split('_')[3] # What electrolyzer?
                    meth_mode = conv.split('_')[4] # What operational mode?
                    self.conversions_bg[conv] = paths.Methanation(meth_tech, meth_co2, meth_elz, meth_mode, self.time_scen, self.dac)
                # SMR
                elif 'smr' in conv:
                    smr_tech = conv.split('_')[1] # What SMR technology?
                    smr_gas = conv.split('_')[2] # What concept (upgraded biogas or not)?
                    smr_mode = conv.split('_')[3] # What operational mode?
                    self.conversions_bg[conv] = paths.Reforming(smr_tech, smr_gas, smr_mode, self.time_scen)
                # Methane pyrolysis
                elif 'mp' in conv:
                    mp_tech = conv.split('_')[1] # What MP technology?
                    mp_mode = conv.split('_')[2] # What operational mode?
                    self.conversions_bg[conv] = paths.Pyrolysis(mp_tech, mp_mode, self.time_scen)
                # Electrolysis
                elif 'elz' in conv and 'meth' not in conv:
                    elz_tech = conv.split('_')[1] # What electrolyzer technology?
                    elz_mode = conv.split('_')[2] # What operational mode?
                    self.conversions_bg[conv] = paths.Electrolysis(elz_tech, elz_mode, self.time_scen)
                
            # PUT FLEXIBILITY MODE(?) IN DISTRIBUTION BASED ON CONVERSION (HOW?)
            # Re-create distribution technologies (based on pathway or gas scenario)
            self.distributions_bg = {}
            # if 
            for dist in self.distribution:
                # Road distribution
                if 'road' in dist:
                    road_tech = dist.split('_')[1]
                    self.distributions_bg[dist] = paths.Road(road_tech, self.gas_distribution, self.time_scen)            
                # Gas grid distribution
                if 'grid' in dist:
                    grid_tech = dist.split('_')[1]
                    self.distributions_bg[dist] = paths.Grid(grid_tech, self.gas_distribution, self.time_scen) 
                
            # Create end-uses (Gas infrastructure could be relevant to implement into end-uses, e.g. CH4- or H2-based processes. Or should we simply assume that both options exist regardless?)
            self.end_uses_bg = {}
            for use in self.end_use:
                # Heavy-duty road transport (assuming gaseous H2)
                if 'hdr' in use:
                    self.end_uses_bg[use] = paths.Trucks(self.time_scen, self.gas_scen, self.electricity, cac_mode)
                # Maritime transport
                if 'shp' in use:
                    self.end_uses_bg[use] = paths.Shipping(self.time_scen, self.gas_scen, cac_mode)
                # Steel
                if 'stl' in use:
                    if 'ccs' in use:
                        self.end_uses_bg[use] = paths.Steel(self.gas_scen, cac_mode, use_ccs='yes') 
                    else:
                        self.end_uses_bg[use] = paths.Steel(self.gas_scen, cac_mode, use_ccs='no')  
                # Ammonia
                if 'nh3' in use:
                    if 'ccs' in use:
                        self.end_uses_bg[use] = paths.Ammonia(self.time_scen, self.electricity, self.gas_scen, cac_mode, use_ccs='yes') 
                    else:
                        self.end_uses_bg[use] = paths.Ammonia(self.time_scen, self.electricity, self.gas_scen, cac_mode, use_ccs='no')   
                # Methanol
                if 'meoh' in use:
                    if 'ccs' in use:
                        self.end_uses_bg[use] = paths.Methanol(self.time_scen, self.electricity, self.dac, self.gas_scen, cac_mode, use_ccs='yes')
                    else:
                        self.end_uses_bg[use] = paths.Methanol(self.time_scen, self.electricity, self.dac, self.gas_scen, cac_mode, use_ccs='no')
                # Industrial heating
                # if 'ht' in use:
                    # self.end_uses[use] = paths.Heating(self.time_scen, self.gas_scen, cac_mode)  
                # Electricity generation
                if 'pow' in use:
                    if 'ccs' in use:
                        self.end_uses_bg[use] = paths.Power(self.time_scen, self.gas_scen, cac_mode, use_ccs='yes')
                    else:
                        self.end_uses_bg[use] = paths.Power(self.time_scen, self.gas_scen, cac_mode, use_ccs='no')
                # Combined heat and power generation
                if 'chp' in use:
                    if 'ccs' in use:
                        self.end_uses_bg[use] = paths.CHP(self.time_scen, self.gas_scen, self.carbon, cac_mode, use_ccs='yes')
                    else:
                        self.end_uses_bg[use] = paths.CHP(self.time_scen, self.gas_scen, self.carbon, cac_mode, use_ccs='no')
            
            # Re-create alternative low-carbon technologies
            alternatives_bg = {}
            # Electrolytic hydrogen (large-scale, on-site?)
            alternatives_bg['elz_h2'] = paths.Electrolysis(tech='pem', mode='alt', time=self.time_scen) # Create alternative class instance
            alternatives_bg['elz_h2'].operation(self.electricity, self.biogas) # Simulate operation
            alternatives_bg['elz_h2'].economics(self.lifetime, self.discount, self.carbon) # Calculate conversion cost
            alternatives_bg['elz_h2'].emissions(self.electricity.ems, self.carbon) # Calculate conversion climate impact
            # E-methane based on electrolytic hydrogen, catalytic methanation and direct air capture
            alternatives_bg['e-ch4'] = paths.Methanation(tech='cat', co2='dac', elz='pem', mode='alt', time=self.time_scen, dac=self.dac)                        
            alternatives_bg['e-ch4'].operation(self.electricity, self.biogas) # Simulate operation
            alternatives_bg['e-ch4'].economics(self.lifetime, self.discount, self.carbon) # Calculate conversion cost
            alternatives_bg['e-ch4'].emissions(self.electricity.ems, self.carbon) # Calculate conversion climate impact
            
            # Re-calculate pathway cost and climate impact
            pathways_bg = {}
            for conv_name, conv_cls in self.conversions_bg.items():
                for dist_name, dist_cls in self.distributions_bg.items():
                    for use_name, use_cls in self.end_uses_bg.items():
                        # Skip infeasible pathway combinations
                        if conv_cls.gas_type == 'ch4' and dist_name == 'grid_ref': # Refurbished methane grid not investigated
                            continue
                        # Skip distribution pathways due to gas scenario
                        if conv_cls.gas_type == 'ch4' and dist_name not in self.gas.ch4_dist:
                            continue
                        elif conv_cls.gas_type == 'h2' and dist_name not in self.gas.h2_dist:
                            continue
                        # Create a copy of distribution class for the specific pathway
                        pw_conv = copy.deepcopy(conv_cls)
                        # Simulate conversion system operation
                        pw_conv.operation(self.electricity, self.biogas)
                        # Calculate conversion cost
                        pw_conv.economics(self.lifetime, self.discount, self.carbon)
                        # Calculate conversion climate impact
                        pw_conv.emissions(self.electricity.ems, self.carbon)
                        # Create a copy of distribution class for the specific pathway
                        pw_dist = copy.deepcopy(dist_cls)
                        # Calculate distribution cost
                        pw_dist.economics(pw_conv.gas_type, pw_conv.mode, pw_conv.gas_hr, pw_conv.gas_yr, self.electricity.price_base, self.biogas.bg_flh, self.electricity.flh_flex, pw_conv.p_out, self.lifetime, self.discount)
                        # Calculate distribution climate impact
                        pw_dist.emissions(self.electricity.ems, self.biogas)
                        # Create a copy of distribution class for the specific pathway
                        pw_use = copy.deepcopy(use_cls)
                        # Calculate end-use cost (not implemented, could be used if we need storage etc. due to electricity/gas scenarios)
                        use_lcoe = 0
                        # pw_use.economics(pw_conv.gas_type)
                        # Calculate end-use climate impact
                        use_nci = 0
                        # Calculate distributed LCOE, NCI, NPC and lifetime NCI
                        deli_lcoe = pw_conv.prod_lcoe + pw_dist.dist_lcoe
                        deli_nci =  pw_conv.prod_nci + pw_dist.dist_nci  
                        deli_npc = pw_conv.prod_npc + pw_dist.dist_npc
                        deli_nci_life = pw_conv.prod_nci_life + pw_dist.dist_nci_life
                        deli_bcmp_prod = pw_conv.bcmp_prod + pw_dist.bcmp_prod
                        # Calculate carbon abatement cost for end use and substitution cost for alternative low-carbon pathway
                        pw_use.carbon_abatement(pw_conv.gas_type, deli_lcoe, deli_nci, pw_conv.bg_eff, deli_npc, deli_nci_life, pw_conv.gas_yr, self.lifetime, self.electricity.price_base, pw_dist.p_o, self.carbon)
                        total_lcoe = deli_lcoe
                        total_nci =  deli_nci
                        total_npc = pw_use.tot_npc
                        total_nci_life = deli_nci_life
                        total_bcmp_prod = deli_bcmp_prod
                        pw_use.competitiveness(alternatives_bg)
                        # Store pathway data
                        pathway = f"{conv_name}__{dist_name}__{use_name}"
                        pathways_bg[pathway] = {
                            'LCOE': total_lcoe,
                            'LCOX': pw_use.pw_lcox,
                            'NPC deli': deli_npc,
                            'NPC total': pw_use.pw_npc,
                            'NPC ref': pw_use.pw_ref_npc,
                            'NPC diff': pw_use.pw_npc - pw_use.pw_ref_npc,
                            # 'NCI': total_nci,
                            # 'NCI life': total_nci_life,
                            'CAC': pw_use.pw_cac,
                            'LCCA': pw_use.pw_lcca,
                            'Avoided CO2': pw_use.pw_co2_avoided,
                            # 'BCMP': pw_use.pw_d_ems_bg,
                            # 'BCMP prod': total_bcmp_prod,
                            'CAC diff (EL)': pw_use.cac_diff[0],
                            'CAC diff (e-H2)': pw_use.cac_diff[1],
                            'CAC diff (e-CH4)': pw_use.cac_diff[2],
                            'BCI (EL)': pw_use.bci[0],
                            'BCI (e-H2)': pw_use.bci[1],
                            'BCI (e-CH4)': pw_use.bci[2],
                            # 'Conversion': pw_conv,
                            # 'Distribution': pw_dist,
                            # 'End-use': pw_use
                        }
                        
                        # Store KPI based on end-use and biogas price
                        if use_name not in self.total_bg:
                            self.total_bg[use_name] = {}   # Prepare a sub-sub-dictionary for end-use
                        key = f'BG: {bg}'
                        if key not in self.total_bg[use_name]:
                            self.total_bg[use_name][key] = {}   # Prepare a sub-dictionary for biogas price
                        self.total_bg[use_name][key][conv_name] = (pathways_bg[pathway][kpi], pathways_bg[pathway]['LCOE'])
            
       # Convert dictionary to dataframe for simpler plotting         
        rows = []
        for use_key, bg_key in self.total_bg.items():
            # Extract biogas price from key string
            use = use_key
            # bg = map(int, bg_key.replace("EP:", ""))
            for bg_price, conversion in bg_key.items():
                
                for tech, kpis in conversion.items():
                    row = {'Scenario': self.name, 'End-use': use_key, 'Biogas price': bg_price, 'Conversion': tech, f'{kpi}': kpis[0], 'LCOE': kpis[1]}
                # row.update(metrics)  # add KPI columns
                    rows.append(row)

        self.bg_sens = pd.DataFrame(rows)
        
        # Restore original value
        self.biogas.price = scen_bg_price # [€/MWh]
                

    def ems_sens(self, kpi, ems_min, ems_max, cac_mode):
        # Electricity emissions analysis
        # Save original value
        scen_el_ems = self.electricity.ems
        self.total_ems = {}
        self.alt_ems = {}
        for em in range(ems_min, ems_max+1, 10):
            # Set parameter values    
            self.electricity.ems = em # [€/MWh]
            
            # Re-create conversion technologies
            self.conversions_em = {}
            for conv in self.conversion:
                # Biogas upgrading
                if 'upgr' in conv:
                    upgr_tech = conv.split('_')[1] # What upgrading technology?
                    upgr_mode = conv.split('_')[2] # What operational mode?
                    self.conversions_em[conv] = paths.Upgrading(upgr_tech, upgr_mode, self.time_scen)
                # Methanation
                elif 'meth' in conv:
                    meth_tech = conv.split('_')[1] # What methanation technology?
                    meth_co2 = conv.split('_')[2] # What CO2 source?
                    meth_elz = conv.split('_')[3] # What electrolyzer?
                    meth_mode = conv.split('_')[4] # What operational mode?
                    self.conversions_em[conv] = paths.Methanation(meth_tech, meth_co2, meth_elz, meth_mode, self.time_scen, self.dac)
                # SMR
                elif 'smr' in conv:
                    smr_tech = conv.split('_')[1] # What SMR technology?
                    smr_gas = conv.split('_')[2] # What concept (upgraded biogas or not)?
                    smr_mode = conv.split('_')[3] # What operational mode?
                    self.conversions_em[conv] = paths.Reforming(smr_tech, smr_gas, smr_mode, self.time_scen)
                # Methane pyrolysis
                elif 'mp' in conv:
                    mp_tech = conv.split('_')[1] # What MP technology?
                    mp_mode = conv.split('_')[2] # What operational mode?
                    self.conversions_em[conv] = paths.Pyrolysis(mp_tech, mp_mode, self.time_scen)
                # Electrolysis
                elif 'elz' in conv and 'meth' not in conv:
                    elz_tech = conv.split('_')[1] # What electrolyzer technology?
                    elz_mode = conv.split('_')[2] # What operational mode?
                    self.conversions_em[conv] = paths.Electrolysis(elz_tech, elz_mode, self.time_scen)
                    
                
            # PUT FLEXIBILITY MODE(?) IN DISTRIBUTION BASED ON CONVERSION (HOW?)
            # Create distribution technologies (based on pathway or gas scenario)
            self.distributions_em = {}
            # if 
            for dist in self.distribution:
                # Road distribution
                if 'road' in dist:
                    road_tech = dist.split('_')[1]
                    self.distributions_em[dist] = paths.Road(road_tech, self.gas_distribution, self.time_scen)            
                # Gas grid distribution
                if 'grid' in dist:
                    grid_tech = dist.split('_')[1]
                    self.distributions_em[dist] = paths.Grid(grid_tech, self.gas_distribution, self.time_scen) 
                
                
            # Create end-uses (Gas infrastructure could be relevant to implement into end-uses, e.g. CH4- or H2-based processes. Or should we simply assume that both options exist regardless?)
            self.end_uses_em = {}
            for use in self.end_use:
                # Heavy-duty road transport (assuming gaseous H2)
                if 'hdr' in use:
                    self.end_uses_em[use] = paths.Trucks(self.time_scen, self.gas_scen, self.electricity, cac_mode)
                # Maritime transport
                if 'shp' in use:
                    self.end_uses_em[use] = paths.Shipping(self.time_scen, self.gas_scen, cac_mode)
                # Steel
                if 'stl' in use:
                    if 'ccs' in use:
                        self.end_uses_em[use] = paths.Steel(self.gas_scen, cac_mode, use_ccs='yes') 
                    else:
                        self.end_uses_em[use] = paths.Steel(self.gas_scen, cac_mode, use_ccs='no')  
                # Ammonia
                if 'nh3' in use:
                    if 'ccs' in use:
                        self.end_uses_em[use] = paths.Ammonia(self.time_scen, self.electricity, self.gas_scen, cac_mode, use_ccs='yes') 
                    else:
                        self.end_uses_em[use] = paths.Ammonia(self.time_scen, self.electricity, self.gas_scen, cac_mode, use_ccs='no')   
                # Methanol
                if 'meoh' in use:
                    if 'ccs' in use:
                        self.end_uses_em[use] = paths.Methanol(self.time_scen, self.electricity, self.dac, self.gas_scen, cac_mode, use_ccs='yes')
                    else:
                        self.end_uses_em[use] = paths.Methanol(self.time_scen, self.electricity, self.dac, self.gas_scen, cac_mode, use_ccs='no')
                # Industrial heating
                # if 'ht' in use:
                    # self.end_uses[use] = paths.Heating(self.time_scen, self.gas_scen, cac_mode)  
                # Electricity generation
                if 'pow' in use:
                    if 'ccs' in use:
                        self.end_uses_em[use] = paths.Power(self.time_scen, self.gas_scen, cac_mode, use_ccs='yes')
                    else:
                        self.end_uses_em[use] = paths.Power(self.time_scen, self.gas_scen, cac_mode, use_ccs='no')
                # Combined heat and power generation
                if 'chp' in use:
                    if 'ccs' in use:
                        self.end_uses_em[use] = paths.CHP(self.time_scen, self.gas_scen, self.carbon, cac_mode, use_ccs='yes')
                    else:
                        self.end_uses_em[use] = paths.CHP(self.time_scen, self.gas_scen, self.carbon, cac_mode, use_ccs='no')
            
            # Re-create alternative low-carbon technologies
            alternatives_em = {}
            # Electrolytic hydrogen (large-scale, on-site?)
            alternatives_em['elz_h2'] = paths.Electrolysis(tech='pem', mode='alt', time=self.time_scen) # Create alternative class instance
            alternatives_em['elz_h2'].operation(self.electricity, self.biogas) # Simulate operation
            alternatives_em['elz_h2'].economics(self.lifetime, self.discount, self.carbon) # Calculate conversion cost
            alternatives_em['elz_h2'].emissions(self.electricity.ems, self.carbon) # Calculate conversion climate impact
            # E-methane based on electrolytic hydrogen, catalytic methanation and direct air capture
            alternatives_em['e-ch4'] = paths.Methanation(tech='cat', co2='dac', elz='pem', mode='alt', time=self.time_scen, dac=self.dac)                        
            alternatives_em['e-ch4'].operation(self.electricity, self.biogas) # Simulate operation
            alternatives_em['e-ch4'].economics(self.lifetime, self.discount, self.carbon) # Calculate conversion cost
            alternatives_em['e-ch4'].emissions(self.electricity.ems, self.carbon) # Calculate conversion climate impact
            
            # Re-calculate pathway cost and climate impact
            pathways_ems = {}
            for conv_name, conv_cls in self.conversions_em.items():
                for dist_name, dist_cls in self.distributions_em.items():
                    for use_name, use_cls in self.end_uses_em.items():
                        # Skip infeasible pathway combinations
                        if conv_cls.gas_type == 'ch4' and dist_name == 'grid_ref': # Refurbished methane grid not investigated
                            continue
                        # Skip distribution pathways due to gas scenario
                        if conv_cls.gas_type == 'ch4' and dist_name not in self.gas.ch4_dist:
                            continue
                        elif conv_cls.gas_type == 'h2' and dist_name not in self.gas.h2_dist:
                            continue
                        # Create a copy of distribution class for the specific pathway
                        pw_conv = copy.deepcopy(conv_cls)
                        # Simulate conversion system operation
                        pw_conv.operation(self.electricity, self.biogas)
                        # Calculate conversion cost
                        pw_conv.economics(self.lifetime, self.discount, self.carbon)
                        # Calculate conversion climate impact
                        pw_conv.emissions(self.electricity.ems, self.carbon)
                        # Create a copy of distribution class for the specific pathway
                        pw_dist = copy.deepcopy(dist_cls)
                        # Calculate distribution cost
                        pw_dist.economics(pw_conv.gas_type, pw_conv.mode, pw_conv.gas_hr, pw_conv.gas_yr, self.electricity.price_base, self.biogas.bg_flh, self.electricity.flh_flex, pw_conv.p_out, self.lifetime, self.discount)
                        # Calculate distribution climate impact
                        pw_dist.emissions(self.electricity.ems, self.biogas)
                        # Create a copy of distribution class for the specific pathway
                        pw_use = copy.deepcopy(use_cls)
                        # Calculate end-use cost (not implemented, could be used if we need storage etc. due to electricity/gas scenarios)
                        use_lcoe = 0
                        # pw_use.economics(pw_conv.gas_type)
                        # Calculate end-use climate impact
                        use_nci = 0
                        # Calculate distributed LCOE, NCI, NPC and lifetime NCI
                        deli_lcoe = pw_conv.prod_lcoe + pw_dist.dist_lcoe
                        deli_nci =  pw_conv.prod_nci + pw_dist.dist_nci  
                        deli_npc = pw_conv.prod_npc + pw_dist.dist_npc
                        deli_nci_life = pw_conv.prod_nci_life + pw_dist.dist_nci_life
                        deli_bcmp_prod = pw_conv.bcmp_prod + pw_dist.bcmp_prod
                        # Calculate carbon abatement cost for end use and substitution cost for alternative low-carbon pathway
                        pw_use.carbon_abatement(pw_conv.gas_type, deli_lcoe, deli_nci, pw_conv.bg_eff, deli_npc, deli_nci_life, pw_conv.gas_yr, self.lifetime, self.electricity.price_base, pw_dist.p_o, self.carbon)
                        total_lcoe = deli_lcoe
                        total_nci =  deli_nci
                        total_npc = pw_use.tot_npc
                        total_nci_life = deli_nci_life
                        total_bcmp_prod = deli_bcmp_prod
                        pw_use.competitiveness(alternatives_em)
                        # Store pathway data
                        pathway = f"{conv_name}__{dist_name}__{use_name}"
                        pathways_ems[pathway] = {
                            'LCOE': total_lcoe,
                            'LCOX': pw_use.pw_lcox,
                            'NPC deli': deli_npc,
                            'NPC total': pw_use.pw_npc,
                            'NPC ref': pw_use.pw_ref_npc,
                            'NPC diff': pw_use.pw_npc - pw_use.pw_ref_npc,
                            # 'NCI': total_nci,
                            # 'NCI life': total_nci_life,
                            'CAC': pw_use.pw_cac,
                            'LCCA': pw_use.pw_lcca,
                            'Avoided CO2': pw_use.pw_co2_avoided,
                            # 'BCMP': pw_use.pw_d_ems_bg,
                            # 'BCMP prod': total_bcmp_prod,
                            'CAC diff (EL)': pw_use.cac_diff[0],
                            'CAC diff (e-H2)': pw_use.cac_diff[1],
                            'CAC diff (e-CH4)': pw_use.cac_diff[2],
                            'BCI (EL)': pw_use.bci[0],
                            'BCI (e-H2)': pw_use.bci[1],
                            'BCI (e-CH4)': pw_use.bci[2],
                            # 'Conversion': pw_conv,
                            # 'Distribution': pw_dist,
                            # 'End-use': pw_use
                        }
                        
                        # Store KPI based on end-use and biogas price
                        if use_name not in self.total_ems:
                            self.total_ems[use_name] = {}   # Prepare a sub-sub-dictionary for end-use
                            self.alt_ems[use_name] = {}   # Prepare a sub-sub-dictionary for end-use
                        key = f'EM: {em}'
                        if key not in self.total_ems[use_name]:
                            self.total_ems[use_name][key] = {}   # Prepare a sub-dictionary for electricity emissions
                            self.alt_ems[use_name][key] = {}   # Prepare a sub-dictionary for electricity emissions
                        self.total_ems[use_name][key][conv_name] = (pathways_ems[pathway][kpi])
                        self.alt_ems[use_name][key][conv_name] = (pw_use.alt_tot_co2_avoided_el, pw_use.alt_tot_co2_avoided_elz, pw_use.alt_tot_co2_avoided_meth)
            
       # Convert dictionary to dataframe for simpler plotting         
        rows = []
        for use_key, em_key in self.total_ems.items():
            # Extract biogas price from key string
            use = use_key
            # bg = map(int, bg_key.replace("EP:", ""))
            for em_factor, conversion in em_key.items():
                
                for tech, kpis in conversion.items():
                    row = {'Scenario': self.name, 'End-use': use_key, 'Electricity emissions': em_factor, 'Conversion': tech, f'{kpi}': kpis}
                # row.update(metrics)  # add KPI columns
                    rows.append(row)

        self.em_sens = pd.DataFrame(rows)
        
        rows_alt = []
        for use_key, em_key in self.alt_ems.items():
            # Extract biogas price from key string
            use = use_key
            # bg = map(int, bg_key.replace("EP:", ""))
            for em_factor, conversion in em_key.items():
                
                for tech, kpis in conversion.items():
                    row_alt = {'Scenario': self.name, 'End-use': use_key, 'Electricity emissions': em_factor, 'Conversion': tech, f'El {kpis}': kpis[0], f'Elz {kpis}': kpis[1], f'Meth {kpis}': kpis[2]}
                # row.update(metrics)  # add KPI columns
                    rows_alt.append(row_alt)
                    
        self.em_sens_alt = pd.DataFrame(rows_alt)
        
        # Restore original value
        self.electricity.ems = scen_el_ems




     

                    


                    
        
        
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    