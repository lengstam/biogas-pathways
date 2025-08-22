# -*- coding: utf-8 -*-
"""
Created on Fri Apr 25 15:42:23 2025

@author: enls0001
"""

"""
Description...
"""

import pathways as paths
import copy


class Biogas():
    """
    Description...
    """
    # Class attributes
    bg_flh = 8000
    bg_co2_frac = 0.37

    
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
                self.price = 75 # [€/MWh]
                self.ems = 50 # [kgCO2eq/MWh]
            elif time == 'lt':
                self.bg_size = 250 # [Nm3/h]
                self.bg_ch4_hr = self.bg_size * (1-self.bg_co2_frac) / 0.0224 # [mol/h]
                self.bg_co2_hr = self.bg_size * self.bg_co2_frac / 0.0224 # [mol/h]
                self.bg_ch4_yr = self.bg_ch4_hr * self.bg_flh * 16 / 1000 # [kg/yr]
                self.bg_co2_yr = self.bg_co2_hr * self.bg_flh * 44 / 1000 # [kg/yr]
                self.price = 75 # [€/MWh]
                self.ems = 50 # [kgCO2eq/MWh]
        elif scenario == "lrg":
            if time == 'st':
                self.bg_size = 1500 # [Nm3/h]
                self.bg_ch4_hr = self.bg_size * (1-self.bg_co2_frac) / 0.0224 # [mol/h]
                self.bg_co2_hr = self.bg_size * self.bg_co2_frac / 0.0224 # [mol/h]
                self.bg_ch4_yr = self.bg_ch4_hr * self.bg_flh * 16 / 1000 # [kg/yr]
                self.bg_co2_yr = self.bg_co2_hr * self.bg_flh * 44 / 1000 # [kg/yr]
                self.price = 50 # [€/MWh]
                self.ems = 50 # [kgCO2eq/MWh]
            elif time == 'lt':
                self.bg_size = 1500 # [Nm3/h]
                self.bg_ch4_hr = self.bg_size * (1-self.bg_co2_frac) / 0.0224 # [mol/h]
                self.bg_co2_hr = self.bg_size * self.bg_co2_frac / 0.0224 # [mol/h]
                self.bg_ch4_yr = self.bg_ch4_hr * self.bg_flh * 16 / 1000 # [kg/yr]
                self.bg_co2_yr = self.bg_co2_hr * self.bg_flh * 44 / 1000 # [kg/yr]
                self.price = 50 # [€/MWh]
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
                self.co2_value = 120 # [€/tCO2]
                self.co2_chain_leakage = 0.01
                self.co2_cdr_cost = 100 # [€/tCO2]
                self.co2_ems = 0 # [tCO2/tCO2eq]
                # Solid
                self.mpc_value = self.co2_value * 44/12 # [€/tMPC]
                self.mpc_chain_leakage = 0.1
                self.mpc_cdr_cost = 20 # [€/tMPC] 
                self.mpc_ems = 0 # [tCO2/tMPC]
            elif time == 'lt':
                # Gaseous
                self.co2_value = 120 # [€/tCO2]
                self.co2_chain_leakage = 0.01
                self.co2_cdr_cost = 70 # [€/tCO2]
                self.co2_ems = 0 # [tCO2/tCO2eq]
                # Solid
                self.mpc_value = self.co2_value * 44/12 # [€/tMPC]
                self.mpc_chain_leakage = 0.1
                self.mpc_cdr_cost = 10 # [€/tMPC] 
                self.mpc_ems = 0 # [tCO2/tMPC]
        elif scenario == "hgh":
            if time == 'st':
                # Gaseous
                self.co2_value = 200 # [€/tCO2]
                self.co2_chain_leakage = 0.01
                self.co2_cdr_cost = 100 # [€/tCO2]
                self.co2_ems = 0 # [tCO2/tCO2eq]
                # Solid
                self.mpc_value = self.co2_value * 44/12 # [€/tMPC]
                self.mpc_chain_leakage = 0.1
                self.mpc_cdr_cost = 20 # [€/tMPC]
                self.mpc_ems = 0 # [tCO2/tMPC]
            if time == 'lt':
                # Gaseous
                self.co2_value = 300 # [€/tCO2]
                self.co2_chain_leakage = 0.01
                self.co2_cdr_cost = 70 # [€/tCO2]
                self.co2_ems = 0 # [tCO2/tCO2eq]
                # Solid
                self.mpc_value = self.co2_value * 44/12 # [€/tMPC]
                self.mpc_chain_leakage = 0.1
                self.mpc_cdr_cost = 10 # [€/tMPC]
                self.mpc_ems = 0 # [tCO2/tMPC]
            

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
                self.price_base = 60 # [€/MWh] Price for non-flexible end-use
                self.price_balance = 0 # [€/MWx?] Payment for balancing services
                self.ems = 30 # [kgCO2eq/MWh]
                self.flh_flex = 4000 # [hrs/yr]
                self.bg_st_days_base = 0 # [days]
                self.bg_st_days_flex = 5 # [days]
            elif time == 'lt':
                self.price_flex = 25 # [€/MWh]
                self.price_base = 75 # [€/MWh] Price for non-flexible end-use
                self.price_balance = 0 # [€/MWx?] Payment for balancing services
                self.ems = 30 # [kgCO2eq/MWh]
                self.flh_flex = 4000 # [hrs/yr]
                self.bg_st_days_base = 0 # [days]
                self.bg_st_days_flex = 5 # [days]
        elif scenario == "hi":
            if time == 'st':
                self.price_flex = 50 # [€/MWh]
                self.price_base = 100 # [€/MWh] Price for non-flexible end-use
                self.price_balance = 0 # [€/MWx?] Payment for balancing services
                self.ems = 30 # [kgCO2eq/MWh]
                self.flh_flex = 4000 # [hrs/yr]
                self.bg_st_days_base = 0 # [days]
                self.bg_st_days_flex = 5 # [days]
            elif time == 'lt':
                self.price_flex = 40 # [€/MWh]
                self.price_base = 120 # [€/MWh] Price for non-flexible end-use
                self.price_balance = 0 # [€/MWx?] Payment for balancing services
                self.ems = 30 # [kgCO2eq/MWh]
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
            self.ch4_dist = ['road_cmp']
            self.h2_dist = ['grid_ext']
        elif scenario == "nan":
            # Included distribution technologies in no grid scenario
            self.scen = 'nan'
            self.ch4_dist = ['road_cmp']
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
            self.distance = 50 # [km]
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
            self.cost = 500 # [€/tCO2]
            self.el = 0 # [kWh/tCO2]
        elif time == 'lt':
            self.cost = 150 # [€/tCO2]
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
                self.end_uses[use] = paths.Steel(self.gas_scen, cac_mode)  
            # Ammonia
            if 'nh3' in use:
                self.end_uses[use] = paths.Ammonia(self.time_scen, self.electricity, self.gas_scen, cac_mode)   
            # Methanol
            if 'meoh' in use:
                self.end_uses[use] = paths.Methanol(self.time_scen, self.electricity, self.dac, self.gas_scen, cac_mode)
            # Industrial heating
            # if 'ht' in use:
                # self.end_uses[use] = paths.Heating(self.time_scen, self.gas_scen, cac_mode)  
            # Electricity generation
            if 'pow' in use:
                self.end_uses[use] = paths.Power(self.time_scen, self.gas_scen, cac_mode)
            # Combined heat and power generation
            if 'chp' in use:
                self.end_uses[use] = paths.CHP(self.time_scen, self.gas_scen, self.carbon, cac_mode)

        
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
                    pw_dist.economics(pw_conv.gas_type, pw_conv.mode, pw_conv.gas_hr, pw_conv.gas_yr, self.electricity.price_base, self.lifetime, self.discount)
                    # Calculate distribution climate impact
                    pw_dist.emissions()
                    # Create a copy of distribution class for the specific pathway
                    pw_use = copy.deepcopy(use_cls)
                    # Calculate end-use cost (not implemented, could be used if we need storage etc. due to electricity/gas scenarios)
                    use_lcoe = 0
                    # pw_use.economics(pw_conv.gas_type)
                    # Calculate end-use climate impact
                    use_nci = 0
                    # Calculate distributed LCOE and NCI
                    total_lcoe = pw_conv.prod_lcoe + pw_dist.dist_lcoe
                    total_nci =  pw_conv.prod_nci + pw_dist.dist_nci                    
                    # Calculate carbon abatement cost for end use and substitution cost for alternative low-carbon pathway
                    pw_use.carbon_abatement(pw_conv.gas_type, total_lcoe, total_nci, pw_conv.bg_eff)
                    pw_use.competitiveness(self.alternatives)
                    # Store pathway data
                    pathway = f"{conv_name}__{dist_name}__{use_name}"
                    self.pathways[pathway] = {
                        'LCOE': total_lcoe,
                        'NCI': total_nci,
                        'CAC': pw_use.pw_cac,
                        'CAC per BG': pw_use.pw_cac_bg,
                        'BCMP': pw_use.pw_d_ems_bg,
                        'a-CAC (EL)': pw_use.acacs[0],
                        'a-CAC (e-H2)': pw_use.acacs[1],
                        'a-CAC (e-CH4)': pw_use.acacs[2],
                        'BCI (EL)': pw_use.bci[0],
                        'BCI (e-H2)': pw_use.bci[1],
                        'BCI (e-CH4)': pw_use.bci[2],
                        'Conversion': pw_conv,
                        'Distribution': pw_dist,
                        'End-use': pw_use
                    }
        

        
        
                






     

                    


                    
        
        
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    