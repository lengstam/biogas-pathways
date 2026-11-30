# -*- coding: utf-8 -*-
"""
Created on Sun Apr 27 16:33:04 2025

@author: enls0001
"""

"""
Script containing biogas pathway technology classes.
"""

import kpis as kpi
import math

""" CONVERSION CLASSES """

class Upgrading():
    """
    Description...
    """
    heat_price = 30 # [€/MWh]
    heating_ems = 30 # [kgCO2eq/MWh]
    
    
    def __init__(self, tech, mode, time):
        """
        Creating instance of upgrading class for a specific technology type.
        
        Comments:
            - Heat price should be specified outside?

        Parameters
        ----------
        tech : str
            Upgrading technology type, amine scrubbing (as) or membrane (me)

        Returns
        -------
        None.

        """
        self.gas_type = 'ch4'
        self.mode = mode
        # Upgrading parameters
        if tech == "as":
            self.p_out = 1 # bar
            if time == 'st': # Short-term values
                self.co2_cap_rate = 0.99
                self.el_dem = 0.1 # [kWh/Nm3]
                self.heat_dem = 0.5 # [kWh/Nm3]
                self.capex_cost = 2780 # [€/(Nm3/h)]
                self.capex_ref = 1500 # [Nm3/h]
                self.sf = 1
                self.sf_flex = 0.5
                self.opex_fix = 5 # [% of CAPEX]
            elif time == 'lt':
                self.co2_cap_rate = 0.99
                self.el_dem = 0.1 # [kWh/Nm3]
                self.heat_dem = 0.5 # [kWh/Nm3]
                self.capex_cost = 1560 # [€/(Nm3/h)]
                self.capex_ref = 1500 # [Nm3/h]
                self.sf = 1
                self.sf_flex = 0.5
                self.opex_fix = 5 # [% of CAPEX]
            else:
                print(f"{time} is not a valid time horizon.")
                return
        elif tech == "me":
            self.p_out = 1 # bar
            if time == 'st':
                self.co2_cap_rate = 0.98
                self.el_dem = 0.3 # [kWh/Nm3]
                self.heat_dem = 0 # [kWh/Nm3]
                self.capex_cost = 2000 # [€/(Nm3/h)]
                self.capex_ref = 1500 # [Nm3/h]
                self.sf = 1
                self.sf_flex = 0.5
                self.opex_fix = 5 # [% of CAPEX]
            elif time == 'lt':
                self.co2_cap_rate = 0.98
                self.el_dem = 0.3 # [kWh/Nm3]
                self.heat_dem = 0 # [kWh/Nm3]
                self.capex_cost = 1250 # [€/(Nm3/h)]
                self.capex_ref = 1500 # [Nm3/h]
                self.sf = 1
                self.sf_flex = 0.5
                self.opex_fix = 5 # [% of CAPEX]
            else:
                print(f"{time} is not a valid time horizon.")
                return
        else:
            print(f"{tech} is not a valid upgrading technology.")
            return
        
    def operation(self, elec, biogas):
        """
        Calculating conversion system operaion parameters.

        Parameters
        ----------
        flh : TYPE
            DESCRIPTION.
        bg_size : TYPE
            DESCRIPTION.
        bg_flh : TYPE
            DESCRIPTION.
        bg_ch4_hr : TYPE
            DESCRIPTION.
        bg_co2_hr : TYPE
            DESCRIPTION.

        Returns
        -------
        None.

        """
        # Saving inputs
        if self.mode == 'base':
            self.flh = biogas.bg_flh
            self.el_price = elec.price_base
            self.bg_st_days = elec.bg_st_days_base
        elif self.mode == 'flex':
            self.flh = elec.flh_flex
            self.el_price = elec.price_flex
            self.bg_st_days = elec.bg_st_days_flex
        self.biogas = biogas
        # Calculations
        self.gas_hr = (self.biogas.bg_flh/self.flh) * self.biogas.bg_ch4_hr * 16 / 1000 # [kg/h]
        self.gas_yr = self.gas_hr * self.flh # [kg/yr]
        self.gas_yr_en = self.gas_yr * 13.9 # [kWh/yr]
        self.co2_cap_hr = (self.biogas.bg_flh/self.flh) * self.biogas.bg_co2_hr * self.co2_cap_rate * 44 / 1000 # [kg/h]
        self.co2_ems_bio_hr = ((self.biogas.bg_flh/self.flh) * self.biogas.bg_co2_hr * 44 / 1000) - self.co2_cap_hr # [kg/h]
        self.co2_cap_yr = self.co2_cap_hr * self.flh # [kg/yr]
        self.co2_ems_bio_yr = self.co2_ems_bio_hr * self.flh # [kg/yr]
        self.el_hr = self.biogas.bg_size * (self.biogas.bg_flh/self.flh) * self.el_dem # [kW]
        self.el_yr = self.el_hr * self.flh # [kWh/yr]
        self.heat_hr = self.biogas.bg_size * (self.biogas.bg_flh/self.flh) * self.heat_dem # [kW]
        self.heat_yr = self.heat_hr * self.flh # [kWh/yr]
        self.bg_eff = self.gas_yr / self.biogas.bg_ch4_yr
        # For efficiency calculations
        self.el_cons_yr = self.el_yr
        self.ht_cons_yr = self.heat_yr
        self.out_eff = self.gas_yr * 13.9 / ((self.biogas.bg_ch4_yr * 13.9) + self.el_cons_yr + self.ht_cons_yr)
        
    def economics(self, lifetime, discount, carbon):
        """
        Calculating technology costs.

        Parameters
        ----------
        bg_price : TYPE
            DESCRIPTION.
        bg_st_days : TYPE
            DESCRIPTION.
        bg_st_capex_cost : TYPE
            DESCRIPTION.
        bg_st_opex_fix : TYPE
            DESCRIPTION.

        Returns
        -------
        None.

        """
        self.carbon = carbon
        self.lifetime = lifetime
        # Technology
        self.capex = self.capex_ref * self.capex_cost * (((self.biogas.bg_flh/self.flh)*self.biogas.bg_size/self.capex_ref)**self.sf) # [€]
        if self.mode == 'flex':
            self.capex = self.capex_ref * self.capex_cost * ((self.biogas.bg_size/self.capex_ref)**self.sf) # [€]
            self.capex = self.capex * (((self.biogas.bg_flh/self.flh)*self.biogas.bg_size/self.capex_ref)**self.sf_flex) # [€]
        self.opex = self.capex * self.opex_fix / 100 # [€/yr]
        self.el_cost = self.el_yr * self.el_price / 1000 # [€/yr]
        self.heat_cost = self.heat_yr * self.heat_price / 1000 # [€/MWh]
        self.opex_tot = self.opex + self.el_cost + self.heat_cost # [€/yr]
        # Biogas
        self.bg_cost = self.biogas.bg_ch4_yr * 13.9 * self.biogas.price / 1000 # [€/yr]
        if self.mode == 'base': # Exception since class can be called from other conversion classes
            self.bg_st_capex = 0 
            self.bg_st_opex = 0 
        else:
            self.bg_st_capex = self.biogas.bg_st_capex_cost * self.bg_st_days * 24 * self.biogas.bg_ch4_hr * 16 / 1000000 # [€] Biogas storage CAPEX
            self.bg_st_opex = self.bg_st_capex * self.biogas.bg_st_opex_fix / 100 # [€/yr]
        # Carbon
        self.cdr_cost = carbon.co2_cdr_cost * self.co2_cap_yr / 1000 # [€/yr]
        self.cdr_inc = carbon.co2_value * self.co2_cap_yr * (1-carbon.co2_chain_leakage) / 1000 # [€/yr]
        # LCOE
        self.prod_lcoe = kpi.lcoe(energy=self.gas_yr*13.9/1000, capex=self.capex+self.bg_st_capex, opex=self.opex_tot+self.bg_cost+self.bg_st_opex+self.cdr_cost, income=self.cdr_inc, disc_cost=0, disc_years=[], lt=lifetime, dr=discount/100) # [€/MWh]
        self.prod_lcom = kpi.lcoe(energy=self.gas_yr, capex=self.capex+self.bg_st_capex, opex=self.opex_tot+self.bg_cost+self.bg_st_opex+self.cdr_cost, income=self.cdr_inc, disc_cost=0, disc_years=[], lt=lifetime, dr=discount/100) # [€/kgCH4]
        self.prod_lcoe_no_cdr = kpi.lcoe(energy=self.gas_yr*13.9/1000, capex=self.capex+self.bg_st_capex, opex=self.opex_tot+self.bg_cost+self.bg_st_opex, income=0, disc_cost=0, disc_years=[], lt=lifetime, dr=discount/100) # [€/MWh]
        self.prod_lcom_no_cdr = kpi.lcoe(energy=self.gas_yr, capex=self.capex+self.bg_st_capex, opex=self.opex_tot+self.bg_cost+self.bg_st_opex, income=0, disc_cost=0, disc_years=[], lt=lifetime, dr=discount/100) # [€/kgCH4]
        # LCOE breakdown
        self.lcoe_bg = kpi.lcoe(energy=self.gas_yr*13.9/1000, capex=self.bg_st_capex, opex=self.bg_cost+self.bg_st_opex, income=0, disc_cost=0, disc_years=[], lt=lifetime, dr=discount/100) # [€/MWh]
        self.lcoe_tech = kpi.lcoe(energy=self.gas_yr*13.9/1000, capex=self.capex, opex=self.opex, income=0, disc_cost=0, disc_years=[], lt=lifetime, dr=discount/100) # [€/MWh]
        self.lcoe_el = kpi.lcoe(energy=self.gas_yr*13.9/1000, capex=0, opex=self.el_cost, income=0, disc_cost=0, disc_years=[], lt=lifetime, dr=discount/100) # [€/MWh]
        self.lcoe_cdr = kpi.lcoe(energy=self.gas_yr*13.9/1000, capex=0, opex=self.cdr_cost, income=0, disc_cost=0, disc_years=[], lt=lifetime, dr=discount/100) # [€/MWh]
        self.lcoe_cdr_neg = kpi.lcoe(energy=self.gas_yr*13.9/1000, capex=0, opex=0, income=self.cdr_inc, disc_cost=0, disc_years=[], lt=lifetime, dr=discount/100) # [€/MWh]
        self.lcoe_o2 = kpi.lcoe(energy=self.gas_yr*13.9/1000, capex=0, opex=0, income=0, disc_cost=0, disc_years=[], lt=lifetime, dr=discount/100) # [€/MWh]
        self.bg_energy_factor = kpi.lcoe(energy=self.biogas.bg_ch4_yr*13.9/1000, capex=1, opex=0, income=0, disc_cost=0, disc_years=[], lt=lifetime, dr=discount/100) # [/MWh]
        # Net present cost
        self.prod_npc = kpi.npc(capex=self.capex+self.bg_st_capex, opex=self.opex_tot+self.bg_cost+self.bg_st_opex+self.cdr_cost, income=self.cdr_inc, disc_cost=0, disc_years=[], lt=lifetime, dr=discount/100)
        self.prod_npc_no_cdr = kpi.npc(capex=self.capex+self.bg_st_capex, opex=self.opex_tot+self.bg_cost+self.bg_st_opex, income=0, disc_cost=0, disc_years=[], lt=lifetime, dr=discount/1000)
        self.prod_cdr_npc = kpi.npc(capex=0, opex=0, income=self.cdr_inc, disc_cost=0, disc_years=[], lt=lifetime, dr=discount/100)
        self.prod_npc_bg = kpi.npc(capex=self.bg_st_capex, opex=self.bg_cost+self.bg_st_opex, income=0, disc_cost=0, disc_years=[], lt=lifetime, dr=discount/100)
        self.prod_npc_tech = kpi.npc(capex=self.capex, opex=self.opex + self.heat_cost, income=0, disc_cost=0, disc_years=[], lt=lifetime, dr=discount/100)
        self.prod_npc_el = kpi.npc(capex=0, opex=self.el_cost, income=0, disc_cost=0, disc_years=[], lt=lifetime, dr=discount/100)
        self.prod_npc_cdr = kpi.npc(capex=0, opex=self.cdr_cost, income=0, disc_cost=0, disc_years=[], lt=lifetime, dr=discount/100)
        self.prod_npc_co2 = kpi.npc(capex=0, opex=0, income=self.cdr_inc, disc_cost=0, disc_years=[], lt=lifetime, dr=discount/100)
        self.prod_npc_bp = kpi.npc(capex=0, opex=0, income=0, disc_cost=0, disc_years=[], lt=lifetime, dr=discount/100)
        self.prod_npc_mpc = kpi.npc(capex=0, opex=0, income=0, disc_cost=0, disc_years=[], lt=lifetime, dr=discount/100)
        # Net present cost per BG
        self.prod_npc_bg = kpi.npc(capex=self.capex+self.bg_st_capex, opex=self.opex_tot+self.bg_cost+self.bg_st_opex+self.cdr_cost, income=self.cdr_inc, disc_cost=0, disc_years=[], lt=lifetime, dr=discount/100) * self.bg_energy_factor
        self.prod_npc_no_cdr_bg = kpi.npc(capex=self.capex+self.bg_st_capex, opex=self.opex_tot+self.bg_cost+self.bg_st_opex, income=0, disc_cost=0, disc_years=[], lt=lifetime, dr=discount/1000) * self.bg_energy_factor
        self.prod_cdr_npc_bg = kpi.npc(capex=0, opex=0, income=self.cdr_inc, disc_cost=0, disc_years=[], lt=lifetime, dr=discount/100) * self.bg_energy_factor
        self.prod_npc_bg_bg = kpi.npc(capex=self.bg_st_capex, opex=self.bg_cost+self.bg_st_opex, income=0, disc_cost=0, disc_years=[], lt=lifetime, dr=discount/100) * self.bg_energy_factor
        self.prod_npc_tech_bg = kpi.npc(capex=self.capex, opex=self.opex, income=0, disc_cost=0, disc_years=[], lt=lifetime, dr=discount/100) * self.bg_energy_factor
        self.prod_npc_heat_bg = kpi.npc(capex=0, opex=self.heat_cost, income=0, disc_cost=0, disc_years=[], lt=lifetime, dr=discount/100) * self.bg_energy_factor
        self.prod_npc_el_bg = kpi.npc(capex=0, opex=self.el_cost, income=0, disc_cost=0, disc_years=[], lt=lifetime, dr=discount/100) * self.bg_energy_factor
        self.prod_npc_cdr_bg = kpi.npc(capex=0, opex=self.cdr_cost, income=0, disc_cost=0, disc_years=[], lt=lifetime, dr=discount/100) * self.bg_energy_factor
        self.prod_npc_co2_bg = kpi.npc(capex=0, opex=0, income=self.cdr_inc, disc_cost=0, disc_years=[], lt=lifetime, dr=discount/100) * self.bg_energy_factor
        self.prod_npc_bp_bg = kpi.npc(capex=0, opex=0, income=0, disc_cost=0, disc_years=[], lt=lifetime, dr=discount/100) * self.bg_energy_factor
        self.prod_npc_mpc_bg = kpi.npc(capex=0, opex=0, income=0, disc_cost=0, disc_years=[], lt=lifetime, dr=discount/100) * self.bg_energy_factor
        
    def emissions(self, el_ems, carbon):
        """
        Calculates operational emissions and negative and/or avoided emissions.

        Parameters
        ----------
        el_ems : TYPE
            DESCRIPTION.
        carbon : TYPE
            DESCRIPTION.

        Returns
        -------
        None.

        """
        self.heat_ems = self.heat_yr * self.heating_ems / 1000 # [kgCO2eq/yr]
        self.ele_ems = self.el_yr * el_ems / 1000
        self.cdr_ems = (carbon.co2_ems*self.co2_cap_yr)
        self.prod_ems_tot = (self.biogas.bg_ch4_yr * 13.9 * self.biogas.ems / 1000) + (self.el_yr * el_ems / 1000) + self.heat_ems + (carbon.co2_ems*self.co2_cap_yr) # [kgCO2eq/yr]
        self.prod_nci_tot = self.prod_ems_tot - ((1-carbon.co2_chain_leakage)*self.co2_cap_yr) # [kgCO2eq/yr]
        self.cdr_bio_ems_tot = self.co2_cap_yr * carbon.co2_chain_leakage # [kgCO2eq/yr]
        self.prod_ems = self.prod_ems_tot / (self.gas_yr*13.9/1000) # [kgCO2eq/MWh]
        self.prod_nci = self.prod_nci_tot / (self.gas_yr*13.9/1000) # [kgCO2eq/MWh]
        self.bcmp_prod = self.prod_nci_tot / (self.biogas.bg_ch4_yr*13.9/1000) # [kgCO2eq/MWh]
        self.cdr_bio_ems = self.cdr_bio_ems_tot / (self.gas_yr*13.9/1000) # [kgCO2eq/MWh]
        self.co2eq_stored = (1-carbon.co2_chain_leakage)*self.co2_cap_yr # [kgCO2eq/yr]
        # Breakdown
        self.nci_biogas = (self.biogas.bg_ch4_yr * 13.9 * self.biogas.ems / 1000) / (self.gas_yr*13.9/1000) # [kgCO2eq/MWh]
        self.nci_heat = self.heat_ems / (self.gas_yr*13.9/1000) # [kgCO2eq/MWh]
        self.nci_el = (self.el_yr * el_ems / 1000) / (self.gas_yr*13.9/1000) # [kgCO2eq/MWh]
        self.nci_cdr = (carbon.co2_ems*self.co2_cap_yr) / (self.gas_yr*13.9/1000) # [kgCO2eq/MWh]
        self.nci_cdr_neg = ((1-carbon.co2_chain_leakage)*self.co2_cap_yr) / (self.gas_yr*13.9/1000) # [kgCO2eq/MWh]
        self.bcmp_biogas = (self.biogas.bg_ch4_yr * 13.9 * self.biogas.ems / 1000) / (self.biogas.bg_ch4_yr*13.9/1000) # [kgCO2eq/MWh]
        self.bcmp_heat = self.heat_ems / (self.biogas.bg_ch4_yr*13.9/1000) # [kgCO2eq/MWh]
        self.bcmp_el = (self.el_yr * el_ems / 1000) / (self.biogas.bg_ch4_yr*13.9/1000) # [kgCO2eq/MWh]
        self.bcmp_cdr = (carbon.co2_ems*self.co2_cap_yr) / (self.biogas.bg_ch4_yr*13.9/1000) # [kgCO2eq/MWh]
        self.bcmp_cdr_neg = ((1-carbon.co2_chain_leakage)*self.co2_cap_yr) / (self.biogas.bg_ch4_yr*13.9/1000) # [kgCO2eq/MWh]
        # Lifetime emissions
        self.prod_nci_life = self.prod_nci_tot * self.lifetime / 1000 # [tCO2eq]
        

class Methanation():
    """
    Describe...
    """
    
     
    def __init__(self, tech, co2, elz, mode, time, dac):
        """
        Creating instance of methanation class for a specific technology type and CO2 source.
        
        Parameters
        ----------
        tech : str
            Methanation technology type, biological (bio) or catalytic (cat)
        co2 : str
            CO2 source, biogas (bg) or direct air capture (dac)
        elz : str
            Electrolyzer type, (pem) or (alk)
            
        Returns
        -------
        None.
        
        """
        self.gas_type = 'ch4'
        self.mode = mode
        # Methanation parameters
        if tech == 'bio':
            self.p_out = 10 # bar
            if time == 'st':
                self.eff = 1 # [CO2 conversion]
                self.capex_cost = 870 # [€/kWth]
                self.capex_ref = 5000 # [kWth]
                self.sf = 1
                self.sf_flex = 0.7
                self.opex_fix = 5 # [% of CAPEX]
                self.el_dem = 0.5 # [kWh/Nm3CH4]
                self.heat_dem = 0 # [kWh/Nm3CH4]
                if mode == 'alt': # Assuming large-scale production
                    self.capex_cost = 650 # [€/kWel]
                    self.sf = 1
            elif time == 'lt':
                self.eff = 1 # [CO2 conversion]
                self.capex_cost = 310 # [€/kWth]
                self.capex_ref = 5000 # [kWth]
                self.sf = 1
                self.sf_flex = 0.7
                self.opex_fix = 5 # [% of CAPEX]
                self.el_dem = 0.2 # [kWh/Nm3CH4]
                self.heat_dem = 0 # [kWh/Nm3CH4]
                if mode == 'alt': # Assuming large-scale production
                    self.capex_cost = 200 # [€/kWel]
                    self.sf = 1
        elif tech == 'cat':
            self.p_out = 30 # bar
            if time == 'st':
                self.eff = 1 # [CO2 conversion]
                self.capex_cost = 900 # [€/kWth]
                self.capex_ref = 5000 # [kWth]
                self.sf = 1
                self.sf_flex = 0.6
                self.opex_fix = 4 # [% of CAPEX]
                self.el_dem = 0.2 # [kWh/Nm3CH4]
                self.heat_dem = 0.5 # [kWh/Nm3CH4]
                if mode == 'alt': # Assuming large-scale production
                    self.capex_cost = 650 # [€/kWel]
                    self.sf = 1
            elif time == 'lt':
                self.eff = 1 # [CO2 conversion]
                self.capex_cost = 300 # [€/kWth]
                self.capex_ref = 5000 # [kWth]
                self.sf = 1
                self.sf_flex = 0.6
                self.opex_fix = 4 # [% of CAPEX]
                self.el_dem = 0.2 # [kWh/Nm3CH4]
                self.heat_dem = 0.5 # [kWh/Nm3CH4]
                if mode == 'alt': # Assuming large-scale production
                    self.capex_cost = 200 # [€/kWel]
                    self.sf = 1
        else:
            print(f"{tech} is not a valid methanation technology.")
            return
        
        # CO2 parameters
        if co2 == 'bg': # Biogas
            self.co2_price = 0 # [€/tCO2]
        elif co2 == 'dac': # Direct air capture
            self.co2_price = dac.cost # [€/tCO2]
            # Need to find more accurate data/model this
        else:
            print(f"{co2} is not a valid CO2 source.")
            return
            
        # Electrolyzer
        if mode == 'h2flex':
            self.elz = Electrolysis(elz, 'flex', time)
        else:
            self.elz = Electrolysis(elz, mode, time)
        
    def operation(self, elec, biogas):
        """
        Calculating conversion system operaion parameters.

        Parameters
        ----------
        flh : TYPE
            DESCRIPTION.
        bg_size : TYPE
            DESCRIPTION.
        bg_flh : TYPE
            DESCRIPTION.
        bg_ch4_hr : TYPE
            DESCRIPTION.
        bg_co2_hr : TYPE
            DESCRIPTION.

        Returns
        -------
        None.

        """
        # Saving inputs
        if self.mode == 'base' or self.mode == 'h2flex':
            self.flh = biogas.bg_flh
            self.el_price = elec.price_base
            self.bg_st_days = elec.bg_st_days_base
        elif self.mode == 'flex':
            self.flh = elec.flh_flex
            self.el_price = elec.price_flex
            self.bg_st_days = elec.bg_st_days_flex
        elif self.mode == 'alt':
            self.flh = biogas.bg_flh
            self.el_price = elec.price_base
            self.bg_st_days = elec.bg_st_days_base
        self.biogas = biogas
        # Calculations
        self.ch4_meth_hr = (self.biogas.bg_flh/self.flh) * self.biogas.bg_co2_hr * self.eff * 16 / 1000 # [kg/h]
        self.ch4_meth_yr = self.ch4_meth_hr * self.flh # [kg/yr]
        if self.mode == 'alt':
            self.gas_hr = self.ch4_meth_hr
            self.gas_yr = self.ch4_meth_yr
        else:
            self.gas_hr = self.ch4_meth_hr + ((self.biogas.bg_flh/self.flh)* self.biogas.bg_ch4_hr * 16 / 1000) # [kg/h]
            self.gas_yr = self.gas_hr * self.flh # [kg/yr]
        self.gas_yr_en = self.gas_yr * 13.9 # [kWh/yr]
        self.reac_el_hr = self.el_dem * self.ch4_meth_hr * 1000 / 16 * 0.0224 # [kW]
        self.reac_el_yr = self.reac_el_hr * self.flh # [kWh/yr]
        self.co2_hr = (self.biogas.bg_flh/self.flh) * self.biogas.bg_co2_hr * 44 / 1000 # [kg/hr]
        self.co2_yr = self.co2_hr * self.flh # [kg/yr]
        self.co2_cap_yr = 0
        # Electrolyzer operation
        self.biogas.meth_eff = self.eff
        self.elz.operation(elec, biogas)
        # Sum
        self.el_hr = self.elz.el_hr + self.reac_el_hr # [kW]
        self.el_yr = self.elz.el_yr + self.reac_el_yr # [kW]
        self.bg_eff = self.gas_yr / self.biogas.bg_ch4_yr
        # For efficiency calculations
        self.el_cons_yr = self.reac_el_yr + self.elz.el_yr
        self.ht_cons_yr = 0
        self.out_eff = self.gas_yr * 13.9 / ((self.biogas.bg_ch4_yr * 13.9) + self.el_cons_yr + self.ht_cons_yr)
           
    def economics(self, lifetime, discount, carbon):
        """
        Calculating technology costs.

        Parameters
        ----------
        bg_price : TYPE
            DESCRIPTION.
        bg_st_days : TYPE
            DESCRIPTION.
        bg_st_capex_cost : TYPE
            DESCRIPTION.
        bg_st_opex_fix : TYPE
            DESCRIPTION.

        Returns
        -------
        None.

        """
        self.lifetime = lifetime
        # Reactor
        self.reac_capex = self.capex_ref * self.capex_cost * ((self.ch4_meth_hr*13.9/self.capex_ref)**self.sf) # [€]
        if self.mode == 'flex':
            self.reac_capex = self.capex_ref * self.capex_cost * ((self.ch4_meth_hr*13.9/self.capex_ref/(self.biogas.bg_flh/self.flh))**self.sf) # [€]
            self.reac_capex = self.reac_capex * ((self.biogas.bg_flh/self.flh)**self.sf_flex) # [€]
        self.reac_opex = self.reac_capex * self.opex_fix / 100 # [€/yr]
        self.reac_el_cost = self.reac_el_yr * self.el_price / 1000 # [€/yr]
        self.reac_opex_tot = self.reac_opex + self.reac_el_cost # [€/yr]
        # Electrolyzer
        self.elz.economics(lifetime, discount, carbon)
        # Biogas
        if self.mode == 'alt':
            self.bg_cost = 0 # [€/yr]
            self.bg_st_capex = 0 # [€] Biogas storage CAPEX
            self.bg_st_opex = 0 # [€/yr]
        else:
            self.bg_cost = self.biogas.bg_ch4_yr * 13.9 * self.biogas.price / 1000 # [€/yr]
            self.bg_st_capex = self.biogas.bg_st_capex_cost * self.bg_st_days * 24 * (self.biogas.bg_ch4_hr*16/0.63) / 1000000 # [€] Biogas storage CAPEX
            self.bg_st_opex = self.bg_st_capex * self.biogas.bg_st_opex_fix / 100 # [€/yr]
        # CO2
        self.co2_cost = self.co2_yr * self.co2_price / 1000 # [€/yr]
        self.cdr_inc = 0
        # LCOE
        self.prod_lcoe = kpi.lcoe(energy=self.gas_yr*13.9/1000, capex=self.reac_capex+self.bg_st_capex+self.elz.capex, opex=self.reac_opex_tot+self.bg_cost+self.bg_st_opex+self.elz.opex_tot+self.co2_cost, income=self.elz.o2_income, disc_cost=self.elz.stack_rep_cost, disc_years=self.elz.stack_rep_yrs, lt=lifetime, dr=discount/100) # [€/MWh]
        self.prod_lcom = kpi.lcoe(energy=self.gas_yr, capex=self.reac_capex+self.bg_st_capex+self.elz.capex, opex=self.reac_opex_tot+self.bg_cost+self.bg_st_opex+self.elz.opex_tot+self.co2_cost, income=0, disc_cost=self.elz.stack_rep_cost, disc_years=self.elz.stack_rep_yrs, lt=lifetime, dr=discount/100) # [€/kgCH4]
        # LCOE breakdown
        self.lcoe_bg = kpi.lcoe(energy=self.gas_yr*13.9/1000, capex=self.bg_st_capex, opex=self.bg_cost+self.bg_st_opex, income=0, disc_cost=0, disc_years=[], lt=lifetime, dr=discount/100) # [€/MWh]
        self.lcoe_tech = kpi.lcoe(energy=self.gas_yr*13.9/1000, capex=self.reac_capex+self.elz.capex, opex=self.reac_opex+self.elz.opex, income=0, disc_cost=self.elz.stack_rep_cost, disc_years=self.elz.stack_rep_yrs, lt=lifetime, dr=discount/100) # [€/MWh]
        self.lcoe_el = kpi.lcoe(energy=self.gas_yr*13.9/1000, capex=0, opex=self.reac_el_cost+self.elz.el_cost, income=0, disc_cost=0, disc_years=[], lt=lifetime, dr=discount/100) # [€/MWh]
        self.lcoe_co2 = kpi.lcoe(energy=self.gas_yr*13.9/1000, capex=0, opex=self.co2_cost, income=0, disc_cost=0, disc_years=[], lt=lifetime, dr=discount/100) # [€/MWh]
        self.lcoe_cdr = kpi.lcoe(energy=self.gas_yr*13.9/1000, capex=0, opex=0, income=0, disc_cost=0, disc_years=[], lt=lifetime, dr=discount/100) # [€/MWh]
        self.lcoe_cdr_neg = kpi.lcoe(energy=self.gas_yr*13.9/1000, capex=0, opex=0, income=0, disc_cost=0, disc_years=[], lt=lifetime, dr=discount/100) # [€/MWh]
        self.lcoe_o2 = kpi.lcoe(energy=self.gas_yr*13.9/1000, capex=0, opex=0, income=self.elz.o2_income, disc_cost=0, disc_years=[], lt=lifetime, dr=discount/100) # [€/MWh]
        self.bg_energy_factor = kpi.lcoe(energy=self.biogas.bg_ch4_yr*13.9/1000, capex=1, opex=0, income=0, disc_cost=0, disc_years=[], lt=lifetime, dr=discount/100) # [/MWh]
        # Net present cost
        self.prod_npc = kpi.npc(capex=self.reac_capex+self.bg_st_capex+self.elz.capex, opex=self.reac_opex_tot+self.bg_cost+self.bg_st_opex+self.elz.opex_tot+self.co2_cost, income=self.elz.o2_income, disc_cost=self.elz.stack_rep_cost, disc_years=self.elz.stack_rep_yrs, lt=lifetime, dr=discount/100)
        self.prod_cdr_npc = kpi.npc(capex=0, opex=0, income=self.cdr_inc, disc_cost=0, disc_years=[], lt=lifetime, dr=discount/100)
        self.prod_npc_bg = kpi.npc(capex=self.bg_st_capex, opex=self.bg_cost+self.bg_st_opex, income=0, disc_cost=0, disc_years=[], lt=lifetime, dr=discount/100)
        self.prod_npc_tech = kpi.npc(capex=self.reac_capex+self.elz.capex, opex=self.reac_opex+self.elz.opex, income=0, disc_cost=self.elz.stack_rep_cost, disc_years=self.elz.stack_rep_yrs, lt=lifetime, dr=discount/100)
        self.prod_npc_el = kpi.npc(capex=0, opex=self.reac_el_cost+self.elz.el_cost, income=0, disc_cost=0, disc_years=[], lt=lifetime, dr=discount/100)
        self.prod_npc_cdr = kpi.npc(capex=0, opex=0, income=0, disc_cost=0, disc_years=[], lt=lifetime, dr=discount/100)
        self.prod_npc_co2 = kpi.npc(capex=0, opex=self.co2_cost, income=0, disc_cost=0, disc_years=[], lt=lifetime, dr=discount/100)
        self.prod_npc_bp = kpi.npc(capex=0, opex=0, income=self.elz.o2_income, disc_cost=0, disc_years=[], lt=lifetime, dr=discount/100)
        self.prod_npc_mpc = kpi.npc(capex=0, opex=0, income=0, disc_cost=0, disc_years=[], lt=lifetime, dr=discount/100)
        # Net present cost per BG
        self.prod_npc_bg = kpi.npc(capex=self.reac_capex+self.bg_st_capex+self.elz.capex, opex=self.reac_opex_tot+self.bg_cost+self.bg_st_opex+self.elz.opex_tot+self.co2_cost, income=self.elz.o2_income, disc_cost=self.elz.stack_rep_cost, disc_years=self.elz.stack_rep_yrs, lt=lifetime, dr=discount/100) * self.bg_energy_factor
        self.prod_cdr_npc_bg = kpi.npc(capex=0, opex=0, income=self.cdr_inc, disc_cost=0, disc_years=[], lt=lifetime, dr=discount/100) * self.bg_energy_factor
        self.prod_npc_bg_bg = kpi.npc(capex=self.bg_st_capex, opex=self.bg_cost+self.bg_st_opex, income=0, disc_cost=0, disc_years=[], lt=lifetime, dr=discount/100) * self.bg_energy_factor
        self.prod_npc_tech_bg = kpi.npc(capex=self.reac_capex+self.elz.capex, opex=self.reac_opex+self.elz.opex, income=0, disc_cost=self.elz.stack_rep_cost, disc_years=self.elz.stack_rep_yrs, lt=lifetime, dr=discount/100) * self.bg_energy_factor
        self.prod_npc_heat_bg = kpi.npc(capex=0, opex=0, income=0, disc_cost=0, disc_years=[], lt=lifetime, dr=discount/100) * self.bg_energy_factor
        self.prod_npc_el_bg = kpi.npc(capex=0, opex=self.reac_el_cost+self.elz.el_cost, income=0, disc_cost=0, disc_years=[], lt=lifetime, dr=discount/100) * self.bg_energy_factor
        self.prod_npc_cdr_bg = kpi.npc(capex=0, opex=0, income=0, disc_cost=0, disc_years=[], lt=lifetime, dr=discount/100) * self.bg_energy_factor
        self.prod_npc_co2_bg = kpi.npc(capex=0, opex=self.co2_cost, income=0, disc_cost=0, disc_years=[], lt=lifetime, dr=discount/100) * self.bg_energy_factor
        self.prod_npc_bp_bg = kpi.npc(capex=0, opex=0, income=self.elz.o2_income, disc_cost=0, disc_years=[], lt=lifetime, dr=discount/100) * self.bg_energy_factor
        self.prod_npc_mpc_bg = kpi.npc(capex=0, opex=0, income=0, disc_cost=0, disc_years=[], lt=lifetime, dr=discount/100) * self.bg_energy_factor
        
    def emissions(self, el_ems, carbon):
        """
        Calculates operational emissions and negative and/or avoided emissions.

        Parameters
        ----------
        el_ems : TYPE
            DESCRIPTION.
        carbon : TYPE
            DESCRIPTION.

        Returns
        -------
        None.

        """
        self.prod_ems_tot = (self.biogas.bg_ch4_yr * 13.9 * self.biogas.ems / 1000) + (self.el_yr * el_ems / 1000) # [kgCO2eq/yr]
        self.prod_nci_tot = self.prod_ems_tot # [kgCO2eq/yr]
        self.cdr_bio_ems_tot = 0 # [kgCO2eq/yr]
        self.prod_ems = self.prod_ems_tot / (self.gas_yr*13.9/1000) # [kgCO2eq/MWh]
        self.prod_nci = self.prod_nci_tot / (self.gas_yr*13.9/1000) # [kgCO2eq/MWh]
        self.bcmp_prod = self.prod_nci_tot / (self.biogas.bg_ch4_yr*13.9/1000) # [kgCO2eq/MWh]
        self.cdr_bio_ems = self.cdr_bio_ems_tot / (self.gas_yr*13.9/1000) # [kgCO2eq/MWh]
        self.co2eq_stored = 0 # [kgCO2eq/yr]
        self.co2_ems_bio_yr = 0
        # Breakdown
        self.nci_biogas = (self.biogas.bg_ch4_yr * 13.9 * self.biogas.ems / 1000) / (self.gas_yr*13.9/1000) # [kgCO2eq/MWh]
        self.nci_heat = 0 # [kgCO2eq/MWh]
        self.nci_el = (self.el_yr * el_ems / 1000) / (self.gas_yr*13.9/1000) # [kgCO2eq/MWh]
        self.nci_cdr = 0 # [kgCO2eq/MWh]
        self.nci_cdr_neg = 0 # [kgCO2eq/MWh]
        self.bcmp_biogas = (self.biogas.bg_ch4_yr * 13.9 * self.biogas.ems / 1000) / (self.biogas.bg_ch4_yr*13.9/1000) # [kgCO2eq/MWh]
        self.bcmp_heat = 0 # [kgCO2eq/MWh]
        self.bcmp_el = (self.el_yr * el_ems / 1000) / (self.biogas.bg_ch4_yr*13.9/1000) # [kgCO2eq/MWh]
        self.bcmp_cdr = 0 # [kgCO2eq/MWh]
        self.bcmp_cdr_neg = 0 # [kgCO2eq/MWh]
        # Lifetime emissions
        self.prod_nci_life = self.prod_nci_tot * self.lifetime / 1000 # [tCO2eq]

            
class Electrolysis():
    """
    Description...
    """
    o2_value = 0 # [€/t]
    
    def __init__(self, tech, mode, time):
        """
        Creating instance of electrolyzer class for a specific technology type.

        Parameters
        ----------
        tech : str
            Electrolyzer type, proton exchange membrane (pem) or alkaline (alk)

        Returns
        -------
        None.

        """
        self.gas_type = 'h2'
        self.mode = mode
        # Hydrogen storage
        self.h2_st_cost = 700 # [€/kgH2]
        self.h2_st_opex_fix = 1 # [% of CAPEX]
        # Electrolysis parameters
        if tech == 'pem':
            self.p_out = 30 # bar
            if time == 'st':
                self.eff = 0.65 # [LHV]
                self.capex_cost = 1200 # [€/kWel]
                self.capex_ref = 5000 # [kW]
                self.sf = 1
                self.sf_flex = 0.7
                self.opex_fix = 3 # [% of CAPEX]
                self.stack_lt = 80000 # [hours]
                self.stack_cost_frac = 0.5 # [% of CAPEX] Fraction of total CAPEX constituting stack
                if mode == 'alt': # Assuming large-scale production
                    self.capex_cost = 1500 # [€/kWel]
                    self.sf = 1
            elif time == 'lt':
                self.eff = 0.73 # [LHV]
                self.capex_cost = 340 # [€/kWel]
                self.capex_ref = 5000 # [kW]
                self.sf = 1
                self.sf_flex = 0.7
                self.opex_fix = 3 # [% of CAPEX]
                self.stack_lt = 80000 # [hours]
                self.stack_cost_frac = 0.5 # [% of CAPEX] Fraction of total CAPEX constituting stack
                if mode == 'alt': # Assuming large-scale production
                    self.capex_cost = 500 # [€/kWel]
                    self.sf = 1
        elif tech == 'alk':
            self.p_out = 30 # bar
            if time == 'st':
                self.eff = 0.60 # [LHV]
                self.capex_cost = 1200 # [€/kWel]
                self.capex_ref = 5000 # [kW]
                self.sf = 1
                self.sf_flex = 0.7
                self.opex_fix = 3 # [% of CAPEX]
                self.stack_lt = 50000 # [hours]
                self.stack_cost_frac = 0.5 # [% of CAPEX] Fraction of total CAPEX constituting stack
                if mode == 'alt': # Assuming large-scale production
                    self.capex_cost = 700 # [€/kWel]
                    self.sf = 1
            elif time == 'lt':
                self.eff = 0.60 # [LHV]
                self.capex_cost = 500 # [€/kWel]
                self.capex_ref = 5000 # [kW]
                self.sf = 1
                self.sf_flex = 0.7
                self.opex_fix = 3 # [% of CAPEX]
                self.stack_lt = 100000 # [hours]
                self.stack_cost_frac = 0.5 # [% of CAPEX] Fraction of total CAPEX constituting stack
                if mode == 'alt': # Assuming large-scale production
                    self.capex_cost = 300 # [€/kWel]
                    self.sf = 1
        else:
            print(f"{tech} is not a valid electrolyzer technology.")
            return
        
        
    def operation(self, elec, biogas):
        """
        Calculating conversion system operaion parameters.

        Parameters
        ----------
        flh : TYPE
            DESCRIPTION.
        bg_size : TYPE
            DESCRIPTION.
        bg_flh : TYPE
            DESCRIPTION.
        bg_ch4_hr : TYPE
            DESCRIPTION.
        bg_co2_hr : TYPE
            DESCRIPTION.

        Returns
        -------
        None.

        """
        # Saving inputs
        if self.mode == 'base':
            self.flh = biogas.bg_flh
            self.el_price = elec.price_base
            self.bg_st_days = elec.bg_st_days_base
        elif self.mode == 'flex':
            self.flh = elec.flh_flex
            self.el_price = elec.price_flex
            self.bg_st_days = elec.bg_st_days_flex
        elif self.mode == 'alt': # Assuming baseload operation for now
            self.flh = biogas.bg_flh
            self.el_price = elec.price_base
            self.bg_st_days = elec.bg_st_days_base
        if hasattr(self, 'meth_eff'):
            self.bg_co2_hr = biogas.bg_co2_hr * biogas.meth_eff
        else:
            self.bg_co2_hr = biogas.bg_co2_hr
        self.biogas = biogas
        # Calculations
        self.gas_hr = (biogas.bg_flh/self.flh) * self.bg_co2_hr * 4 * 2 / 1000 # [kg/h]
        self.gas_yr = self.gas_hr * self.flh # [kg/yr]
        self.gas_yr_en = self.gas_yr * 33.3 # [kWh/yr]
        self.el_hr = self.gas_hr * 33.3 / self.eff # [kW]
        self.el_yr = self.el_hr * self.flh # [kWh/yr]
        self.o2_hr = self.gas_hr * 8 # [kgO2/hr]
        self.o2_yr = self.o2_hr * self.flh # [kgO2/yr]
        self.bg_eff = 1 # Not viable for electrolysis
        
    def economics(self, lifetime, discount, carbon):
        """
        Calculating technology costs.

        Parameters
        ----------
        bg_price : TYPE
            DESCRIPTION.
        bg_st_days : TYPE
            DESCRIPTION.
        bg_st_capex_cost : TYPE
            DESCRIPTION.
        bg_st_opex_fix : TYPE
            DESCRIPTION.

        Returns
        -------
        None.

        """
        self.lifetime = lifetime
        self.capex = self.capex_ref * self.capex_cost * ((self.el_hr/self.capex_ref)**self.sf) # [€]
        if self.mode == 'flex':
            self.capex = self.capex_ref * self.capex_cost * ((self.el_hr/self.capex_ref/(self.biogas.bg_flh/self.flh))**self.sf) # [€]
            self.capex = self.capex * ((self.biogas.bg_flh/self.flh)**self.sf_flex) # [€]
        self.opex = self.capex * self.opex_fix / 100 # [€/yr]
        self.el_cost = self.el_yr * self.el_price / 1000 # [€/yr]
        self.o2_income = self.o2_yr * self.o2_value / 1000 # [€/yr]
        self.opex_tot = self.opex + self.el_cost # [€/yr]
        # Stack replacements
        self.stack_reps = math.floor((lifetime / (self.stack_lt / self.flh)) - 1) # Number of stack replacements needed
        self.stack_rep_cost = self.stack_cost_frac * self.capex # [€] Stack replacement present cost
        self.stack_rep_yrs = [] 
        for y in range(self.stack_reps): # Year of stack replacements
            rep_yr = round((self.stack_lt / self.flh) * (y+1))
            self.stack_rep_yrs.append(rep_yr)
        # H2 storage?
        self.h2_st_capex = self.h2_st_cost * self.bg_st_days * self.gas_hr * 24 # [€] Hydrogen storage CAPEX
        self.h2_st_opex = self.h2_st_capex * self.h2_st_opex_fix / 100 # [€/yr]
        # LCOE
        self.prod_lcoe = kpi.lcoe(energy=self.gas_yr*33.3/1000, capex=self.capex+self.h2_st_capex, opex=self.opex_tot+self.h2_st_opex, income=self.o2_income, disc_cost=self.stack_rep_cost, disc_years=self.stack_rep_yrs, lt=lifetime, dr=discount/100) # [€/MWh]
        self.prod_lcoh = kpi.lcoe(energy=self.gas_yr, capex=self.capex+self.h2_st_capex, opex=self.opex_tot+self.h2_st_opex, income=0, disc_cost=self.stack_rep_cost, disc_years=self.stack_rep_yrs, lt=lifetime, dr=discount/100) # [€/kgCH4]
        # LCOE breakdown
        self.lcoe_bg = kpi.lcoe(energy=self.gas_yr*33.3/1000, capex=0, opex=0, income=0, disc_cost=0, disc_years=[], lt=lifetime, dr=discount/100) # [€/MWh]
        self.lcoe_tech = kpi.lcoe(energy=self.gas_yr*33.3/1000, capex=self.capex+self.h2_st_capex, opex=self.opex+self.h2_st_opex, income=0, disc_cost=self.stack_rep_cost, disc_years=self.stack_rep_yrs, lt=lifetime, dr=discount/100) # [€/MWh]
        self.lcoe_el = kpi.lcoe(energy=self.gas_yr*33.3/1000, capex=0, opex=self.el_cost, income=0, disc_cost=0, disc_years=[], lt=lifetime, dr=discount/100) # [€/MWh]
        self.lcoe_cdr = kpi.lcoe(energy=self.gas_yr*33.3/1000, capex=0, opex=0, income=0, disc_cost=0, disc_years=[], lt=lifetime, dr=discount/100) # [€/MWh]
        self.lcoe_cdr_neg = kpi.lcoe(energy=self.gas_yr*33.3/1000, capex=0, opex=0, income=0, disc_cost=0, disc_years=[], lt=lifetime, dr=discount/100) # [€/MWh]
        self.lcoe_o2 = kpi.lcoe(energy=self.gas_yr*33.3/1000, capex=0, opex=0, income=self.o2_income, disc_cost=0, disc_years=[], lt=lifetime, dr=discount/100) # [€/MWh]
        # Net present cost
        self.prod_npc = kpi.npc(capex=self.capex+self.h2_st_capex, opex=self.opex_tot+self.h2_st_opex, income=0, disc_cost=self.stack_rep_cost, disc_years=self.stack_rep_yrs, lt=lifetime, dr=discount/100)
        
    def emissions(self, el_ems, carbon):
        """
        Calculates operational emissions and negative and/or avoided emissions.

        Parameters
        ----------
        el_ems : TYPE
            DESCRIPTION.
        carbon : TYPE
            DESCRIPTION.

        Returns
        -------
        None.

        """
        self.prod_ems_tot = (self.el_yr * el_ems / 1000) # [kgCO2eq/yr]
        self.prod_nci_tot = self.prod_ems_tot # [kgCO2eq/yr]
        self.cdr_bio_ems_tot = 0 # [kgCO2eq/yr]
        self.prod_ems = self.prod_ems_tot / (self.gas_yr*33.3/1000) # [kgCO2eq/MWh]
        self.prod_nci = self.prod_nci_tot / (self.gas_yr*33.3/1000) # [kgCO2eq/MWh]
        self.cdr_bio_ems = self.cdr_bio_ems_tot / (self.gas_yr*33.3/1000) # [kgCO2eq/MWh]
        self.co2eq_stored = 0 # [kgCO2eq/yr]
        # Breakdown
        self.nci_biogas = 0 # [kgCO2eq/MWh]
        self.nci_heat = 0 # [kgCO2eq/MWh]
        self.nci_el = (self.el_yr * el_ems / 1000) / (self.gas_yr*33.3/1000) # [kgCO2eq/MWh]
        self.nci_cdr = 0 # [kgCO2eq/MWh]
        self.nci_cdr_neg = 0 # [kgCO2eq/MWh]
        # Lifetime emissions
        self.prod_nci_life = self.prod_nci_tot * self.lifetime / 1000 # [tCO2eq]


class Reforming():
    """
    Description...
    """
    
    
    def __init__(self, tech, gas, mode, time):
        """
        Creating instance of steam methane reforming class for a specific technology type and gas concept.
        
        Comments:
            - Should specify upgrading technology and include its costs in BM case!

        Parameters
        ----------
        tech : str
            Technology type, gas-fired (gf) or electrified (el)
        gas : str
            Concept, biomethane (bm) or biogas (bg)

        Returns
        -------
        None.

        """
        self.tech = tech
        self.gas = gas
        self.mode = mode
        self.gas_type = 'h2'
        # SMR parameters
        self.p_out = 30 # bar
        if gas == 'bm': # Biomethane (i.e. upgrading included)
            if tech == 'gf': # Gas-fired SMR
                if time == 'st':
                    self.h2_yield = 0.33 # [kgH2/kgCH4]
                    self.capex_cost = 101700 # [€/(kgH2/h)]
                    self.capex_ref = 1000 # [kgH2/h]
                    self.sf = 1
                    self.sf_flex = 0.7
                    self.opex_fix = 5 # [% of CAPEX]
                    self.el_dem = 2 # [kWh/kgH2]
                    self.co2_cap_rate = 0.9
                    self.upgr = Upgrading('as', 'base', time) # Upgrading parameters (WHICH TECHNOLOGY TO USE?)
                elif time == 'lt':
                    self.h2_yield = 0.33 # [kgH2/kgCH4]
                    self.capex_cost = 87600 # [€/(kgH2/h)]
                    self.capex_ref = 1000 # [kgH2/h]
                    self.sf = 1
                    self.sf_flex = 0.7
                    self.opex_fix = 5 # [% of CAPEX]
                    self.el_dem = 2 # [kWh/kgH2]
                    self.co2_cap_rate = 0.9
                    self.upgr = Upgrading('as', 'base', time) # Upgrading parameters (WHICH TECHNOLOGY TO USE?)
            elif tech == 'el': # e-SMR
                if time == 'st':
                    self.h2_yield = 0.5 # [kgH2/kgCH4]
                    self.capex_cost = 64400 # [€/(kgH2/h)]
                    self.capex_ref = 1000 # [kgH2/h]
                    self.sf = 1
                    self.sf_flex = 0.7
                    self.opex_fix = 5 # [% of CAPEX]
                    self.el_dem = 14.4 # [kWh/kgH2]
                    self.co2_cap_rate = 1
                    self.upgr = Upgrading('as', 'base', time) # Upgrading parameters (WHICH TECHNOLOGY TO USE?)
                if time == 'lt':
                    self.h2_yield = 0.5 # [kgH2/kgCH4]
                    self.capex_cost = 58600 # [€/(kgH2/h)]
                    self.capex_ref = 1000 # [kgH2/h]
                    self.sf = 1
                    self.sf_flex = 0.7
                    self.opex_fix = 5 # [% of CAPEX]
                    self.el_dem = 14.4 # [kWh/kgH2]
                    self.co2_cap_rate = 1
                    self.upgr = Upgrading('as', 'base', time) # Upgrading parameters (WHICH TECHNOLOGY TO USE?)
            else:
                print(f"{tech} is not a valid SMR technology.")
                return
        elif gas == 'bg':
            if tech == 'gf': # Gas-fired SMR
                if time == 'st':
                    self.h2_yield = 0.32 # [kgH2/kgCH4]
                    self.capex_cost = 119000 # [€/(kgH2/h)]
                    self.capex_ref = 1000 # [kgH2/h]
                    self.sf = 1
                    self.sf_flex = 0.7
                    self.opex_fix = 5 # [% of CAPEX]
                    self.el_dem = 2.5 # [kWh/kgH2]
                    self.co2_cap_rate = 0.9
                elif time == 'lt':
                    self.h2_yield = 0.32 # [kgH2/kgCH4]
                    self.capex_cost = 104000 # [€/(kgH2/h)]
                    self.capex_ref = 1000 # [kgH2/h]
                    self.sf = 1
                    self.sf_flex = 0.7
                    self.opex_fix = 5 # [% of CAPEX]
                    self.el_dem = 2.5 # [kWh/kgH2]
                    self.co2_cap_rate = 0.9
            elif tech == 'el': # e-SMR
                if time == 'st':
                    self.h2_yield = 0.5 # [kgH2/kgCH4]
                    self.capex_cost = 69000 # [€/(kgH2/h)]
                    self.capex_ref = 1000 # [kgH2/h]
                    self.sf = 1
                    self.sf_flex = 0.7
                    self.opex_fix = 5 # [% of CAPEX]
                    self.el_dem = 15.3 # [kWh/kgH2]
                    self.co2_cap_rate = 1
                elif time == 'lt':
                    self.h2_yield = 0.5 # [kgH2/kgCH4]
                    self.capex_cost = 64000 # [€/(kgH2/h)]
                    self.capex_ref = 1000 # [kgH2/h]
                    self.sf = 1
                    self.sf_flex = 0.7
                    self.opex_fix = 5 # [% of CAPEX]
                    self.el_dem = 15.3 # [kWh/kgH2]
                    self.co2_cap_rate = 1
            else:
                print(f"{tech} is not a valid SMR technology.")
                return
        else:
            print(f"{gas} is not a valid SMR technology.")
            return
                
        
    def operation(self, elec, biogas):
        """
        Calculating conversion system operaion parameters.

        Parameters
        ----------
        flh : TYPE
            DESCRIPTION.
        bg_size : TYPE
            DESCRIPTION.
        bg_flh : TYPE
            DESCRIPTION.
        bg_ch4_hr : TYPE
            DESCRIPTION.
        bg_co2_hr : TYPE
            DESCRIPTION.

        Returns
        -------
        None.

        """
        # Saving inputs
        if self.mode == 'base':
            self.flh = biogas.bg_flh
            self.el_price = elec.price_base
            self.bg_st_days = elec.bg_st_days_base
        elif self.mode == 'flex':
            self.flh = elec.flh_flex
            self.el_price = elec.price_flex
            self.bg_st_days = elec.bg_st_days_flex
        self.biogas = biogas
        # Calculations
        if self.gas == 'bm':
            self.upgr.operation(elec, biogas) # Biogas upgrading
            self.ref_co2_cap_hr = (self.biogas.bg_flh/self.flh) * self.co2_cap_rate * (self.biogas.bg_ch4_hr) * 44 / 1000 # [kgCO2/h]
            self.co2_cap_hr = self.ref_co2_cap_hr + self.upgr.co2_cap_hr # [kgCO2/yr]
            self.heat_yr = self.upgr.heat_yr
        elif self.gas == 'bg':
            self.ref_co2_cap_hr = (self.biogas.bg_flh/self.flh) * self.co2_cap_rate * (self.biogas.bg_co2_hr + self.biogas.bg_ch4_hr) * 44 / 1000 # [kgCO2/h]
            self.co2_cap_hr = self.ref_co2_cap_hr # [kgCO2/h]
            self.heat_yr = 0
        self.gas_hr = (self.biogas.bg_flh/self.flh) * self.biogas.bg_ch4_hr * 16 * self.h2_yield / 1000 # [kgH2/h]
        self.gas_yr = self.gas_hr * self.flh # [kgH2/yr]
        self.gas_yr_en = self.gas_yr * 33.3 # [kWh/yr]
        self.co2_ems_bio_hr = ((self.biogas.bg_flh/self.flh) * (self.biogas.bg_co2_hr+self.biogas.bg_ch4_hr) * 44 / 1000) - self.co2_cap_hr # [kgCO2/h]
        self.co2_cap_yr = self.co2_cap_hr * self.flh # [kgCO2/yr]
        self.co2_ems_bio_yr = self.co2_ems_bio_hr * self.flh # [kgCO2/yr]
        self.ref_el_hr = self.gas_hr * self.el_dem # [kW]
        self.ref_el_yr = self.ref_el_hr * self.flh # [kWh/yr]
        if self.gas == 'bm':
            self.el_hr = self.ref_el_hr + self.upgr.el_hr # [kW]
            self.el_yr = self.ref_el_yr + self.upgr.el_yr # [kWh/yr]
        elif self.gas == 'bg':
            self.el_hr = self.ref_el_hr # [kW]
            self.el_yr = self.ref_el_yr # [kWh/yr]
        self.bg_eff = (self.gas_yr*33.3) / (self.biogas.bg_ch4_yr*13.9)
        # For efficiency calculations
        self.el_cons_yr = self.el_yr
        self.ht_cons_yr = self.heat_yr
        self.out_eff = self.gas_yr * 33.3 / ((self.biogas.bg_ch4_yr * 13.9) + self.el_cons_yr + self.ht_cons_yr)
            
            
    def economics(self, lifetime, discount, carbon):
        """
        Calculating technology costs.

        Parameters
        ----------
        bg_price : TYPE
            DESCRIPTION.
        bg_st_days : TYPE
            DESCRIPTION.
        bg_st_capex_cost : TYPE
            DESCRIPTION.
        bg_st_opex_fix : TYPE
            DESCRIPTION.

        Returns
        -------
        None.

        """
        self.carbon = carbon
        self.lifetime = lifetime
        # Technology
        self.capex = self.capex_ref * self.capex_cost * ((self.gas_hr/self.capex_ref)**self.sf) # [€]
        if self.mode == 'flex':
            self.capex = self.capex_ref * self.capex_cost * ((self.gas_hr/self.capex_ref/(self.biogas.bg_flh/self.flh))**self.sf) # [€]
            self.capex = self.capex * ((self.biogas.bg_flh/self.flh)**self.sf_flex) # [€]
        self.opex = self.capex * self.opex_fix / 100 # [€/yr]
        self.el_cost = self.el_yr * self.el_price / 1000 # [€/yr]
        # Biogas
        self.bg_cost = self.biogas.bg_ch4_yr * 13.9 * self.biogas.price / 1000 # [€/yr]
        # Upgrading (only if included!) and biogas/biomethane storage
        if self.gas == 'bm':
            self.upgr.economics(lifetime, discount, carbon)
            upgr_capex = self.upgr.capex
            upgr_opex = self.upgr.opex_tot
            upgr_el = self.upgr.el_cost
            self.bg_st_capex = self.biogas.bg_st_capex_cost * self.bg_st_days * 24 * self.biogas.bg_ch4_hr * 16 / 1000000 # [€] Biomethane storage CAPEX
            self.bg_st_opex = self.bg_st_capex * self.biogas.bg_st_opex_fix / 100 # [€/yr]
            self.heat_cost = self.upgr.heat_cost # [€/yr]
            self.opex_tot = self.opex + self.el_cost # [€/yr]
        elif self.gas == 'bg':
            upgr_capex = 0
            upgr_opex = 0
            upgr_el = 0
            self.bg_st_capex = self.biogas.bg_st_capex_cost * self.bg_st_days * 24 * ((self.biogas.bg_ch4_hr*16)/0.63) / 1000000 # [€] Biogas storage CAPEX
            self.bg_st_opex = self.bg_st_capex * self.biogas.bg_st_opex_fix / 100 # [€/yr]
            self.opex_tot = self.opex + self.el_cost # [€/yr]
        # Carbon
        self.cdr_cost = carbon.co2_cdr_cost * self.co2_cap_yr / 1000 # [€/yr]
        self.cdr_inc = carbon.co2_value * self.co2_cap_yr * (1-carbon.co2_chain_leakage) / 1000 # [€/yr]
        # LCOE
        self.prod_lcoe = kpi.lcoe(energy=self.gas_yr*33.3/1000, capex=self.capex+self.bg_st_capex+upgr_capex, opex=self.opex_tot+self.bg_cost+self.bg_st_opex+self.cdr_cost+upgr_opex, income=self.cdr_inc, disc_cost=0, disc_years=[], lt=lifetime, dr=discount/100) # [€/MWh]
        self.prod_lcoh = kpi.lcoe(energy=self.gas_yr, capex=self.capex+self.bg_st_capex+upgr_capex, opex=self.opex_tot+self.bg_cost+self.bg_st_opex+self.cdr_cost+upgr_opex, income=self.cdr_inc, disc_cost=0, disc_years=[], lt=lifetime, dr=discount/100) # [€/kgH2]
        self.prod_lcoe_no_cdr = kpi.lcoe(energy=self.gas_yr*33.3/1000, capex=self.capex+self.bg_st_capex+upgr_capex, opex=self.opex_tot+self.bg_cost+self.bg_st_opex+upgr_opex, income=0, disc_cost=0, disc_years=[], lt=lifetime, dr=discount/100) # [€/MWh]
        self.prod_lcoh_no_cdr = kpi.lcoe(energy=self.gas_yr, capex=self.capex+self.bg_st_capex+upgr_capex, opex=self.opex_tot+self.bg_cost+self.bg_st_opex+upgr_opex, income=0, disc_cost=0, disc_years=[], lt=lifetime, dr=discount/100) # [€/kgCH4]
        # LCOE breakdown
        self.lcoe_bg = kpi.lcoe(energy=self.gas_yr*33.3/1000, capex=self.bg_st_capex, opex=self.bg_cost+self.bg_st_opex, income=0, disc_cost=0, disc_years=[], lt=lifetime, dr=discount/100) # [€/MWh]
        self.lcoe_tech = kpi.lcoe(energy=self.gas_yr*33.3/1000, capex=self.capex+upgr_capex, opex=self.opex+upgr_opex, income=0, disc_cost=0, disc_years=[], lt=lifetime, dr=discount/100) # [€/MWh]
        self.lcoe_el = kpi.lcoe(energy=self.gas_yr*33.3/1000, capex=0, opex=self.el_cost, income=0, disc_cost=0, disc_years=[], lt=lifetime, dr=discount/100) # [€/MWh]
        self.lcoe_cdr = kpi.lcoe(energy=self.gas_yr*33.3/1000, capex=0, opex=self.cdr_cost, income=0, disc_cost=0, disc_years=[], lt=lifetime, dr=discount/100) # [€/MWh]
        self.lcoe_cdr_neg = kpi.lcoe(energy=self.gas_yr*33.3/1000, capex=0, opex=0, income=self.cdr_inc, disc_cost=0, disc_years=[], lt=lifetime, dr=discount/100) # [€/MWh]
        self.lcoe_o2 = kpi.lcoe(energy=self.gas_yr*33.3/1000, capex=0, opex=0, income=0, disc_cost=0, disc_years=[], lt=lifetime, dr=discount/100) # [€/MWh]
        self.bg_energy_factor = kpi.lcoe(energy=self.biogas.bg_ch4_yr*13.9/1000, capex=1, opex=0, income=0, disc_cost=0, disc_years=[], lt=lifetime, dr=discount/100) # [/MWh]
        # Net present cost
        self.prod_npc = kpi.npc(capex=self.capex+self.bg_st_capex+upgr_capex, opex=self.opex_tot+self.bg_cost+self.bg_st_opex+self.cdr_cost+upgr_opex, income=self.cdr_inc, disc_cost=0, disc_years=[], lt=lifetime, dr=discount/100)
        self.prod_npc_no_cdr = kpi.npc(capex=self.capex+self.bg_st_capex+upgr_capex, opex=self.opex_tot+self.bg_cost+self.bg_st_opex+upgr_opex, income=0, disc_cost=0, disc_years=[], lt=lifetime, dr=discount/100)
        self.prod_cdr_npc = kpi.npc(capex=0, opex=0, income=self.cdr_inc, disc_cost=0, disc_years=[], lt=lifetime, dr=discount/100)
        self.prod_npc_bg = kpi.npc(capex=self.bg_st_capex, opex=self.bg_cost+self.bg_st_opex, income=0, disc_cost=0, disc_years=[], lt=lifetime, dr=discount/100)
        self.prod_npc_tech = kpi.npc(capex=self.capex+upgr_capex, opex=self.opex+upgr_opex-upgr_el, income=0, disc_cost=0, disc_years=[], lt=lifetime, dr=discount/100)
        self.prod_npc_el = kpi.npc(capex=0, opex=self.el_cost+upgr_el, income=0, disc_cost=0, disc_years=[], lt=lifetime, dr=discount/100)
        self.prod_npc_cdr = kpi.npc(capex=0, opex=self.cdr_cost, income=0, disc_cost=0, disc_years=[], lt=lifetime, dr=discount/100)
        self.prod_npc_co2 = kpi.npc(capex=0, opex=0, income=self.cdr_inc, disc_cost=0, disc_years=[], lt=lifetime, dr=discount/100)
        self.prod_npc_bp = kpi.npc(capex=0, opex=0, income=0, disc_cost=0, disc_years=[], lt=lifetime, dr=discount/100)
        self.prod_npc_mpc = kpi.npc(capex=0, opex=0, income=0, disc_cost=0, disc_years=[], lt=lifetime, dr=discount/100)
        # Net present cost per BG
        self.prod_npc_bg = kpi.npc(capex=self.capex+self.bg_st_capex+upgr_capex, opex=self.opex_tot+self.bg_cost+self.bg_st_opex+self.cdr_cost+upgr_opex, income=self.cdr_inc, disc_cost=0, disc_years=[], lt=lifetime, dr=discount/100) * self.bg_energy_factor
        self.prod_npc_no_cdr_bg = kpi.npc(capex=self.capex+self.bg_st_capex+upgr_capex, opex=self.opex_tot+self.bg_cost+self.bg_st_opex+upgr_opex, income=0, disc_cost=0, disc_years=[], lt=lifetime, dr=discount/100) * self.bg_energy_factor
        self.prod_cdr_npc_bg = kpi.npc(capex=0, opex=0, income=self.cdr_inc, disc_cost=0, disc_years=[], lt=lifetime, dr=discount/100) * self.bg_energy_factor
        self.prod_npc_bg_bg = kpi.npc(capex=self.bg_st_capex, opex=self.bg_cost+self.bg_st_opex, income=0, disc_cost=0, disc_years=[], lt=lifetime, dr=discount/100) * self.bg_energy_factor
        self.prod_npc_tech_bg = kpi.npc(capex=self.capex+upgr_capex, opex=self.opex+upgr_opex-upgr_el-self.heat_cost, income=0, disc_cost=0, disc_years=[], lt=lifetime, dr=discount/100) * self.bg_energy_factor
        self.prod_npc_heat_bg = kpi.npc(capex=0, opex=self.heat_cost, income=0, disc_cost=0, disc_years=[], lt=lifetime, dr=discount/100) * self.bg_energy_factor
        self.prod_npc_el_bg = kpi.npc(capex=0, opex=self.el_cost+upgr_el, income=0, disc_cost=0, disc_years=[], lt=lifetime, dr=discount/100) * self.bg_energy_factor
        self.prod_npc_cdr_bg = kpi.npc(capex=0, opex=self.cdr_cost, income=0, disc_cost=0, disc_years=[], lt=lifetime, dr=discount/100) * self.bg_energy_factor
        self.prod_npc_co2_bg = kpi.npc(capex=0, opex=0, income=self.cdr_inc, disc_cost=0, disc_years=[], lt=lifetime, dr=discount/100) * self.bg_energy_factor
        self.prod_npc_bp_bg = kpi.npc(capex=0, opex=0, income=0, disc_cost=0, disc_years=[], lt=lifetime, dr=discount/100) * self.bg_energy_factor
        self.prod_npc_mpc_bg = kpi.npc(capex=0, opex=0, income=0, disc_cost=0, disc_years=[], lt=lifetime, dr=discount/100) * self.bg_energy_factor

    def emissions(self, el_ems, carbon):
        """
        Calculates operational emissions and negative and/or avoided emissions.

        Parameters
        ----------
        el_ems : TYPE
            DESCRIPTION.
        carbon : TYPE
            DESCRIPTION.

        Returns
        -------
        None.

        """
        if self.gas == 'bm':
            self.upgr.emissions(el_ems, carbon)
            self.heat_ems = self.upgr.heat_ems
            self.prod_ems_tot = (self.biogas.bg_ch4_yr * 13.9 * self.biogas.ems / 1000) + (self.el_yr * el_ems / 1000) + self.heat_ems + (carbon.co2_ems*self.co2_cap_yr) # [kgCO2eq/yr]
        elif self.gas == 'bg':
            self.heat_ems = 0
            self.prod_ems_tot = (self.biogas.bg_ch4_yr * 13.9 * self.biogas.ems / 1000) + (self.el_yr * el_ems / 1000) + (carbon.co2_ems*self.co2_cap_yr) # [kgCO2eq/yr]
        self.prod_nci_tot = self.prod_ems_tot - ((1-carbon.co2_chain_leakage)*self.co2_cap_yr) # [kgCO2eq/yr]
        self.cdr_bio_ems_tot = self.co2_cap_yr * carbon.co2_chain_leakage # [kgCO2eq/yr]
        self.prod_ems = self.prod_ems_tot / (self.gas_yr*33.3/1000) # [kgCO2eq/MWh]
        self.prod_nci = self.prod_nci_tot / (self.gas_yr*33.3/1000) # [kgCO2eq/MWh]
        self.bcmp_prod = self.prod_nci_tot / (self.biogas.bg_ch4_yr*13.9/1000) # [kgCO2eq/MWh]
        self.cdr_bio_ems = self.cdr_bio_ems_tot / (self.gas_yr*33.3/1000) # [kgCO2eq/MWh]
        self.co2eq_stored = (1-carbon.co2_chain_leakage)*self.co2_cap_yr # [kgCO2eq/yr]
        # Breakdown
        self.nci_biogas = (self.biogas.bg_ch4_yr * 13.9 * self.biogas.ems / 1000) / (self.gas_yr*33.3/1000) # [kgCO2eq/MWh]
        self.nci_heat = self.heat_ems / (self.gas_yr*33.3/1000) # [kgCO2eq/MWh]
        self.nci_el = (self.el_yr * el_ems / 1000) / (self.gas_yr*33.3/1000) # [kgCO2eq/MWh]
        self.nci_cdr = (carbon.co2_ems*self.co2_cap_yr) / (self.gas_yr*33.3/1000) # [kgCO2eq/MWh]
        self.nci_cdr_neg = ((1-carbon.co2_chain_leakage)*self.co2_cap_yr) / (self.gas_yr*33.3/1000) # [kgCO2eq/MWh]
        self.bcmp_biogas = (self.biogas.bg_ch4_yr * 13.9 * self.biogas.ems / 1000) / (self.biogas.bg_ch4_yr * 13.9/1000) # [kgCO2eq/MWh]
        self.bcmp_heat = self.heat_ems / (self.biogas.bg_ch4_yr * 13.9/1000) # [kgCO2eq/MWh]
        self.bcmp_el = (self.el_yr * el_ems / 1000) / (self.biogas.bg_ch4_yr * 13.9/1000) # [kgCO2eq/MWh]
        self.bcmp_cdr = (carbon.co2_ems*self.co2_cap_yr) / (self.biogas.bg_ch4_yr * 13.9/1000) # [kgCO2eq/MWh]
        self.bcmp_cdr_neg = ((1-carbon.co2_chain_leakage)*self.co2_cap_yr) / (self.biogas.bg_ch4_yr * 13.9/1000) # [kgCO2eq/MWh]
        # Lifetime emissions
        self.prod_nci_life = self.prod_nci_tot * self.lifetime / 1000 # [tCO2eq]
        
                
class Pyrolysis():
    """
    Description...
    """
    
    
    def __init__(self, tech, mode, time):
        """
        Creating instance of methane pyrolysis class for a specific technology type.

        Parameters
        ----------
        tech : str
            Technology type, plasma (pla)

        Returns
        -------
        None.

        """
        self.gas_type = 'h2'
        self.mode = mode
        # Pyrolysis parameters
        self.p_out = 30 # bar
        if tech == 'pla':
            if time == 'st':
                self.h2_yield = 0.24 # [kgH2/kgCH4]
                self.capex_cost = 177500 # [€/(kgH2/h)]
                self.capex_ref = 1000 # [kgH2/h]
                self.sf = 1
                self.sf_flex = 0.7
                self.opex_fix = 4 # [% of CAPEX]
                self.el_dem = 16.8 # [kWh/kgH2]
                self.mpc_yield = 3.1 # [kgC/kgH2]
            elif time == 'lt':
                self.h2_yield = 0.24 # [kgH2/kgCH4]
                self.capex_cost = 111000 #105600 # [€/(kgH2/h)]
                self.capex_ref = 1000 # [kgH2/h]
                self.sf = 1
                self.sf_flex = 0.7
                self.opex_fix = 4 # [% of CAPEX]
                self.el_dem = 11 # [kWh/kgH2]
                self.mpc_yield = 3.1 # [kgC/kgH2]
        else:
            print(f"{tech} is not a valid pyrolysis technology.")
            return
        
        # Upgrading parameters (WHICH TECHNOLOGY TO USE? SHOULD IT BE FLEXIBLE OR NOT? CURRENTLY IS, BUT CCOULD NOT BE IF COMPLEMENTED W/ BM INSTEAD OF BG STORAGE)
        self.upgr = Upgrading('as', 'base', time) 
        
    def operation(self, elec, biogas):
        """
        Calculating conversion system operaion parameters.

        Parameters
        ----------
        flh : TYPE
            DESCRIPTION.
        bg_size : TYPE
            DESCRIPTION.
        bg_flh : TYPE
            DESCRIPTION.
        bg_ch4_hr : TYPE
            DESCRIPTION.
        bg_co2_hr : TYPE
            DESCRIPTION.

        Returns
        -------
        None.

        """
        # Saving inputs
        if self.mode == 'base':
            self.flh = biogas.bg_flh
            self.el_price = elec.price_base
            self.bg_st_days = elec.bg_st_days_base
        elif self.mode == 'flex':
            self.flh = elec.flh_flex
            self.el_price = elec.price_flex
            self.bg_st_days = elec.bg_st_days_flex
        self.biogas = biogas
        # Calculations
        # Biogas upgrading
        self.upgr.operation(elec, biogas)
        self.co2_cap_yr = self.upgr.co2_cap_yr
        # Pyrolysis
        self.gas_hr = (self.biogas.bg_flh/self.flh) * self.biogas.bg_ch4_hr * 16 * self.h2_yield / 1000 # [kgH2/h]
        self.gas_yr = self.gas_hr * self.flh # [kgH2/yr]
        self.gas_yr_en = self.gas_yr * 33.3 # [kWh/yr]
        self.mpc_hr = self.mpc_yield * self.gas_hr # [kgMPC/hr]
        self.mpc_yr = self.mpc_hr * self.flh # [kgMPC/yr]
        self.mp_el_hr = self.gas_hr * self.el_dem # [kW]
        self.mp_el_yr = self.mp_el_hr * self.flh # [kWh/yr]
        self.el_hr = self.mp_el_hr + self.upgr.el_hr # [kW]
        self.el_yr = self.mp_el_yr + self.upgr.el_yr # [kWh/yr]
        self.bg_eff = (self.gas_yr*33.3) / (self.biogas.bg_ch4_yr*13.9)
        # For efficiency calculations
        self.el_cons_yr = self.el_yr
        self.ht_cons_yr = self.upgr.ht_cons_yr
        self.out_eff = self.gas_yr * 33.3 / ((self.biogas.bg_ch4_yr * 13.9) + self.el_cons_yr + self.ht_cons_yr)
        
    def economics(self, lifetime, discount, carbon):
        """
        Calculating technology costs.

        Parameters
        ----------
        bg_price : TYPE
            DESCRIPTION.
        bg_st_days : TYPE
            DESCRIPTION.
        bg_st_capex_cost : TYPE
            DESCRIPTION.
        bg_st_opex_fix : TYPE
            DESCRIPTION.

        Returns
        -------
        None.

        """
        self.lifetime = lifetime
        # Technology
        self.capex = self.capex_ref * self.capex_cost * ((self.gas_hr/self.capex_ref)**self.sf) # [€]
        if self.mode == 'flex':
            self.capex = self.capex_ref * self.capex_cost * ((self.gas_hr/self.capex_ref/(self.biogas.bg_flh/self.flh))**self.sf) # [€]
            self.capex = self.capex * ((self.biogas.bg_flh/self.flh)**self.sf_flex) # [€]
        self.opex = self.capex * self.opex_fix / 100 # [€/yr]
        self.el_cost = self.el_yr * self.el_price / 1000 # [€/yr]
        # Biogas (biomethane storage since assuming continuous upgrading)
        self.bg_cost = self.biogas.bg_ch4_yr * 13.9 * self.biogas.price / 1000 # [€/yr]
        self.bg_st_capex = self.biogas.bg_st_capex_cost * self.bg_st_days * 24 * self.biogas.bg_ch4_hr * 16 / 1000000 # [€] Biogas storage CAPEX
        self.bg_st_opex = self.bg_st_capex * self.biogas.bg_st_opex_fix / 100 # [€/yr]
        # Upgrading
        self.upgr.economics(lifetime, discount, carbon) # IS BIOGAS STORAGE DOUBLE COUNTED? Not anymore I think...
        self.heat_cost = self.upgr.heat_cost # [€/yr]
        self.opex_tot = self.opex + self.el_cost # [€/yr]
        # Carbon
        self.cdr_cost_co2 = carbon.co2_cdr_cost * self.upgr.co2_cap_yr / 1000 # [€/yr]
        self.cdr_inc_co2 = carbon.co2_value * self.upgr.co2_cap_yr * (1-carbon.co2_chain_leakage) / 1000 # [€/yr]
        self.cdr_cost_mpc = carbon.mpc_cdr_cost * self.mpc_yr / 1000 # [€/yr]
        self.cdr_inc_mpc = carbon.mpc_value * self.mpc_yr * (1-carbon.mpc_chain_leakage) / 1000 # [€/yr]
        self.cdr_inc = self.cdr_inc_co2 + self.cdr_inc_mpc
        # LCOE
        self.prod_lcoe = kpi.lcoe(energy=self.gas_yr*33.3/1000, capex=self.capex+self.bg_st_capex+self.upgr.capex, opex=self.opex_tot+self.upgr.opex_tot+self.bg_cost+self.bg_st_opex+self.cdr_cost_co2+self.cdr_cost_mpc, income=self.cdr_inc_co2+self.cdr_inc_mpc, disc_cost=0, disc_years=[], lt=lifetime, dr=discount/100) # [€/MWh]
        self.prod_lcoh = kpi.lcoe(energy=self.gas_yr, capex=self.capex+self.bg_st_capex+self.upgr.capex, opex=self.opex_tot+self.upgr.opex_tot+self.bg_cost+self.bg_st_opex+self.cdr_cost_co2+self.cdr_cost_mpc, income=self.cdr_inc_co2+self.cdr_inc_mpc, disc_cost=0, disc_years=[], lt=lifetime, dr=discount/100) # [€/kgCH4]
        self.prod_lcoe_no_cdr = kpi.lcoe(energy=self.gas_yr*33.3/1000, capex=self.capex+self.bg_st_capex+self.upgr.capex, opex=self.opex_tot+self.upgr.opex_tot+self.bg_cost+self.bg_st_opex, income=0, disc_cost=0, disc_years=[], lt=lifetime, dr=discount/100) # [€/MWh]
        self.prod_lcoh_no_cdr = kpi.lcoe(energy=self.gas_yr, capex=self.capex+self.bg_st_capex+self.upgr.capex, opex=self.opex_tot+self.upgr.opex_tot+self.bg_cost+self.bg_st_opex, income=0, disc_cost=0, disc_years=[], lt=lifetime, dr=discount/100) # [€/kgCH4]
        # LCOE breakdown
        self.lcoe_bg = kpi.lcoe(energy=self.gas_yr*33.3/1000, capex=self.bg_st_capex, opex=self.bg_cost+self.bg_st_opex, income=0, disc_cost=0, disc_years=[], lt=lifetime, dr=discount/100) # [€/MWh]
        self.lcoe_tech = kpi.lcoe(energy=self.gas_yr*33.3/1000, capex=self.capex+self.upgr.capex, opex=self.opex+self.upgr.opex, income=0, disc_cost=0, disc_years=[], lt=lifetime, dr=discount/100) # [€/MWh]
        self.lcoe_el = kpi.lcoe(energy=self.gas_yr*33.3/1000, capex=0, opex=self.el_cost+self.upgr.el_cost, income=0, disc_cost=0, disc_years=[], lt=lifetime, dr=discount/100) # [€/MWh]
        self.lcoe_cdr = kpi.lcoe(energy=self.gas_yr*33.3/1000, capex=0, opex=self.cdr_cost_co2+self.cdr_cost_mpc, income=0, disc_cost=0, disc_years=[], lt=lifetime, dr=discount/100) # [€/MWh]
        self.lcoe_cdr_neg = kpi.lcoe(energy=self.gas_yr*33.3/1000, capex=0, opex=0, income=self.cdr_inc_co2+self.cdr_inc_mpc, disc_cost=0, disc_years=[], lt=lifetime, dr=discount/100) # [€/MWh]
        self.lcoe_o2 = kpi.lcoe(energy=self.gas_yr*33.3/1000, capex=0, opex=0, income=0, disc_cost=0, disc_years=[], lt=lifetime, dr=discount/100) # [€/MWh]
        self.bg_energy_factor = kpi.lcoe(energy=self.biogas.bg_ch4_yr*13.9/1000, capex=1, opex=0, income=0, disc_cost=0, disc_years=[], lt=lifetime, dr=discount/100) # [/MWh]
        # Net present cost
        self.prod_npc = kpi.npc(capex=self.capex+self.bg_st_capex+self.upgr.capex, opex=self.opex_tot+self.upgr.opex_tot+self.bg_cost+self.bg_st_opex+self.cdr_cost_co2+self.cdr_cost_mpc, income=self.cdr_inc_co2+self.cdr_inc_mpc, disc_cost=0, disc_years=[], lt=lifetime, dr=discount/100)
        self.prod_npc_no_cdr = kpi.npc(capex=self.capex+self.bg_st_capex+self.upgr.capex, opex=self.opex_tot+self.upgr.opex_tot+self.bg_cost+self.bg_st_opex, income=0, disc_cost=0, disc_years=[], lt=lifetime, dr=discount/100)
        self.prod_cdr_npc = kpi.npc(capex=0, opex=0, income=self.cdr_inc, disc_cost=0, disc_years=[], lt=lifetime, dr=discount/100)
        self.prod_npc_bg = kpi.npc(capex=self.bg_st_capex, opex=self.bg_cost+self.bg_st_opex, income=0, disc_cost=0, disc_years=[], lt=lifetime, dr=discount/100)
        self.prod_npc_tech = kpi.npc(capex=self.capex+self.upgr.capex, opex=self.opex+self.upgr.opex_tot-self.upgr.el_cost, income=0, disc_cost=0, disc_years=[], lt=lifetime, dr=discount/100)
        self.prod_npc_el = kpi.npc(capex=0, opex=self.el_cost+self.upgr.el_cost, income=0, disc_cost=0, disc_years=[], lt=lifetime, dr=discount/100)
        self.prod_npc_cdr = kpi.npc(capex=0, opex=self.cdr_cost_co2+self.cdr_cost_mpc, income=0, disc_cost=0, disc_years=[], lt=lifetime, dr=discount/100)
        self.prod_npc_co2 = kpi.npc(capex=0, opex=0, income=self.cdr_inc, disc_cost=0, disc_years=[], lt=lifetime, dr=discount/100)
        self.prod_npc_bp = kpi.npc(capex=0, opex=0, income=0, disc_cost=0, disc_years=[], lt=lifetime, dr=discount/100)
        self.prod_npc_mpc = kpi.npc(capex=0, opex=0, income=0, disc_cost=0, disc_years=[], lt=lifetime, dr=discount/100)
        # Net present cost per BG
        self.prod_npc_bg = kpi.npc(capex=self.capex+self.bg_st_capex+self.upgr.capex, opex=self.opex_tot+self.upgr.opex_tot+self.bg_cost+self.bg_st_opex+self.cdr_cost_co2+self.cdr_cost_mpc, income=self.cdr_inc_co2+self.cdr_inc_mpc, disc_cost=0, disc_years=[], lt=lifetime, dr=discount/100) * self.bg_energy_factor
        self.prod_npc_no_cdr_bg = kpi.npc(capex=self.capex+self.bg_st_capex+self.upgr.capex, opex=self.opex_tot+self.upgr.opex_tot+self.bg_cost+self.bg_st_opex, income=0, disc_cost=0, disc_years=[], lt=lifetime, dr=discount/100) * self.bg_energy_factor
        self.prod_cdr_npc_bg = kpi.npc(capex=0, opex=0, income=self.cdr_inc, disc_cost=0, disc_years=[], lt=lifetime, dr=discount/100) * self.bg_energy_factor
        self.prod_npc_bg_bg = kpi.npc(capex=self.bg_st_capex, opex=self.bg_cost+self.bg_st_opex, income=0, disc_cost=0, disc_years=[], lt=lifetime, dr=discount/100) * self.bg_energy_factor
        self.prod_npc_tech_bg = kpi.npc(capex=self.capex+self.upgr.capex, opex=self.opex+self.upgr.opex_tot-self.upgr.el_cost-self.heat_cost, income=0, disc_cost=0, disc_years=[], lt=lifetime, dr=discount/100) * self.bg_energy_factor
        self.prod_npc_heat_bg = kpi.npc(capex=0, opex=self.heat_cost, income=0, disc_cost=0, disc_years=[], lt=lifetime, dr=discount/100) * self.bg_energy_factor
        self.prod_npc_el_bg = kpi.npc(capex=0, opex=self.el_cost+self.upgr.el_cost, income=0, disc_cost=0, disc_years=[], lt=lifetime, dr=discount/100) * self.bg_energy_factor
        self.prod_npc_cdr_bg = kpi.npc(capex=0, opex=self.cdr_cost_co2+self.cdr_cost_mpc, income=0, disc_cost=0, disc_years=[], lt=lifetime, dr=discount/100) * self.bg_energy_factor
        self.prod_npc_co2_bg = kpi.npc(capex=0, opex=0, income=self.cdr_inc, disc_cost=0, disc_years=[], lt=lifetime, dr=discount/100) * self.bg_energy_factor
        self.prod_npc_bp_bg = kpi.npc(capex=0, opex=0, income=0, disc_cost=0, disc_years=[], lt=lifetime, dr=discount/100) * self.bg_energy_factor
        self.prod_npc_mpc_bg = kpi.npc(capex=0, opex=0, income=0, disc_cost=0, disc_years=[], lt=lifetime, dr=discount/100) * self.bg_energy_factor

    def emissions(self, el_ems, carbon):
        """
        Calculates operational emissions and negative and/or avoided emissions.

        Parameters
        ----------
        el_ems : TYPE
            DESCRIPTION.
        carbon : TYPE
            DESCRIPTION.

        Returns
        -------
        None.

        """
        self.upgr.emissions(el_ems, carbon)
        self.heat_ems = self.upgr.heat_ems
        self.prod_ems_tot = ((self.biogas.bg_ch4_yr * 13.9 * self.biogas.ems / 1000) + (self.el_yr * el_ems / 1000) + self.heat_ems + (carbon.co2_ems*self.upgr.co2_cap_yr) + (carbon.mpc_ems*self.mpc_yr)) # [kgCO2eq/yr]
        self.prod_nci_tot = (self.prod_ems_tot - ((1-carbon.co2_chain_leakage)*self.upgr.co2_cap_yr) - ((1-carbon.mpc_chain_leakage)*self.mpc_yr*44/12)) # [kgCO2eq/yr]
        self.cdr_bio_ems_tot = (self.upgr.co2_cap_yr*carbon.co2_chain_leakage) + (self.mpc_yr*carbon.mpc_chain_leakage*44/12) # [kgCO2eq/yr]
        self.prod_ems = self.prod_ems_tot / (self.gas_yr*33.3/1000) # [kgCO2eq/MWh]
        self.prod_nci = self.prod_nci_tot / (self.gas_yr*33.3/1000) # [kgCO2eq/MWh]
        self.bcmp_prod = self.prod_nci_tot / (self.biogas.bg_ch4_yr*13.9/1000) # [kgCO2eq/MWh]
        self.cdr_bio_ems = self.cdr_bio_ems_tot / (self.gas_yr*33.3/1000) # [kgCO2eq/MWh]
        self.co2eq_stored = ((1-carbon.co2_chain_leakage)*self.upgr.co2_cap_yr) + ((1-carbon.mpc_chain_leakage)*self.mpc_yr*44/12) # [kgCO2eq/yr]
        self.co2_ems_bio_yr = self.upgr.co2_ems_bio_yr
        # Breakdown
        self.nci_biogas = (self.biogas.bg_ch4_yr * 13.9 * self.biogas.ems / 1000) / (self.gas_yr*33.3/1000) # [kgCO2eq/MWh]
        self.nci_heat = self.heat_ems / (self.gas_yr*33.3/1000) # [kgCO2eq/MWh]
        self.nci_el = (self.el_yr * el_ems / 1000) / (self.gas_yr*33.3/1000) # [kgCO2eq/MWh]
        self.nci_cdr = ((carbon.co2_ems*self.upgr.co2_cap_yr) + (carbon.mpc_ems*self.mpc_yr)) / (self.gas_yr*33.3/1000) # [kgCO2eq/MWh]
        self.nci_cdr_neg = (((1-carbon.co2_chain_leakage)*self.upgr.co2_cap_yr) + ((1-carbon.mpc_chain_leakage)*self.mpc_yr*44/12)) / (self.gas_yr*33.3/1000) # [kgCO2eq/MWh]
        self.bcmp_biogas = (self.biogas.bg_ch4_yr * 13.9 * self.biogas.ems / 1000) / (self.biogas.bg_ch4_yr * 13.9/1000) # [kgCO2eq/MWh]
        self.bcmp_heat = self.heat_ems / (self.biogas.bg_ch4_yr * 13.9/1000) # [kgCO2eq/MWh]
        self.bcmp_el = (self.el_yr * el_ems / 1000) / (self.biogas.bg_ch4_yr * 13.9/1000) # [kgCO2eq/MWh]
        self.bcmp_cdr = ((carbon.co2_ems*self.upgr.co2_cap_yr) + (carbon.mpc_ems*self.mpc_yr)) / (self.biogas.bg_ch4_yr * 13.9/1000) # [kgCO2eq/MWh]
        self.bcmp_cdr_neg = (((1-carbon.co2_chain_leakage)*self.upgr.co2_cap_yr) + ((1-carbon.mpc_chain_leakage)*self.mpc_yr*44/12)) / (self.biogas.bg_ch4_yr * 13.9/1000) # [kgCO2eq/MWh]
        # Lifetime emissions
        self.prod_nci_life = self.prod_nci_tot * self.lifetime / 1000 # [tCO2eq]
        
       
""" DISTRIBUTION CLASSES """ 
 
      
class Road():
    """
    Description...
    """
    
    def __init__(self, tech, dist, time):
        """
        Creating instance of road distribution class for a specific gas phase.
        
        Comments:
            - Should add gas storages as well! (now included in road cost)
            - And de-liquefaction?

        Parameters
        ----------
        tech : str
            Technology type, compressed (cmp), liquefied (liq)
        dist : str
            Distribution distance, short (srt), long (lng), on-site (ons)

        Returns
        -------
        None.
        """
        self.tech = tech
        self.dist = dist.scenario
        if tech == 'liq' and self.dist != 'ons':
            if time == 'st':
                # Methane
                self.capex_cost_ch4 = 8000 # [€/(kgCH4/h)]
                self.capex_ref_ch4 = 1000 # [kgCH4/h]
                self.sf_ch4 = 1
                self.sf_ch4_flex = 0.8
                self.opex_fix_ch4 = 3 # [% of CAPEX]
                self.el_dem_ch4 = 0.8 # [kWh/kgCH4]
                self.ch4_road_ems = 7 # [kgCO2eq/tCH4]
                self.ch4_road_fuel = 2.7 # [l/t]
                if self.dist == 'srt': # Short distance (100 km)
                    self.road_cost_ch4 = 17 # [€/tLCH4]
                elif self.dist == 'lng': # Long distance (300 km)
                    self.road_cost_ch4 = 40 # [€/tLCH4]
                elif self.dist != 'srt' and self.dist != 'lng' and self.dist != 'ons':
                    print(f"{dist} is not a valid distance for road distribution.")
                    return
                # Hydrogen
                self.capex_cost_h2 = 80000 # [€/(kgH2/h)]
                self.capex_ref_h2 = 1000 # [kgH2/h]
                self.sf_h2 = 1
                self.sf_h2_flex = 0.8
                self.opex_fix_h2 = 3 # [% of CAPEX]
                self.el_dem_h2 = 10 # [kWh/kgH2]
                self.h2_road_ems = 100 # [kgCO2eq/tH2] ???
                self.h2_road_fuel = 270 # [l/t] ???
                if self.dist == 'srt': # Short distance (50 km)
                    self.road_cost_h2 = 60 # [€/tLH2]
                elif self.dist == 'lng': # Long distance (300 km)
                    self.road_cost_h2 = 230 # [€/tLH2]
                elif self.dist != 'srt' and self.dist != 'lng' and self.dist != 'ons':
                    print(f"{self.dist} is not a valid distance for road distribution.")
                    return
            elif time == 'lt':
                # Methane
                self.capex_cost_ch4 = 8000 # [€/(kgCH4/h)]
                self.capex_ref_ch4 = 1000 # [kgCH4/h]
                self.sf_ch4 = 1
                self.sf_ch4_flex = 0.8
                self.opex_fix_ch4 = 3 # [% of CAPEX]
                self.el_dem_ch4 = 0.8 # [kWh/kgCH4]
                self.ch4_road_ems = 7 # [kgCO2eq/tCH4]
                self.ch4_road_fuel = 2.7 # [l/t]
                if self.dist == 'srt': # Short distance (100 km)
                    self.road_cost_ch4 = 17 # [€/tLCH4]
                elif self.dist == 'lng': # Long distance (300 km)
                    self.road_cost_ch4 = 40 # [€/tLCH4]
                elif self.dist != 'srt' and self.dist != 'lng' and self.dist != 'ons':
                    print(f"{self.dist} is not a valid distance for road distribution.")
                    return
                # Hydrogen
                self.capex_cost_h2 = 80000 # [€/(kgH2/h)]
                self.capex_ref_h2 = 1000 # [kgH2/h]
                self.sf_h2 = 1
                self.sf_h2_flex = 0.8
                self.opex_fix_h2 = 3 # [% of CAPEX]
                self.el_dem_h2 = 10 # [kWh/kgH2]
                self.h2_road_ems = 100 # [kgCO2eq/tH2] ???
                self.h2_road_fuel = 2.7 # [l/t] ???
                if self.dist == 'srt': # Short distance (50 km)
                    self.road_cost_h2 = 60 # [€/tLH2]
                elif self.dist == 'lng': # Long distance (300 km)
                    self.road_cost_h2 = 230 # [€/tLH2]
                elif self.dist != 'srt' and self.dist != 'lng' and self.dist != 'ons':
                    print(f"{self.dist} is not a valid distance for road distribution.")
                    return
            
        elif tech == 'cmp' and self.dist != 'ons':
            if time == 'st':
                # Methane
                self.capex_cost_ch4 = 1700 # [€/kW]
                self.capex_ref_ch4 = 1 # [kW]
                self.sf_ch4 = 1
                self.sf_ch4_flex = 0.5
                self.opex_fix_ch4 = 5 # [% of CAPEX]
                self.el_dem_ch4 = 0 # [kWh/kgCH4] calculated in economics function
                self.ch4_road_ems = 30 # [kgCO2eq/tCH4]
                self.ch4_road_fuel = 2.7 # [l/t] ???
                if self.dist == 'srt': # Short distance (100 km)
                    self.road_cost_ch4 = 80 # [€/tCCH4]
                    self.road_ems_ch4 = 30 # [kgCO2eq/tCH4]
                elif self.dist == 'lng': # Long distance (300 km)
                    self.road_cost_ch4 = 200 # [€/tCCH4]
                    self.road_ems_ch4 = 90 # [kgCO2eq/tCH4]
                elif self.dist != 'srt' and self.dist != 'lng' and self.dist != 'ons':
                    print(f"{self.dist} is not a valid distance for road distribution.")
                    return
                # Hydrogen
                self.capex_cost_h2 = 2800 # [€/(kgH2/h)]
                self.capex_ref_h2 = 1 # [kgH2/h]
                self.sf_h2 = 1
                self.sf_h2_flex = 0.5
                self.opex_fix_h2 = 5 # [% of CAPEX]
                self.el_dem_h2 = 0 # [kWh/kgH2] calculated in economics function
                self.h2_road_ems = 220 # [kgCO2eq/tH2]
                self.h2_road_fuel = 80 # [l/t]
                if self.dist == 'srt': # Short distance (100 km)
                    self.road_cost_h2 = 1000 # [€/tCH2]
                    self.road_ems_h2 = 220 # [kgCO2eq/tCH4]
                elif self.dist == 'lng': # Long distance (300 km)
                    self.road_cost_h2 = 1500 # [€/tCH2]
                    self.road_ems_h2 = 930 # [kgCO2eq/tCH2]
                elif self.dist != 'srt' and self.dist != 'lng' and self.dist != 'ons':
                    print(f"{self.dist} is not a valid distance for road distribution.")
                    return
            elif time =='lt':
                # Methane
                self.capex_cost_ch4 = 1700 # [€/kW]
                self.capex_ref_ch4 = 1 # [kW]
                self.sf_ch4 = 1
                self.sf_ch4_flex = 0.5
                self.opex_fix_ch4 = 5 # [% of CAPEX]
                self.el_dem_ch4 = 0 # [kWh/kgCH4] calculated in economics function
                self.ch4_road_ems = 6 # [kgCO2eq/tCH4]
                self.ch4_road_fuel = 2.7 # [l/t] ???
                if self.dist == 'srt': # Short distance (100 km)
                    self.road_cost_ch4 = 80 # [€/tCCH4]
                    self.road_ems_ch4 = 6 # [kgCO2eq/tCH4]
                elif self.dist == 'lng': # Long distance (300 km)
                    self.road_cost_ch4 = 200 # [€/tCCH4]
                    self.road_ems_ch4 = 18 # [kgCO2eq/tCCH4]
                elif self.dist != 'srt' and self.dist != 'lng' and self.dist != 'ons':
                    print(f"{self.dist} is not a valid distance for road distribution.")
                    return
                # Hydrogen
                self.capex_cost_h2 = 2800 # [€/(kgH2/h)]
                self.capex_ref_h2 = 1 # [kgH2/h]
                self.sf_h2 = 1
                self.sf_h2_flex = 0.5
                self.opex_fix_h2 = 5 # [% of CAPEX]
                self.el_dem_h2 = 0 # [kWh/kgH2] calculated in economics function
                self.h2_road_ems = 220 # [kgCO2eq/tH2]
                self.h2_road_fuel = 80 # [l/t]
                if self.dist == 'srt': # Short distance (100 km)
                    self.road_cost_h2 = 1000 # [€/tCH2]
                    self.road_ems_h2 = 220 # [kgCO2eq/tCH2]
                elif self.dist == 'lng': # Long distance (300 km)
                    self.road_cost_h2 = 1500 # [€/tCH2]
                    self.road_ems_ch4 = 220 # [kgCO2eq/tCH2]
                elif self.dist != 'srt' and self.dist != 'lng' and self.dist != 'ons':
                    print(f"{self.dist} is not a valid distance for road distribution.")
                    return
            
        elif self.dist == 'ons':
            # Methane
            self.capex_cost_ch4 = 0 # [€/(kgCH4/h)]
            self.capex_ref_ch4 = 1000 # [kgCH4/h]
            self.sf_ch4 = 1
            self.sf_ch4_flex = 0.8
            self.opex_fix_ch4 = 0 # [% of CAPEX]
            self.el_dem_ch4 = 0 # [kWh/kgCH4]
            self.road_cost_ch4 = 0 # [€/tLCH4]
            self.ch4_road_ems = 0 # [kgCO2eq/tCH4]
            # Hydrogen
            self.capex_cost_h2 = 0 # [€/(kgH2/h)]
            self.capex_ref_h2 = 1000 # [kgH2/h]
            self.sf_h2 = 1
            self.sf_h2_flex = 0.8
            self.opex_fix_h2 = 0 # [% of CAPEX]
            self.el_dem_h2 = 0 # [kWh/kgH2]
            self.road_cost_h2 = 0 # [€/tLH2]
            self.ch4_road_ems = 0 # [kgCO2eq/tH2]
        else:
            print(f"{tech} is not a valid road distribution technology.")
            
                
    def economics(self, gas_type, mode, gas_hr, gas_yr, el_price, bg_flh, flh, p_i, lifetime, discount, bg_factor):
        """
        Calculating distribution costs.
        
        Comment:
            - Should implement production output pressure, since it can vary!

        Parameters
        ----------
        flh : TYPE
            DESCRIPTION.
        bg_flh : TYPE
            DESCRIPTION.
        gas_hr : TYPE
            DESCRIPTION.
        gas_yr : TYPE
            DESCRIPTION.
        el_price : TYPE
            DESCRIPTION.
        lifetime : TYPE
            DESCRIPTION.
        discount : TYPE
            DESCRIPTION.

        Returns
        -------
        None.
        
        """
        self.lifetime = lifetime
        self.gas_type = gas_type
        self.gas_yr = gas_yr
        if gas_type == 'ch4':
            if self.tech == 'cmp' and self.dist != 'ons': # Compression
                self.n_gas = gas_hr * (1000 / 16) / 3600 # [mol/s]
                self.p_o = 250
                self.cmp_el = compression(n_gas=self.n_gas, p_out=self.p_o, p_in=p_i, N=4, k=1.3, Z=1, T_in=40, n_is=0.75, n_mot=0.95) # [kW]
                self.el_dem_ch4 = self.cmp_el / gas_hr # [kWh/kgCH4]
                self.capex = self.capex_cost_ch4 * self.capex_ref_ch4 * ((self.cmp_el/self.capex_ref_ch4)**self.sf_ch4) # [€]
                if mode == 'flex':
                    self.capex = self.capex_cost_ch4 * self.capex_ref_ch4 * ((self.cmp_el/self.capex_ref_ch4/(bg_flh/flh))**self.sf_ch4) # [€]
                    self.capex = self.capex * ((bg_flh/flh)**self.sf_ch4_flex) # [€]
            elif self.tech == 'liq' and self.dist != 'ons': # Liquefaction
                self.capex = self.capex_cost_ch4 * self.capex_ref_ch4 * ((gas_hr/self.capex_ref_ch4)**self.sf_ch4) # [€]
                self.p_o = 1
                self.el_dem_ch4 = 0.8
                if mode == 'flex':
                    self.capex = self.capex_cost_ch4 * self.capex_ref_ch4 * ((gas_hr/self.capex_ref_ch4/(bg_flh/flh))**self.sf_ch4) # [€]
                    self.capex = self.capex * ((bg_flh/flh)**self.sf_ch4_flex) # [€]
            elif self.dist == 'ons':
                self.capex = 0
            # Technology
            self.opex = self.capex * self.opex_fix_ch4 / 100 # [€/yr]
            # Electricity
            self.el_yr = self.el_dem_ch4 * gas_yr # [kWh/yr]
            self.el_cost = self.el_yr * el_price / 1000 # [€/yr]
            # Overall
            self.opex_tot = self.opex + self.el_cost # [€/yr]
            self.dist_cost = self.road_cost_ch4 * gas_yr / 1000 # [€/yr]
            # LCOE
            self.dist_lcoe = kpi.lcoe(energy=gas_yr*13.9/1000, capex=self.capex, opex=self.opex_tot+self.dist_cost, income=0, disc_cost=0, disc_years=[], lt=lifetime, dr=discount/100) # [€/MWh]
            self.dist_lcogas = kpi.lcoe(energy=gas_yr, capex=self.capex, opex=self.opex_tot+self.dist_cost, income=0, disc_cost=0, disc_years=[], lt=lifetime, dr=discount/100) # [€/kg]
            # LCOE breakdown
            self.lcoe_tech = kpi.lcoe(energy=gas_yr*13.9/1000, capex=self.capex, opex=self.opex, income=0, disc_cost=0, disc_years=[], lt=lifetime, dr=discount/100) # [€/MWh]
            self.lcoe_el = kpi.lcoe(energy=gas_yr*13.9/1000, capex=0, opex=self.el_cost, income=0, disc_cost=0, disc_years=[], lt=lifetime, dr=discount/100) # [€/MWh]
            self.lcoe_dist = kpi.lcoe(energy=gas_yr*13.9/1000, capex=0, opex=self.dist_cost, income=0, disc_cost=0, disc_years=[], lt=lifetime, dr=discount/100) # [€/MWh]
            # Net present cost
            self.dist_npc = kpi.npc(capex=self.capex, opex=self.opex_tot+self.dist_cost, income=0, disc_cost=0, disc_years=[], lt=lifetime, dr=discount/100) # [€]
            self.dist_npc_el = kpi.npc(capex=0, opex=self.el_cost, income=0, disc_cost=0, disc_years=[], lt=lifetime, dr=discount/100) # [€]
            # Net present cost per BG
            self.dist_npc_tech_bg = kpi.npc(capex=self.capex, opex=self.opex_tot-self.el_cost, income=0, disc_cost=0, disc_years=[], lt=lifetime, dr=discount/100) * bg_factor # [€]
            self.dist_npc_el_bg = kpi.npc(capex=0, opex=self.el_cost, income=0, disc_cost=0, disc_years=[], lt=lifetime, dr=discount/100) * bg_factor # [€]
            self.dist_npc_road_bg = kpi.npc(capex=0, opex=self.dist_cost, income=0, disc_cost=0, disc_years=[], lt=lifetime, dr=discount/100) * bg_factor # [€]
            
        elif gas_type == 'h2':
            if self.tech == 'cmp' and self.dist != 'ons': # Compression
                self.n_gas = gas_hr * (1000 / 2) / 3600 # [mol/s]
                self.p_o = 250
                self.cmp_el = compression(n_gas=self.n_gas, p_out=self.p_o, p_in=p_i, N=4, k=1.4, Z=1.1, T_in=40, n_is=0.75, n_mot=0.95) # [kW]
                self.el_dem_h2 = self.cmp_el / gas_hr # [kWh/kgh2]
                self.capex = self.capex_cost_h2 * self.capex_ref_h2 * ((self.cmp_el/self.capex_ref_h2)**self.sf_h2) # [€]
                if mode == 'flex':
                    self.capex = self.capex_cost_h2 * self.capex_ref_h2 * ((self.cmp_el/self.capex_ref_h2/(bg_flh/flh))**self.sf_h2) # [€]
                    self.capex = self.capex * ((bg_flh/flh)**self.sf_h2_flex) # [€]
            elif self.tech == 'liq' and self.dist != 'ons': # Liquefaction
                self.capex = self.capex_cost_h2 * self.capex_ref_h2 * ((gas_hr/self.capex_ref_h2)**self.sf_h2) # [€]
                self.p_o = 1
                self.el_dem_h2 = 10
                if mode == 'flex':
                    self.capex = self.capex_cost_h2 * self.capex_ref_h2 * ((gas_hr/self.capex_ref_h2/(bg_flh/flh))**self.sf_h2) # [€]
                    self.capex = self.capex * ((bg_flh/flh)**self.sf_h2_flex) # [€]
            elif self.dist == 'ons':
                self.capex = 0
            # Technology
            self.opex = self.capex * self.opex_fix_h2 / 100 # [€/yr]
            # Electricity
            self.el_yr = self.el_dem_h2 * gas_yr # [kWh/yr]
            self.el_cost = self.el_yr * el_price / 1000 # [€/yr]
            # Overall
            self.opex_tot = self.opex + self.el_cost # [€/yr]
            self.dist_cost = self.road_cost_h2 * gas_yr / 1000 # [€/yr]
            # LCOE
            self.dist_lcoe = kpi.lcoe(energy=gas_yr*33.3/1000, capex=self.capex, opex=self.opex_tot+self.dist_cost, income=0, disc_cost=0, disc_years=[], lt=lifetime, dr=discount/100) # [€/MWh]
            self.dist_lcogas = kpi.lcoe(energy=gas_yr, capex=self.capex, opex=self.opex_tot+self.dist_cost, income=0, disc_cost=0, disc_years=[], lt=lifetime, dr=discount/100) # [€/kg]
            # LCOE breakdown
            self.lcoe_tech = kpi.lcoe(energy=gas_yr*33.3/1000, capex=self.capex, opex=self.opex, income=0, disc_cost=0, disc_years=[], lt=lifetime, dr=discount/100) # [€/MWh]
            self.lcoe_el = kpi.lcoe(energy=gas_yr*33.3/1000, capex=0, opex=self.el_cost, income=0, disc_cost=0, disc_years=[], lt=lifetime, dr=discount/100) # [€/MWh]
            self.lcoe_dist = kpi.lcoe(energy=gas_yr*33.3/1000, capex=0, opex=self.dist_cost, income=0, disc_cost=0, disc_years=[], lt=lifetime, dr=discount/100) # [€/MWh]
            # Net present cost
            self.dist_npc = kpi.npc(capex=self.capex, opex=self.opex_tot+self.dist_cost, income=0, disc_cost=0, disc_years=[], lt=lifetime, dr=discount/100) # [€]
            self.dist_npc_el = kpi.npc(capex=0, opex=self.el_cost, income=0, disc_cost=0, disc_years=[], lt=lifetime, dr=discount/100) # [€]
            # Net present cost per BG
            self.dist_npc_tech_bg = kpi.npc(capex=self.capex, opex=self.opex_tot-self.el_cost, income=0, disc_cost=0, disc_years=[], lt=lifetime, dr=discount/100) * bg_factor # [€]
            self.dist_npc_el_bg = kpi.npc(capex=0, opex=self.el_cost, income=0, disc_cost=0, disc_years=[], lt=lifetime, dr=discount/100) * bg_factor # [€]
            self.dist_npc_road_bg = kpi.npc(capex=0, opex=self.dist_cost, income=0, disc_cost=0, disc_years=[], lt=lifetime, dr=discount/100) * bg_factor # [€]
        
        # For efficiency calculations
        self.el_cons_yr = self.el_yr
        if self.gas_type == 'ch4':
            self.fuel_cons_yr = 10 * self.ch4_road_fuel * self.gas_yr / 1000 # [kWh/yr]
        elif self.gas_type == 'h2':
            self.fuel_cons_yr = 10 * self.h2_road_fuel * self.gas_yr / 1000 # [kWh/yr]
            

    def emissions(self, el_ems, biogas):
        """
        Calculating distribution climate impact.  
        
        """
        if self.gas_type == 'ch4':
            self.el_ems_yr = (self.el_yr * el_ems / 1000)
            self.road_ems_yr = (self.gas_yr * self.ch4_road_ems / 1000)
            self.dist_ems_tot = (self.el_yr * el_ems / 1000) + (self.gas_yr * self.ch4_road_ems / 1000) # [kgCO2eq/yr]
            self.dist_nci = self.dist_ems_tot / (self.gas_yr*13.9/1000) # [kgCO2eq/MWh]
            # Breakdown
            self.nci_dist_el = (self.el_yr * el_ems / 1000) / (self.gas_yr*13.9/1000) # [kgCO2eq/MWh]
            self.nci_dist_fuel = (self.gas_yr * self.ch4_road_ems / 1000) / (self.gas_yr*13.9/1000) # [kgCO2eq/MWh]
        elif self.gas_type == 'h2':
            self.dist_ems_tot = (self.el_yr * el_ems / 1000) + (self.gas_yr * self.h2_road_ems / 1000) # [kgCO2eq/yr]
            self.dist_nci = self.dist_ems_tot / (self.gas_yr*33.3/1000) # [kgCO2eq/MWh]
            # Breakdown
            self.nci_dist_el = (self.el_yr * el_ems / 1000) / (self.gas_yr*33.3/1000) # [kgCO2eq/MWh]
            self.nci_dist_fuel = (self.gas_yr * self.ch4_road_ems / 1000) / (self.gas_yr*33.3/1000) # [kgCO2eq/MWh]
        self.bcmp_prod = self.dist_ems_tot / (biogas.bg_ch4_yr*13.9/1000) # [kgCO2eq/MWh]
        # Breakdown
        self.bcmp_el = (self.el_yr * el_ems / 1000) / (biogas.bg_ch4_yr*13.9/1000) # [kgCO2eq/MWh]
        self.bcmp_fuel = (self.gas_yr * self.ch4_road_ems / 1000) / (biogas.bg_ch4_yr*13.9/1000) # [kgCO2eq/MWh]
        # Lifetime emissions
        self.dist_nci_life = self.dist_nci * self.lifetime / 1000 # [tCO2eq]
        
        
        
class Grid():
    """
    Definition...
    How to define grid scenarios?
    New/refurbished: compression, injection, pipeline (cost depending on biogas scale and distance?)
    Existing: compression, injection, and short (1 km) pipeline to existing grid?
    
    Comments:
        - Not yet implemented anything for pipelines or injeciton based on scale!
        - Need to add grid connection pipeline now in existing case to all cases for fair comparison?
            - Its size should be based on hourly production, e.g. flh_flex?
    
    """
    ch4_p = 5 # [bar]
    h2_p = 5 # [bar]
    pipe_lifetime = 25 # [years]
    cmp_lifetime = 25 # [years]
    inj_lifetime = 25 # [years]
    discount = 8 # [%]
    
    def __init__(self, tech, dist, time):
        """
        Creating instance of road distribution class for a specific gas phase.

        Parameters
        ----------
        tech : str
            Technology type, new (new), refurbished (ref), existing (ext)
        dist : str
            Distribution distance, short (srt), long (lng), on-site (ons)

        Returns
        -------
        None.
        """
        self.tech = tech
        self.dist = dist.scenario
        # Compression (Assuming no compression is needed)
        if time == 'st':
            # Methane
            self.capex_cost_cmp_ch4 = 1700 # [€/kW]
            self.capex_ref_cmp_ch4 = 1 # [kW]
            self.sf_cmp_ch4 = 1
            self.sf_cmp_ch4_flex = 0.5
            self.opex_fix_cmp_ch4 = 5 # [% of CAPEX]
            self.el_dem_cmp_ch4 = 0 # [kWh/kgCH4] calculated in economics function
            # Hydrogen
            self.capex_cost_cmp_h2 = 2800 # [€/(kgH2/h)]
            self.capex_ref_cmp_h2 = 1 # [kgH2/h]
            self.sf_cmp_h2 = 1
            self.sf_cmp_h2_flex = 0.5
            self.opex_fix_cmp_h2 = 5 # [% of CAPEX]
            self.el_dem_cmp_h2 = 0 # [kWh/kgH2] calculated in economics function
        elif time == 'lt':
            # Methane
            self.capex_cost_cmp_ch4 = 1700 # [€/kW]
            self.capex_ref_cmp_ch4 = 1 # [kW]
            self.sf_cmp_ch4 = 1
            self.sf_cmp_ch4_flex = 0.5
            self.opex_fix_cmp_ch4 = 5 # [% of CAPEX]
            self.el_dem_cmp_ch4 = 0 # [kWh/kgCH4] calculated in economics function
            # Hydrogen
            self.capex_cost_cmp_h2 = 2800 # [€/(kgH2/h)]
            self.capex_ref_cmp_h2 = 1 # [kgH2/h]
            self.sf_cmp_h2 = 1
            self.sf_cmp_h2_flex = 0.5
            self.opex_fix_cmp_h2 = 5 # [% of CAPEX]
            self.el_dem_cmp_h2 = 0 # [kWh/kgH2] calculated in economics function
            
        # Injection
        if time == 'st':
            # Methane
            self.inj_capex_ch4 = 500000 # [€]
            # Hydrogen
            self.inj_capex_h2 = 500000 # [€]
        elif time == 'lt':
            # Methane
            self.inj_capex_ch4 = 500000 # [€]
            # Hydrogen
            self.inj_capex_h2 = 500000 # [€]

        if dist.scenario == 'ons':
            # Methane
            self.capex_cost_cmp_ch4 = 0 # [€/kW]
            self.inj_capex_ch4 = 0 # [€]
            # Hydrogen
            self.capex_cost_cmp_h2 = 0 # [€/(kgH2/h)]
            self.inj_capex_h2 = 0 # [€]
            
        # Pipeline
        if tech == 'new' and dist.scenario != 'ons':
            self.distance = dist.distance # [km]
            if time == 'st':
                # Methane
                self.capex_cost_pip_ch4 = 1500 # [€/m]
                self.opex_fix_pip_ch4 = 2 # [%]
                self.pip_cap_ch4 = 10000 # [MtCH4/yr]
                self.pipe_ch4_cost = 0.01 # [€/(kg*1000km)]
                # Hydrogen
                self.capex_cost_pip_h2 = 3000 # [€/m]
                self.opex_fix_pip_h2 = 2 # [%]
                self.pip_cap_h2 = 3400 # [MtH2/yr]
                self.pipe_h2_cost = 0.16 # [€/(kg*1000km)]
            elif time == 'lt':
                # Methane
                self.capex_cost_pip_ch4 = 1500 # [€/m]
                self.opex_fix_pip_ch4 = 2 # [%]
                self.pip_cap_ch4 = 10000 # [MtCH4/yr]
                self.pipe_ch4_cost = 0.01 # [€/(kg*1000km)]
                # Hydrogen
                self.capex_cost_pip_h2 = 3000 # [€/m]
                self.opex_fix_pip_h2 = 2 # [%]
                self.pip_cap_h2 = 3400 # [MtH2/yr]
                self.pipe_h2_cost = 0.16 # [€/(kg*1000km)]
            
        elif tech == 'ref' and dist.scenario != 'ons':
            self.distance = dist.distance # [km]
            if time == 'st':
                # Methane
                self.capex_cost_pip_ch4 = 0 # [€/m]
                self.opex_fix_pip_ch4 = 2 # [%]
                self.pip_cap_ch4 = 10000 # [MtCH4/yr]
                self.pipe_ch4_cost = 0 # [€/(kg*1000km)]
                # Hydrogen
                self.capex_cost_pip_h2 = 500 # [€/m]
                self.opex_fix_pip_h2 = 2 # [%]
                self.pip_cap_h2 = 3400 # [MtH2/yr]
                self.pipe_h2_cost = 0.08 # [€/(kg*1000km)]
            elif time == 'lt':
                # Methane
                self.capex_cost_pip_ch4 = 0 # [€/m]
                self.opex_fix_pip_ch4 = 2 # [%]
                self.pip_cap_ch4 = 10000 # [MtCH4/yr]
                self.pipe_ch4_cost = 0 # [€/(kg*1000km)]
                # Hydrogen
                self.capex_cost_pip_h2 = 500 # [€/m]
                self.opex_fix_pip_h2 = 2 # [%]
                self.pip_cap_h2 = 3400 # [MtH2/yr]
                self.pipe_h2_cost = 0.08 # [€/(kg*1000km)]
                
                
        elif tech == 'ext' and dist.scenario != 'ons':
            self.distance = 10 # [km]
            if time == 'st':
                # Methane
                self.capex_cost_pip_ch4 = 600 # [€/m]
                self.opex_fix_pip_ch4 = 1 # [%]
                # self.pip_cap_ch4 = 10000 # [MtCH4/yr]
                # self.pipe_ch4_cost = 0.01 # [€/(kg*1000km)]
                # Hydrogen
                self.capex_cost_pip_h2 = 700 # [€/m]
                self.opex_fix_pip_h2 = 1 # [%]
                # self.pip_cap_h2 = 3400 # [MtH2/yr]
                # self.pipe_h2_cost = 0.16 # [€/(kg*1000km)]
            elif time == 'lt':
                # Methane
                self.capex_cost_pip_ch4 = 600 # [€/m]
                self.opex_fix_pip_ch4 = 1 # [%]
                # self.pip_cap_ch4 = 10000 # [MtCH4/yr]
                # self.pipe_ch4_cost = 0.01 # [€/(kg*1000km)]
                # Hydrogen
                self.capex_cost_pip_h2 = 700 # [€/m]
                self.opex_fix_pip_h2 = 1 # [%]   
                # self.pip_cap_h2 = 3400 # [MtH2/yr]
                # self.pipe_h2_cost = 0.16 # [€/(kg*1000km)]
            
        elif dist.scenario == 'ons':
            self.distance = 0 # [km]
            # Methane
            self.capex_cost_pip = 0 # [€/m]
            self.opex_fix_pip = 2 # [%]
            self.pipe_ch4_cost = 0 # [€/(kg*1000km)]
            # Hydrogen
            self.capex_cost_pip = 0 # [€/m]
            self.opex_fix_pip = 2 # [%]
            self.pipe_h2_cost = 0 # [€/(kg*1000km)]
        elif time == 'lt':
            # Methane
            self.capex_cost_pip = 0 # [€/m]
            self.opex_fix_pip = 2 # [%]
            self.pipe_ch4_cost = 0 # [€/(kg*1000km)]
            # Hydrogen
            self.capex_cost_pip = 0 # [€/m]
            self.opex_fix_pip = 2 # [%] 
            self.pipe_h2_cost = 0 # [€/(kg*1000km)]
            
        else:
            print(f"{tech} is not a valid road distribution technology.")
        
    def economics(self, gas_type, mode, gas_hr, gas_yr, el_price, bg_flh, flh, p_i, lifetime, discount, bg_factor):
        """
        Calculating grid distribution costs.
        
        Comment:
            - Should implement production output pressure, since it can vary!

        Parameters
        ----------
        flh : TYPE
            DESCRIPTION.
        bg_flh : TYPE
            DESCRIPTION.
        gas_hr : TYPE
            DESCRIPTION.
        gas_yr : TYPE
            DESCRIPTION.
        el_price : TYPE
            DESCRIPTION.
        lifetime : TYPE
            DESCRIPTION.
        discount : TYPE
            DESCRIPTION.

        Returns
        -------
        None.
        
        """
        self.lifetime = lifetime
        self.gas_yr = gas_yr
        self.gas_type = gas_type
        if gas_type == 'ch4': # Methane
            # Compression (assuming no compression is needed)
            self.n_gas = gas_hr * (1000 / 16) / 3600 # [mol/s]
            self.p_o = self.ch4_p
            if p_i > self.p_o:
                self.p_i = self.p_o
            else:
                self.p_i = p_i
            self.cmp_el = compression(n_gas=self.n_gas, p_out=self.p_o, p_in=self.p_i, N=4, k=1.3, Z=1, T_in=40, n_is=0.75, n_mot=0.95) # [kW]
            self.el_dem_cmp = self.cmp_el / gas_hr # [kWh/kgCH4]
            self.capex_cmp = self.capex_cost_cmp_ch4 * self.capex_ref_cmp_ch4 * ((self.cmp_el/self.capex_ref_cmp_ch4)**self.sf_cmp_ch4) # [€]
            if mode == 'flex':
                self.capex_cmp = self.capex_cost_cmp_ch4 * self.capex_ref_cmp_ch4 * ((self.cmp_el/self.capex_ref_cmp_ch4/(bg_flh/flh))**self.sf_cmp_ch4) # [€]
                self.capex_cmp = self.capex_cmp * ((bg_flh/flh)**self.sf_cmp_ch4_flex) # [€]
            self.opex_cmp = self.capex_cmp * self.opex_fix_cmp_ch4 / 100 # [€/yr]
            if self.dist != 'ons':
                self.el_yr = self.el_dem_cmp * gas_yr # [kWh/yr]
            elif self.dist == 'ons':
                self.el_yr = 0 # [kWh/yr]
            self.el_cost = self.el_yr * el_price / 1000 # [€/yr]
            # Plant level costs
            self.grid_cost_cmp = kpi.lcoe(gas_yr*13.9/1000, self.capex_cmp, self.opex_cmp + self.el_cost, 0, 0, [], self.cmp_lifetime, self.discount/100) # [€/MWh]
            self.grid_cost_inj = kpi.lcoe(gas_yr*13.9/1000, self.inj_capex_ch4, 0, 0, 0, [], self.inj_lifetime, self.discount/100) # [€/MWh]
            # Pipeline cost
            self.grid_cost_pip = kpi.lcoe(gas_yr*13.9/1000, self.capex_cost_pip_ch4*self.distance*1000, 0, 0, 0, [], self.pipe_lifetime, self.discount/100) # [€/MWh]
            # self.grid_cost_pip = self.capex_cost_pip_ch4 * self.distance * 1000 / (gas_yr*13.9/1000) # [€/MWh]
            # Total grid cost
            self.dist_lcoe = self.grid_cost_cmp + self.grid_cost_inj + self.grid_cost_pip # [€/MWh]
            self.dist_lcogas = self.dist_lcoe * 13.9 / 1000 # [€/kgCH4]
            # LCOE breakdown
            self.lcoe_tech = self.grid_cost_cmp + self.grid_cost_pip # [€/MWh]
            self.lcoe_el = 0 # [€/MWh]
            self.lcoe_dist = self.grid_cost_inj # [€/MWh]
            # Net present cost
            self.dist_npc_cmp = kpi.npc(self.capex_cmp, self.opex_cmp + self.el_cost, 0, 0, [], self.cmp_lifetime, self.discount/100)
            self.dist_npc_inj = kpi.npc(self.inj_capex_ch4, 0, 0, 0, [], self.inj_lifetime, self.discount/100)
            self.dist_npc_pip = self.capex_cost_pip_ch4 * self.distance * 1000
            self.dist_npc = self.dist_npc_cmp + self.dist_npc_inj + self.dist_npc_pip
            self.dist_npc_el = kpi.npc(0, self.el_cost, 0, 0, [], self.cmp_lifetime, self.discount/100)
            # Net present cost per BG
            self.dist_npc_el_bg = kpi.npc(0, self.el_cost, 0, 0, [], self.cmp_lifetime, self.discount/100) * bg_factor
            self.dist_npc_tech_bg = (self.dist_npc - self.dist_npc_el) * bg_factor
            # For efficiency calculations
            self.el_cons_yr = self.el_yr
            self.fuel_cons_yr = 0
            
        elif gas_type == 'h2': # Hydrogen
            # Compression (assuming no compression is needed)
            self.n_gas = gas_hr * (1000 / 2) / 3600 # [mol/s]
            self.p_o = self.h2_p
            if p_i > self.p_o:
                self.p_i = self.p_o
            else:
                self.p_i = p_i
            self.cmp_el = compression(n_gas=self.n_gas, p_out=self.p_o, p_in=self.p_i, N=4, k=1.4, Z=1, T_in=40, n_is=0.75, n_mot=0.95) # [kW]
            self.el_dem_cmp = self.cmp_el / gas_hr # [kWh/kgH2]
            self.capex_cmp = self.capex_cost_cmp_h2 * self.capex_ref_cmp_h2 * ((self.cmp_el/self.capex_ref_cmp_h2)**self.sf_cmp_h2) # [€]
            if mode == 'flex':
                self.capex_cmp = self.capex_cost_cmp_h2 * self.capex_ref_cmp_h2 * ((self.cmp_el/self.capex_ref_cmp_h2/(bg_flh/flh))**self.sf_cmp_h2) # [€]
                self.capex_cmp = self.capex_cmp * ((bg_flh/flh)**self.sf_cmp_h2_flex) # [€]
            self.opex_cmp = self.capex_cmp * self.opex_fix_cmp_h2 / 100 # [€/yr]
            if self.dist != 'ons':
                self.el_yr = self.el_dem_cmp * gas_yr # [kWh/yr]
            elif self.dist == 'ons':
                self.el_yr = 0 # [kWh/yr]
            self.el_cost = self.el_yr * el_price / 1000 # [€/yr]
            # Plant level costs
            self.grid_cost_cmp = kpi.lcoe(gas_yr*33.3/1000, self.capex_cmp, self.opex_cmp + self.el_cost, 0, 0, [], self.cmp_lifetime, self.discount/100) # [€/MWh]
            self.grid_cost_inj = kpi.lcoe(gas_yr*33.3/1000, self.inj_capex_h2, 0, 0, 0, [], self.inj_lifetime, self.discount/100) # [€/MWh]
            # Pipeline cost
            self.grid_cost_pip = kpi.lcoe(gas_yr*33.3/1000, self.capex_cost_pip_h2*self.distance*1000, 0, 0, 0, [], self.pipe_lifetime, self.discount/100) # [€/MWh]
            # self.grid_cost_pip = self.capex_cost_pip_h2 * self.distance * 1000 / (gas_yr*33.3/1000) # [€/MWh]
            # Total grid cost
            self.dist_lcoe = self.grid_cost_cmp + self.grid_cost_inj + self.grid_cost_pip # [€/MWh]
            self.dist_lcogas = self.dist_lcoe * 33.3 / 1000 # [€/kgCH4]
            # LCOE breakdown
            self.lcoe_tech = self.grid_cost_cmp + self.grid_cost_pip # [€/MWh]
            self.lcoe_el = 0 # [€/MWh]
            self.lcoe_dist = self.grid_cost_inj # [€/MWh]
            # Net present cost
            self.dist_npc_cmp = kpi.npc(self.capex_cmp, self.opex_cmp + self.el_cost, 0, 0, [], self.cmp_lifetime, self.discount/100)
            self.dist_npc_inj = kpi.npc(self.inj_capex_ch4, 0, 0, 0, [], self.inj_lifetime, self.discount/100)
            self.dist_npc_pip = self.capex_cost_pip_h2 * self.distance * 1000
            self.dist_npc = self.dist_npc_cmp + self.dist_npc_inj + self.dist_npc_pip
            self.dist_npc_el = kpi.npc(0, self.el_cost, 0, 0, [], self.cmp_lifetime, self.discount/100)
            # Net present cost per BG
            self.dist_npc_el_bg = kpi.npc(0, self.el_cost, 0, 0, [], self.cmp_lifetime, self.discount/100) * bg_factor
            self.dist_npc_tech_bg = (self.dist_npc - self.dist_npc_el) * bg_factor
        # For efficiency calculations
        self.el_cons_yr = self.el_yr
        self.fuel_cons_yr = 0
            
    def emissions(self, el_ems, biogas):
        """
        Calculating distribution climate impact.
        
        """
        self.dist_ems_tot = (self.el_yr * el_ems / 1000) # [kgCO2eq/MWh]
        if self.gas_type == 'ch4':
            self.dist_nci = self.dist_ems_tot / (self.gas_yr * 13.9 / 1000) # [kgCO2eq/MWh]
        elif self.gas_type == 'h2':
            self.dist_nci = self.dist_ems_tot / (self.gas_yr * 33.3 / 1000) # [kgCO2eq/MWh]
        self.bcmp_prod = self.dist_ems_tot / (biogas.bg_ch4_yr*13.9/1000) # [kgCO2eq/MWh]
        # Breakdown
        self.nci_dist_el = self.dist_nci # [kgCO2eq/MWh]
        self.nci_dist_fuel = 0
        self.bcmp_el = self.bcmp_prod
        self.bcmp_fuel = 0
        # Lifetime emissions
        self.dist_nci_life = self.dist_nci * self.lifetime / 1000 # [tCO2eq]

        
        
""" END-USE CLASSES """
        
class Trucks():
    """
    Definition...
    
    Comments:
        - Is the payload the same for all vehicles?
        - Martin et al. (two papers) could be really good for this
    
    """  
    diesel_ems = 3.1 # [kgCO2eq/l]
    diesel_lhv = 10 # [kWh/l]
    h2_lhv = 33.3 # [kWh/kgH2]
    ch4_lhv = 13.9 # [kWh/kgCH4]
    
    def __init__(self, time, gas_scen, elec, cac_mode):
        """
        Creating instance of heavy-duty road transport end-use class.
        
        Comments:
            - Should probably calculate compression energy based on incoming pressure and truck use (~300 bar)?
            - Not implemented cost and emissions of RS electricity
            - Is the fossil RS already included in diesel price?
            - Is energy basis a fair comparison for RS? (Martin et al., 2023 use?)

        Parameters
        ----------
        None.

        Returns
        -------
        None.
        """
        # General parameters
        self.gas_scen = gas_scen
        self.cac_mode = cac_mode
        self.elec = elec
        # Basic truck and RS parameters
        self.truck_lifetime = 10 # [years]
        self.truck_distance = 75000 # [km/yr]
        self.rs_lifetime = 20 # [year]
        self.rs_fuel = 43 # [GWh/yr]
        self.discount = 8 # [%]
        if time == 'st':
            # Fuel
            self.diesel_cons = 33 # [l/100km]
            self.diesel_price = 1 # [€/l]
            self.ch4_cons = 400 # [kWh/100km]
            self.h2_cons = 280 # [kWh/100km]
            self.el_cons = 130 # [kWh/100km]
            # Truck
            self.ice_truck_capex = 130000 # [€]
            self.ch4_truck_capex = 310000 # [€]
            self.h2_truck_capex = 360000 # [€]
            self.bev_truck_capex = 350000 # [€]
            self.ice_truck_opex = 2.5 # [%]
            self.ch4_truck_opex = 2.5 # [%]
            self.h2_truck_opex = 1.5 # [%]
            self.bev_truck_opex = 1.5 # [%]
            # Refuelling station
            self.frs_capex = 2000000 # [€]
            self.mrs_capex = 4000000 # [€]
            self.hrs_capex = 6000000 # [€]
            self.chrg_capex = 3000000 # [€]
            self.frs_opex = 1.5 # [%]
            self.mrs_opex = 3 # [%]
            self.hrs_opex = 3 # [%]
            self.chrg_opex = 1.5 # [%]
            self.frs_uf = 1 
            self.mrs_uf = 0.8
            self.hrs_uf = 0.6
            self.chrg_uf = 0.8
            self.frs_el = 0 # [kWh/l]
            self.mrs_el = 2 # [kWh/kgCH4]
            self.hrs_el = 5 # [kWh/kgH2]
            self.chrg_el = 0 # [kWh/kWhel]
        elif time == 'lt':
            # Fuel
            self.diesel_cons = 33 # [l/100km]
            self.diesel_price = 1 # [€/l]
            self.ch4_cons = 300 # [kWh/100km]
            self.h2_cons = 220 # [kWh/100km]
            self.el_cons = 120 # [kWh/100km]
            # Truck
            self.ice_truck_capex = 130000 # [€]
            self.ch4_truck_capex = 300000 # [€]
            self.h2_truck_capex = 150000 # [€]
            self.bev_truck_capex = 180000 # [€]
            self.ice_truck_opex = 2.5 # [%]
            self.ch4_truck_opex = 2.5 # [%]
            self.h2_truck_opex = 1.5 # [%]
            self.bev_truck_opex = 1.5 # [%]
            # Refuelling station
            self.frs_capex = 2000000 # [€]
            self.mrs_capex = 2500000 # [€]
            self.hrs_capex = 3000000 # [€]
            self.chrg_capex = 2000000 # [€]
            self.frs_opex = 1.5 # [%]
            self.mrs_opex = 3 # [%]
            self.hrs_opex = 3 # [%]
            self.chrg_opex = 1.5 # [%]
            self.frs_uf = 1 
            self.mrs_uf = 1
            self.hrs_uf = 1
            self.chrg_uf = 1
            self.frs_el = 0 # [kWh/kgH2]
            self.mrs_el = 2 # [kWh/kgH2]
            self.hrs_el = 4 # [kWh/kgH2]
            self.chrg_el = 0 # [kWh/kWhel]
        
        # Changes based on cac_mode and/or gas infrastructure
        if cac_mode == 'opex': # Set all CAPEX to zero (should trucks still be included?)
            # self.ice_truck_capex = 0 # [€]
            # self.ch4_truck_capex = 0 # [€]
            # self.h2_truck_capex = 0 # [€]
            # self.bev_truck_capex = 0 # [€]
            self.frs_capex = 0 # [€]
            self.mrs_capex = 0 # [€]
            self.hrs_capex = 0 # [€]
            self.chrg_capex = 0 # [€]
        # elif cac_mode == 'capex' and gas_scen == 'ch4': # Assuming fossil and methane infrastructure exists
        #     self.ice_truck_capex = 0 # [€]
        #     self.ch4_truck_capex = 0 # [€]
        #     self.frs_capex = 0 # [€]
        #     self.mrs_capex = 0 # [€]
        # elif cac_mode == 'capex' and gas_scen == 'h2': # Assuming fossil and hydrogen infrastructure exists
        #     self.ice_truck_capex = 0 # [€]
        #     self.h2_truck_capex = 0 # [€]
        #     self.frs_capex = 0 # [€]
        #     self.hrs_capex = 0 # [€]
        
    
    def economics(self, gas_type):
        """
        Calculating end use costs.

        Returns
        -------
        None.

        """
        temp = 0 
        # Define costs for refuelling station
        #   - But how to compare to reference if including usage CAPEX?
        #   - Include recompression? At least electricity is comparable!
        
        
    def carbon_abatement(self, gas_type, alt_lcoe, alt_nci, bg_eff, alt_npc, alt_nci_life, gas_prod, lifetime, ep, p_i, carbon):
        """
        Calculating carbon abatement cost.
        
        Returns
        -------
        cac : float
            Carbon abatement cost [€/tCO2eq]
        
        """
        self.gas_type = gas_type
        self.lifetime = lifetime
        self.ep = ep
        self.p_i = p_i
        self.carbon = carbon
        self.alt_npc = alt_npc
        self.gas_prod = gas_prod
        # Reference (diesel)
        # Refuelling station
        self.frs_opex_cost = self.frs_capex * self.frs_opex / 100 # [€/yr]
        self.frs_el_cost = 0 # [€/yr] (not implemented)
        self.diesel_rs_cost = kpi.lcoe(self.rs_fuel*1000000/self.diesel_lhv*self.frs_uf, self.frs_capex, self.frs_opex_cost+self.frs_el_cost, 0, 0, [], self.rs_lifetime, self.discount/100) # [€/l]
        # Fuel
        self.diesel_cons_yr = self.diesel_cons * self.truck_distance / 100 # [l/yr]
        self.diesel_fuel_cost_yr = self.diesel_cons_yr * (self.diesel_price+self.diesel_rs_cost) # [€/yr]
        self.diesel_fuel_ems = self.diesel_cons_yr * self.diesel_ems # [kgCO2eq/yr]
        self.diesel_nci = self.diesel_fuel_ems / self.truck_distance # [kgCO2eq/km]
        # Total cost of ownership
        self.diesel_truck_opex_cost = self.ice_truck_capex * self.ice_truck_opex / 100 # [€/yr]
        self.ref_cost = kpi.lcoe(self.truck_distance, self.ice_truck_capex, self.diesel_fuel_cost_yr+self.diesel_truck_opex_cost, 0, 0, [], self.truck_lifetime, self.discount/1000) # [€/km]
        # Alternatives
        if gas_type == 'ch4': # Methane
            # Refuelling station
            self.mrs_opex_cost = self.mrs_capex * self.mrs_opex / 100 # [€/yr]
            # Checking if LBG or CBG
            if p_i > 3:
                self.liq_el = 0.8 * gas_prod # [kWh]
            else:
                self.liq_el = 0 # [kWh]
            self.mrs_el_cost = self.liq_el * ep / 1000 # [€/yr]
            self.ch4_rs_cost = kpi.lcoe(self.rs_fuel*1000*self.mrs_uf, self.mrs_capex, self.mrs_opex_cost+self.mrs_el_cost, 0, 0, [], self.rs_lifetime, self.discount/100) # [€/MWhCH4]
            self.ch4_el_cost = kpi.tot_capex(0, self.mrs_el_cost, 0, [], 0, lifetime, self.discount/100) # [€]
            # Fuel
            self.ch4_cons_yr = self.ch4_cons * self.truck_distance / 100 / 1000 # [MWh/yr]
            self.ch4_fuel_cost_yr = self.ch4_cons_yr * (alt_lcoe+self.ch4_rs_cost) # [€/yr]
            self.ch4_fuel_ems = self.ch4_cons_yr * alt_nci # [kgCO2eq/yr]
            self.ch4_nci = self.ch4_fuel_ems / self.truck_distance # [kgCO2eq/km]
            # Total cost of ownership
            self.ch4_truck_opex_cost = self.ch4_truck_capex * self.ch4_truck_opex / 100 # [€/yr]
            self.ch4_cost = kpi.lcoe(self.truck_distance, self.ch4_truck_capex, self.ch4_fuel_cost_yr+self.ch4_truck_opex_cost, 0, 0, [], self.truck_lifetime, self.discount/100) # [€/km]
            # Difference
            self.d_cost = (self.ch4_cost - self.ref_cost) # [€/km]
            self.d_ems = (self.diesel_nci - self.ch4_nci) / 1000 # [tCO2eq/km]
            self.d_cost_mwh = self.d_cost / (self.ch4_cons/100/1000) # [€/MWh]
            self.d_ems_mwh = self.d_ems / (self.ch4_cons/100/1000) # [tCO2eq/MWh]
            self.d_cost_bg = self.d_cost_mwh * bg_eff # [€/MWh biogas]
            self.d_ems_bg = self.d_ems_mwh * bg_eff # [tCO2eq/MWh biogas]
            # Avoided CO2
            self.tot_co2_avoided = self.d_ems_mwh * gas_prod * 13.9 * lifetime / 1000 # [tCO2eq]
            # Levelized cost of transport
            self.lcox = self.ch4_cost # [€/km]
            # Truck cost from biogas perspective
            self.biogas_km = (gas_prod * 13.9) / (self.ch4_cons/100) # [annual km]
            crf = (self.discount/100 * ((1+(self.discount/100))**self.truck_lifetime)) / (((1+(self.discount/100))**self.truck_lifetime)-1) # [€/yr]
            self.annual_cost = (self.ch4_truck_capex * crf) + self.ch4_truck_opex_cost # [€/yr]
            self.km_cost = self.annual_cost / self.truck_distance # [€/km]
            self.truck_cost = kpi.tot_capex(0, self.km_cost*self.biogas_km, 0, [], 0, lifetime, self.discount/100)
            self.use_capex = self.truck_cost
            # Auxiliary costs
            self.tot_el_cost = self.ch4_el_cost
            self.tot_co2_income = 0
            self.tot_co2_cost = 0
            self.tot_cdr_cost = 0
            # Biogas perspective emissions
            self.annual_fuel_emissions = gas_prod * 13.9 * alt_nci / 1000 / 1000 # [tCO2eq/yr]
            self.annual_el_emissions = self.liq_el * self.elec.ems / 1000 / 1000 # [tCO2eq/yr]
            self.annual_cdr_emissions = 0
            self.annual_co2_cap = 0
            self.annual_co2_demand = 0
            self.annual_co2_emissions = self.annual_fuel_emissions + self.annual_el_emissions + self.annual_cdr_emissions # [tCO2eq/yr]
            # Ref costs
            self.ref_annual_cost = (self.ice_truck_capex * crf) + self.diesel_truck_opex_cost # [€/yr]
            self.ref_km_cost = self.ref_annual_cost / self.truck_distance # [€/km]
            self.ref_truck_cost = kpi.tot_capex(0, self.ref_km_cost*self.biogas_km, 0, [], 0, lifetime, self.discount/100)
            self.ref_fuel_cons = self.diesel_cons * self.biogas_km / 100 # [l/yr]
            self.ref_fuel_cost = kpi.tot_capex(0, self.ref_fuel_cons * self.diesel_price, 0, [], 0, lifetime, self.discount/100)
            self.ref_annual_co2_emissions = self.diesel_cons * self.biogas_km * self.diesel_ems / 100 / 1000 # [tCO2eq/yr]
            self.ref_co2_cost = kpi.tot_capex(0, self.ref_annual_co2_emissions * carbon.co2_value, 0, [], 0, lifetime, self.discount/100)
            # For efficiency calculations
            self.el_cons_yr = self.liq_el
            self.service = self.biogas_km
        elif gas_type == 'h2': # Hydrogen
            # Refuelling station
            self.hrs_opex_cost = self.hrs_capex * self.hrs_opex / 100 # [€/yr]
            self.n_gas = gas_prod * (1000 / 2) / 3600 / 8000 # [mol/s]
            self.cmp_el = compression(n_gas=self.n_gas, p_out=450, p_in=p_i, N=4, k=1.4, Z=1, T_in=40, n_is=0.75, n_mot=0.95) # [kW]
            self.cmp_el_yr = self.cmp_el * 8000 # [kWh/yr]
            self.hrs_el_cost = self.cmp_el_yr * ep / 1000 # [€/yr]
            self.h2_rs_cost = kpi.lcoe(self.rs_fuel*1000*self.hrs_uf, self.hrs_capex, self.hrs_opex_cost+self.hrs_el_cost, 0, 0, [], self.rs_lifetime, self.discount/100) # [€/MWhCH4]
            self.h2_el_cost = kpi.tot_capex(0, self.hrs_el_cost, 0, [], 0, lifetime, self.discount/100) # [€]
            # self.ucrf = (self.discount/100*((1+(self.discount/100))**self.rs_lifetime)) / (((1+(self.discount/100))**20)-1)
            # self.h2_rs_cost2 = ((self.hrs_capex*self.ucrf) + self.hrs_opex_cost + self.hrs_el_cost) / (self.rs_fuel*1000*self.hrs_uf)
            # Fuel
            self.h2_cons_yr = self.h2_cons * self.truck_distance / 100 / 1000 # [MWh/yr]
            self.h2_fuel_cost_yr = self.h2_cons_yr * (alt_lcoe+self.h2_rs_cost) # [€/yr]
            self.h2_fuel_ems = self.h2_cons_yr * alt_nci # [kgCO2eq/yr]
            self.h2_nci = self.h2_fuel_ems / self.truck_distance # [kgCO2eq/km]
            self.h2_cons_bg = self.h2_cons_yr / bg_eff # [MWh/yr] How much biogas is consumed per year to reach mileage?
            # self.h2_nci_bg = self.h2_fuel_ems / bg_eff # [kgCO2eq/yr] How much emissions are generated biogas is consumed per year to reach mileage?
            # Total cost of ownership
            self.h2_truck_opex_cost = self.h2_truck_capex * self.h2_truck_opex / 100 # [€/yr]
            self.h2_cost = kpi.lcoe(self.truck_distance, self.h2_truck_capex, self.h2_fuel_cost_yr+self.h2_truck_opex_cost, 0, 0, [], self.truck_lifetime, self.discount/100) # [€/km]
            # self.h2_cost_bg = kpi.lcoe(self.h2_cons_bg, self.h2_truck_capex, self.h2_fuel_cost_yr+self.h2_truck_opex_cost, 0, self.truck_lifetime, self.discount/100) # [€/km]
            # Difference
            self.d_cost = (self.h2_cost - self.ref_cost) # [€/km]
            self.d_ems = (self.diesel_nci - self.h2_nci) / 1000 # [tCO2eq/km]
            self.d_cost_mwh = self.d_cost / (self.h2_cons/100/1000) # [€/MWh]
            self.d_ems_mwh = self.d_ems / (self.h2_cons/100/1000) # [tCO2eq/MWh]
            self.d_cost_bg = self.d_cost_mwh * bg_eff # [€/MWh biogas]
            # self.d_cost_bg = (self.h2_cost_bg - self.ref_cost) # [€/km]            
            self.d_ems_bg = self.d_ems_mwh * bg_eff # [tCO2eq/MWh biogas]
            # Avoided CO2
            self.tot_co2_avoided = self.d_ems_mwh * gas_prod * 33.3 * lifetime / 1000 # [tCO2eq]
            # Levelized cost of transport
            self.lcox = self.h2_cost # [€/km]
            # Truck cost from biogas perspective
            self.biogas_km = (gas_prod * 33.3) / (self.h2_cons/100) # [annual km]
            crf = (self.discount/100 * ((1+(self.discount/100))**self.truck_lifetime)) / (((1+(self.discount/100))**self.truck_lifetime)-1) # [€/yr]
            self.annual_cost = (self.h2_truck_capex * crf) + self.h2_truck_opex_cost # [€/yr]
            self.km_cost = self.annual_cost / self.truck_distance # [€/km]
            self.truck_cost = kpi.tot_capex(0, self.km_cost*self.biogas_km, 0, [], 0, lifetime, self.discount/100)
            self.use_capex = self.truck_cost
            # Auxiliary costs
            self.tot_el_cost = self.h2_el_cost
            self.tot_co2_income = 0
            self.tot_co2_cost = 0
            self.tot_cdr_cost = 0
            # Biogas perspective emissions
            self.annual_fuel_emissions = gas_prod * 33.3 * alt_nci / 1000 / 1000 # [tCO2eq/yr]
            self.annual_el_emissions = self.cmp_el_yr * self.elec.ems / 1000 / 1000 # [tCO2eq/yr]
            self.annual_cdr_emissions = 0
            self.annual_co2_cap = 0
            self.annual_co2_demand = 0
            self.annual_co2_emissions = self.annual_fuel_emissions + self.annual_el_emissions + self.annual_cdr_emissions # [tCO2eq/yr]
            # Ref costs
            self.ref_annual_cost = (self.ice_truck_capex * crf) + self.diesel_truck_opex_cost # [€/yr]
            self.ref_km_cost = self.ref_annual_cost / self.truck_distance # [€/km]
            self.ref_truck_cost = kpi.tot_capex(0, self.ref_km_cost*self.biogas_km, 0, [], 0, lifetime, self.discount/100)
            self.ref_fuel_cons = self.diesel_cons * self.biogas_km / 100 # [l/yr]
            self.ref_fuel_cost = kpi.tot_capex(0, self.ref_fuel_cons * self.diesel_price, 0, [], 0, lifetime, self.discount/100)
            self.ref_annual_co2_emissions = self.diesel_cons * self.biogas_km * self.diesel_ems / 100 / 1000 # [tCO2eq/yr]
            self.ref_co2_cost = kpi.tot_capex(0, self.ref_annual_co2_emissions * carbon.co2_value, 0, [], 0, lifetime, self.discount/100)
            # For efficiency calculations
            self.el_cons_yr = self.cmp_el_yr
            self.service = self.biogas_km
        elif gas_type == 'el': # Electricity (low-carbon alternative)
            # Charging station
            self.chrg_opex_cost = self.chrg_capex * self.chrg_opex / 100 # [€/yr]
            self.chrg_el_cost = 0 # [€/yr]
            self.chrg_cost = kpi.lcoe(self.rs_fuel*1000*self.chrg_uf, self.chrg_capex, self.chrg_opex_cost+self.chrg_el_cost, 0, 0, [], self.rs_lifetime, self.discount/100) # [€/MWh]
            # Fuel
            self.el_cons_yr = self.el_cons * self.truck_distance / 100 / 1000 # [MWh/yr]
            self.el_fuel_cost_yr = self.el_cons_yr * (alt_lcoe+self.chrg_cost) # [€/yr]
            self.el_fuel_ems = self.el_cons_yr * alt_nci # [kgCO2eq/yr]
            self.bev_nci = self.el_fuel_ems / self.truck_distance # [kgCO2eq/km]
            # Total cost of ownership
            self.bev_truck_opex_cost = self.bev_truck_capex * self.bev_truck_opex / 100 # [€/yr]
            self.bev_cost = kpi.lcoe(self.truck_distance, self.bev_truck_capex, self.el_fuel_cost_yr+self.bev_truck_opex_cost, 0, 0, [], self.truck_lifetime, self.discount/100) # [€/km]
            # Difference
            self.d_cost = (self.bev_cost - self.ref_cost) # [€/km]
            self.d_ems = (self.diesel_nci - self.bev_nci) / 1000 # [tCO2eq/km]
            self.d_cost_mwh = self.d_cost / (self.el_cons/100/1000) # [€/MWh]
            self.d_ems_mwh = self.d_ems / (self.el_cons/100/1000) # [tCO2eq/MWh]
            # Avoided CO2
        
        # Carbon abatement cost
        self.cac = self.d_cost / self.d_ems # [€/tCO2eq]
        if gas_type == 'ch4' or gas_type == 'h2':
            self.cac_bg_old = self.cac * self.d_ems_bg # [€/MWh biogas]
            self.cac_bg = self.cac / bg_eff
            # self.cac_bg = self.
            
        # Total avoided emissions
        self.tot_ems_diff = (self.ref_annual_co2_emissions - self.annual_co2_emissions) * lifetime
            
        # Levelized cost of carbon abatement
        if gas_type != 'el':
            # Total end-use costs
            self.use_npc = self.truck_cost + self.tot_el_cost  
            self.tot_npc = alt_npc + self.use_npc
            self.ref_npc = self.ref_truck_cost + self.ref_fuel_cost + self.ref_co2_cost
            # self.lcca = (self.tot_npc - self.ref_npc) / self.tot_co2_avoided # [€/tCO2eq]
            self.lcca = (self.tot_npc - self.ref_npc) / self.tot_ems_diff # [€/tCO2eq]
        
        # Carbon balance
        self.use_cdr = 0
        self.use_buy = 0
        self.ref_ems = self.ref_co2_cost
        
        # For efficiency calculations
        self.el_yr = self.el_cons_yr
        self.service = self.biogas_km
        
        
    # def carbon_abatement_bg(self, gas_type, alt_lcoe, alt_nci, bg_eff):
    #     """
    #     Calculating carbon abatement cost per unit biogas.
        
    #     Returns
    #     -------
    #     cac_bg : float
    #         Carbon abatement cost [€/tCO2eq]
        
    #     """
    #     # How far does 1 MWh biogas reach?
    #     if self.gas_type == 'ch4':
    
    
    def competitiveness(self, alts, bg_factor):
        """
        Comparing pathway performance to reference low-carbon alternatives.
        For heavy-duty vehicles, battery electric vehicles (BEVs) are considered,
        together with electrolytic hydrogen and synthetic methane.
        
        Returns
        -------
        None.
        
        """
        # Saving original pathway data
        if self.gas_type == 'ch4':
            self.pw_cost = self.ch4_cost
            self.pw_nci = self.ch4_nci
        elif self.gas_type == 'h2':
            self.pw_cost = self.h2_cost
            self.pw_nci = self.h2_nci
        self.pw_service = self.service
        self.pw_el = self.el_cons_yr
        self.pw_co2_cap = self.annual_co2_cap
        self.pw_cac = self.cac
        self.pw_cac_bg = self.cac_bg
        self.pw_d_cost = self.d_cost
        self.pw_d_ems = self.d_ems
        self.pw_d_cost_bg = self.d_cost_bg
        self.pw_d_ems_bg = self.d_ems_bg
        self.pw_ref_co2_ems = self.ref_annual_co2_emissions
        self.pw_co2_tot = self.annual_co2_emissions
        self.pw_co2_el = self.annual_el_emissions
        self.pw_co2_cdr = self.annual_cdr_emissions
        self.pw_co2_avoided = self.tot_ems_diff #self.tot_co2_avoided
        self.pw_ext_co2 = 0
        self.pw_co2_cap = 0
        self.pw_use_cdr = self.use_cdr
        self.pw_use_buy = self.use_buy
        self.pw_ref_ems = self.ref_ems
        self.pw_npc = self.tot_npc
        self.pw_npc_breakdown = {'Truck':self.truck_cost, 'Fuel':self.alt_npc, 'El':self.tot_el_cost}
        self.pw_npc_breakdown_bg = {'El':self.tot_el_cost*bg_factor, 'Truck':self.truck_cost*bg_factor, 'CO2 ext':self.tot_co2_cost*bg_factor, 'CDR':self.tot_cdr_cost*bg_factor, 'CO2 inc':self.tot_co2_income*bg_factor, 'Sub':self.ref_npc*bg_factor}
        self.pw_use_capex = self.use_capex
        self.pw_tot_el_cost = self.tot_el_cost
        self.pw_tot_co2_income = self.tot_co2_income
        self.pw_tot_cdr_cost = self.tot_cdr_cost
        self.pw_tot_co2_cost = self.tot_co2_cost
        self.pw_ref_npc = self.ref_npc
        self.pw_ref_npc_breakdown = {'CAPEX':self.ref_truck_cost, 'Fuel':self.ref_fuel_cost, 'El': 0, 'CDR': 0, 'CO2 cost':self.ref_co2_cost}
        self.pw_ref_truck_cost = self.ref_truck_cost
        self.pw_ref_fuel_cost = self.ref_fuel_cost
        self.pw_ref_co2_cost = self.ref_co2_cost
        self.pw_lcca = self.lcca
        self.pw_lcox = self.lcox
        # Battery electric alternative
        self.carbon_abatement('el', self.elec.price_base, self.elec.ems, 1, 1, 1, 1, 1, self.ep, self.p_i, self.carbon)
        self.alt_cost_el = self.bev_cost # [€/km]
        self.alt_nci_el = self.bev_nci # [kgCO2eq/km]
        self.alt_cac_el = self.cac # [€/tCO2eq]
        self.alt_d_cost_el = self.d_cost # [€/km]
        self.alt_d_ems_el = self.d_ems # [tCO2eq/km]
        if self.pw_cac > 0 or self.alt_cac_el > 0:
            self.alt_cac_diff_el = self.pw_cac - self.alt_cac_el # Determine CAC difference
        else:
            self.alt_cac_diff_el = None
        self.alt_cost_diff_el = self.pw_d_cost - self.alt_d_cost_el # [€/km] Determine TCO difference
        self.alt_cost_diff_rel_el = (self.alt_cost_diff_el / self.alt_d_cost_el) * 100 # [%]
        self.alt_ems_diff_el = (self.pw_d_ems - self.alt_d_ems_el) * 1000 # [kgCO2eq/km] Determine emission difference
        if self.alt_ems_diff_el <= 0:
            self.alt_sub_el = 10000
        else:
            self.alt_sub_el = self.alt_cost_diff_el / (self.alt_ems_diff_el/1000) # [€/tCO2eq]
        self.alt_bci_el = 100 * self.pw_cost / self.alt_cost_el # [%]
        self.alt_tot_co2_avoided_el = self.tot_co2_avoided
        # Electrolytic hydrogen
        self.carbon_abatement('h2', alts['elz_h2'].prod_lcoe, alts['elz_h2'].prod_nci, 1, alts['elz_h2'].prod_npc, alts['elz_h2'].prod_nci_life, alts['elz_h2'].gas_yr, self.lifetime, self.ep, self.p_i, self.carbon)
        self.alt_cost_elz = self.h2_cost # [€/km]
        self.alt_nci_elz = self.h2_nci # [kgCO2eq/km]
        self.alt_cac_elz = self.cac # [€/tCO2eq]
        self.alt_d_cost_elz = self.d_cost # [€/km]
        self.alt_d_ems_elz = self.d_ems # [tCO2eq/km]
        if self.pw_cac > 0 or self.alt_cac_elz > 0:
            self.alt_cac_diff_elz = self.pw_cac - self.alt_cac_elz # Determine CAC difference
        else:
            self.alt_cac_diff_elz = None
        self.alt_cost_diff_elz = self.pw_d_cost - self.alt_d_cost_elz # [€/km] Determine TCO difference
        self.alt_cost_diff_rel_elz = (self.alt_cost_diff_elz / self.alt_d_cost_elz) * 100 # [%]
        self.alt_ems_diff_elz = (self.pw_d_ems - self.alt_d_ems_elz) * 1000 # [kgCO2eq/km] Determine emission difference
        if self.alt_ems_diff_elz <= 0:
            self.alt_sub_elz = 10000
        else:
            self.alt_sub_elz = self.alt_cost_diff_elz / (self.alt_ems_diff_elz/1000) # [€/tCO2eq]
        self.alt_bci_elz = 100 * self.pw_cost / self.alt_cost_elz # [%]
        self.alt_tot_co2_avoided_elz = self.tot_co2_avoided
        # Synthetic methane
        self.carbon_abatement('ch4', alts['e-ch4'].prod_lcoe, alts['e-ch4'].prod_nci, 1, alts['e-ch4'].prod_npc, alts['e-ch4'].prod_nci_life, alts['e-ch4'].gas_yr, self.lifetime, self.ep, self.p_i, self.carbon)
        self.alt_cost_meth = self.ch4_cost # [€/km]
        self.alt_nci_meth = self.ch4_nci # [kgCO2eq/km]
        self.alt_cac_meth = self.cac # [€/tCO2eq]
        self.alt_d_cost_meth = self.d_cost # [€/km]
        self.alt_d_ems_meth = self.d_ems # [tCO2eq/km]
        if self.pw_cac > 0 or self.alt_cac_meth > 0:
            self.alt_cac_diff_meth = self.pw_cac - self.alt_cac_meth # Determine CAC difference
        else:
            self.alt_cac_diff_meth = None
        self.alt_cost_diff_meth = self.pw_d_cost - self.alt_d_cost_meth # [€/km] Determine TCO difference
        self.alt_cost_diff_rel_meth = (self.alt_cost_diff_meth / self.alt_d_cost_meth) * 100 # [%]
        self.alt_ems_diff_meth = (self.pw_d_ems - self.alt_d_ems_meth) * 1000 # [kgCO2eq/km] Determine emission difference
        if self.alt_ems_diff_meth <= 0:
            self.alt_sub_meth = 10000
        else:
            self.alt_sub_meth = self.alt_cost_diff_meth / (self.alt_ems_diff_meth/1000) # [€/tCO2eq]
        self.alt_bci_meth = 100 * self.pw_cost / self.alt_cost_meth # [%]
        self.alt_tot_co2_avoided_meth = self.tot_co2_avoided
        # Store all alternatives [electrification, e-H2, e-CH4]
        self.alt_diffs = [self.alt_cost_el, self.alt_cost_elz, self.alt_cost_meth]
        self.bci = [self.alt_bci_el, self.alt_bci_elz, self.alt_bci_meth]
        self.acacs = [self.alt_sub_el, self.alt_sub_elz, self.alt_sub_meth]
        self.cac_diff = [self.alt_cac_diff_el, self.alt_cac_diff_elz, self.alt_cac_diff_meth]
        self.alt_tot_co2_avoided = [self.alt_tot_co2_avoided_el, self.alt_tot_co2_avoided_elz, self.alt_tot_co2_avoided_meth]
        

class Shipping():
    """
    Definition...
    """
    # Class attibutes
    hfo_ems = 330 # [kgCO2/MWh] (check if this makes sense)
    mileage = 150000 # [km/yr]
    lifetime = 25 # [years]
    discount = 3 # [%]
    
    def __init__(self, time, gas_scen, cac_mode):
        """
        Creating instance of short-distance maritime shipping end-use class.
        
        Comments:
            - Implement liquefaction cost based on existing data (perhaps in economics?)

        Parameters
        ----------
        None.

        Returns
        -------
        None.
        
        """
        self.gas_scen = gas_scen
        self.cac_mode = cac_mode
        if time == 'st':
            # HFO
            self.capex_hfo = 28000000 # [€]
            self.opex_hfo = 9 # [%]
            self.hfo_cons = 650 # [kWh/km]
            self.hfo_cost = 65 # [€/MWh]
            # Methane
            self.capex_ch4 = 35000000 # [€]
            self.opex_ch4 = 7 # [%]
            self.ch4_cons = 600 # [kWh/km]
            self.ch4_liq_cost = 50 # [€/MWh]
            self.load_loss_ch4 = 1 # [%]
            # Hydrogen
            self.capex_h2 = 55000000 # [€]
            self.opex_h2 = 4.5 # [%]
            self.h2_cons = 510 # [kWh/km]
            self.h2_liq_cost = 80 # [€/MWh]
            self.load_loss_h2 = 9 # [%]
        elif time == 'lt':
            # HFO
            self.capex_hfo = 28000000 # [€]
            self.opex_hfo = 9 # [%]
            self.hfo_cons = 650 # [kWh/km]
            self.hfo_cost = 65 # [€/MWh]
            # Methane
            self.capex_ch4 = 30000000 # [€]
            self.opex_ch4 = 8 # [%]
            self.ch4_cons = 600 # [kWh/km]
            self.ch4_liq_cost = 30 # [€/MWh]
            self.load_loss_ch4 = 1 # [%]
            # Hydrogen
            self.capex_h2 = 35000000 # [€]
            self.opex_h2 = 7 # [%]
            self.h2_cons = 470 # [kWh/km]
            self.h2_liq_cost = 45 # [€/MWh]
            self.load_loss_h2 = 9 # [%]
            
        # Changes based on cac_mode and/or gas infrastructure
        if cac_mode == 'opex': # Set all CAPEX to zero
            self.capex_hfo = 0 
            self.capex_ch4 = 0
            self.capex_h2 = 0
        
    
    def economics(self, gas_type):
        """
        Calculating end use costs.
        
        Comments:
            - Make more detailed liquefaction costs based on existing data!

        Returns
        -------
        None.

        """
        temp = 0 
            
            
    def carbon_abatement(self, gas_type, alt_lcoe, alt_nci, bg_eff, alt_npc, alt_nci_life, gas_prod, lifetime, ep, p_i, carbon):
        """
        Calculating carbon abatement cost.
            
        Returns
        -------
        cac : float
             Carbon abatement cost [€/tCO2eq]
            
        """
        self.gas_type = gas_type
        self.lifetime = lifetime
        self.ep = ep
        self.p_i = p_i
        self.carbon = carbon
        # Reference (HFO in short term, what long?)
        # Cost per km
        self.opex_cost = self.capex_hfo * self.opex_hfo / 100 # [€/yr]
        self.fuel_cost = self.mileage  * self.hfo_cons * self.hfo_cost / 1000 # [€/yr]
        self.ref_cost = kpi.lcoe(self.mileage, self.capex_hfo, self.opex_cost+self.fuel_cost, 0, 0, [], self.lifetime, self.discount/100) # [€/km]
        # Emissions
        self.ref_fuel_ems = self.mileage  * self.hfo_cons * self.hfo_ems / 1000 # [tCO2eq/yr]
        self.ref_nci = self.ref_fuel_ems / self.mileage # [tCO2eq/km]
        if gas_type == 'ch4': # Methane
            # Cost per km
            self.opex_cost = self.capex_ch4 * self.opex_ch4 / 100 # [€/yr]
            self.fuel_cost = self.mileage  * self.ch4_cons * (alt_lcoe+self.ch4_liq_cost) / 1000 / (1-(self.load_loss_ch4/100)) # [€/yr]
            self.ch4_cost = kpi.lcoe(self.mileage, self.capex_ch4, self.opex_cost+self.fuel_cost, 0, 0, [], self.lifetime, self.discount/100) # [€/km]
            # Emissions
            self.ch4_fuel_ems = self.mileage  * self.ch4_cons * alt_nci / 1000 / (1-(self.load_loss_ch4/100)) # [tCO2eq/yr]
            self.ch4_nci = self.ch4_fuel_ems / self.mileage # [tCO2eq/km]
            # Difference
            self.d_cost = (self.ch4_cost - self.ref_cost) # [€/km]
            self.d_ems = (self.ref_nci - self.ch4_nci) / 1000 # [tCO2eq/km]
            self.d_cost_mwh = self.d_cost / (self.ch4_cons/1000) # [€/MWh]
            self.d_ems_mwh = self.d_ems / (self.ch4_cons/1000) # [tCO2eq/MWh]
            self.d_cost_bg = self.d_cost_mwh * bg_eff # [€/MWh biogas]
            self.d_ems_bg = self.d_ems_mwh * bg_eff # [tCO2eq/MWh biogas]
            # Avoided CO2
            self.tot_co2_avoided = self.d_ems_mwh * gas_prod * 13.9 * lifetime / 1000 # [tCO2eq]
            # Levelized cost of transport
            self.lcox = self.ch4_cost # [€/km]
        elif gas_type == 'h2':
            # Cost per km
            self.opex_cost = self.capex_h2 * self.opex_h2 / 100 # [€/yr]
            self.fuel_cost = self.mileage  * self.h2_cons * (alt_lcoe+self.h2_liq_cost) / 1000 / (1-(self.load_loss_h2/100)) # [€/yr]
            self.h2_cost = kpi.lcoe(self.mileage, self.capex_h2, self.opex_cost+self.fuel_cost, 0, 0, [], self.lifetime, self.discount/100) # [€/km]
            # Emissions
            self.h2_fuel_ems = self.mileage  * self.h2_cons * alt_nci / 1000 / (1-(self.load_loss_h2/100)) # [tCO2eq/yr]
            self.h2_nci = self.h2_fuel_ems / self.mileage # [tCO2eq/km]
            # Difference
            self.d_cost = (self.h2_cost - self.ref_cost) # [€/km]
            self.d_ems = (self.ref_nci - self.h2_nci) / 1000 # [tCO2eq/km]
            self.d_cost_mwh = self.d_cost / (self.h2_cons/1000) # [€/MWh]
            self.d_ems_mwh = self.d_ems / (self.h2_cons/1000) # [tCO2eq/MWh]
            self.d_cost_bg = self.d_cost_mwh * bg_eff # [€/MWh biogas]
            self.d_ems_bg = self.d_ems_mwh * bg_eff # [tCO2eq/MWh biogas]
            # Avoided CO2
            self.tot_co2_avoided = self.d_ems_mwh * gas_prod * 33.3 * lifetime / 1000 # [tCO2eq]
            # Levelized cost of transport
            self.lcox = self.h2_cost # [€/km]
        
        # Carbon abatement cost
        self.cac = self.d_cost / self.d_ems # [€/tCO2eq]
        self.cac_bg = self.cac * self.d_ems_bg # [€/MWh biogas]
        
        # Levelized cost of carbon abatement
        self.lcca = alt_npc / self.tot_co2_avoided # [€/tCO2]
        
        # For efficiency calculations
        self.el_yr = 0 # Add this later on
        
    
    def competitiveness(self, alts):
        """
        Calculating abatement cost difference compared to reference low-carbon alternative.
        
        Returns
        -------
        cac_diff : float
            Carbon abatement cost difference [€/tCO2eq]
        
        """
        # Saving original pathway data
        if self.gas_type == 'ch4':
            self.pw_cost = self.ch4_cost
            self.pw_nci = self.ch4_nci
        elif self.gas_type == 'h2':
            self.pw_cost = self.h2_cost
            self.pw_nci = self.h2_nci
        self.pw_cac = self.cac
        self.pw_cac_bg = self.cac_bg
        self.pw_d_cost = self.d_cost
        self.pw_d_ems = self.d_ems
        self.pw_d_cost_bg = self.d_cost_bg
        self.pw_d_ems_bg = self.d_ems_bg
        self.pw_co2_avoided = self.tot_co2_avoided
        self.pw_lcca = self.lcca
        self.pw_lcox = self.lcox
        # Battery electric alternative (is this an option?)
        # self.carbon_abatement('el', self.elec.price_base, self.elec.ems, 1)
        # self.alt_cost_el = self.bev_cost # [€/km]
        # self.alt_nci_el = self.bev_nci # [kgCO2eq/km]
        self.alt_cac_el = None # [€/tCO2eq]
        self.alt_tot_co2_avoided_el = None
        # self.alt_d_cost_el = self.d_cost # [€/km]
        # self.alt_d_ems_el = self.d_ems # [tCO2eq/km]
        # self.alt_cac_diff_el = self.pw_cac - self.alt_cac_el # Determine CAC difference (THIS DOESN'T MAKE SENSE WHEN CAC IS NEGATIVE!!!)
        # self.alt_cost_diff_el = self.pw_d_cost - self.alt_d_cost_el # [€/km] Determine TCO difference
        # self.alt_cost_diff_rel_el = (self.alt_cost_diff_el / self.alt_d_cost_el) * 100 # [%]
        # self.alt_ems_diff_el = (self.pw_d_ems - self.alt_d_ems_el) * 1000 # [kgCO2eq/km] Determine emission difference
        # if self.alt_ems_diff_el <= 0:
        #     self.alt_sub_el = 10000
        # else:
        #     self.alt_sub_el = self.alt_cost_diff_el / (self.alt_ems_diff_el/1000) # [€/tCO2eq]
        # self.alt_bci_el = 100 * self.pw_cost / self.alt_cost_el # [%]
        # Electrolytic hydrogen
        self.carbon_abatement('h2', alts['elz_h2'].prod_lcoe, alts['elz_h2'].prod_nci, 1, alts['elz_h2'].prod_npc, alts['elz_h2'].prod_nci_life, alts['elz_h2'].gas_yr, self.lifetime, self.ep, self.p_i, self.carbon)
        self.alt_cost_elz = self.h2_cost # [€/km]
        self.alt_nci_elz = self.h2_nci # [kgCO2eq/km]
        self.alt_cac_elz = self.cac # [€/tCO2eq]
        self.alt_d_cost_elz = self.d_cost # [€/km]
        self.alt_d_ems_elz = self.d_ems # [tCO2eq/km]
        if self.pw_cac > 0 or self.alt_cac_elz > 0:
            self.alt_cac_diff_elz = self.pw_cac - self.alt_cac_elz # Determine CAC difference
        else:
            self.alt_cac_diff_elz = None
        self.alt_cost_diff_elz = self.pw_d_cost - self.alt_d_cost_elz # [€/km] Determine TCO difference
        self.alt_cost_diff_rel_elz = (self.alt_cost_diff_elz / self.alt_d_cost_elz) * 100 # [%]
        self.alt_ems_diff_elz = (self.pw_d_ems - self.alt_d_ems_elz) * 1000 # [kgCO2eq/km] Determine emission difference
        if self.alt_ems_diff_elz <= 0:
            self.alt_sub_elz = 10000
        else:
            self.alt_sub_elz = self.alt_cost_diff_elz / (self.alt_ems_diff_elz/1000) # [€/tCO2eq]
        self.alt_bci_elz = 100 * self.pw_cost / self.alt_cost_elz # [%]
        self.alt_tot_co2_avoided_elz = self.tot_co2_avoided
        # Synthetic methane
        self.carbon_abatement('ch4', alts['e-ch4'].prod_lcoe, alts['e-ch4'].prod_nci, 1, alts['e-ch4'].prod_npc, alts['e-ch4'].prod_nci_life, alts['e-ch4'].gas_yr, self.lifetime, self.ep, self.p_i, self.carbon)
        self.alt_cost_meth = self.ch4_cost # [€/km]
        self.alt_nci_meth = self.ch4_nci # [kgCO2eq/km]
        self.alt_cac_meth = self.cac # [€/tCO2eq]
        self.alt_d_cost_meth = self.d_cost # [€/km]
        self.alt_d_ems_meth = self.d_ems # [tCO2eq/km]
        if self.pw_cac > 0 or self.alt_cac_meth > 0:
            self.alt_cac_diff_meth = self.pw_cac - self.alt_cac_meth # Determine CAC difference
        else:
            self.alt_cac_diff_meth = None
        self.alt_cost_diff_meth = self.pw_d_cost - self.alt_d_cost_meth # [€/km] Determine TCO difference
        self.alt_cost_diff_rel_meth = (self.alt_cost_diff_meth / self.alt_d_cost_meth) * 100 # [%]
        self.alt_ems_diff_meth = (self.pw_d_ems - self.alt_d_ems_meth) * 1000 # [kgCO2eq/km] Determine emission difference
        if self.alt_ems_diff_meth <= 0:
            self.alt_sub_meth = 10000
        else:
            self.alt_sub_meth = self.alt_cost_diff_meth / (self.alt_ems_diff_meth/1000) # [€/tCO2eq]
        self.alt_bci_meth = 100 * self.pw_cost / self.alt_cost_meth # [%]
        self.alt_tot_co2_avoided_meth = self.tot_co2_avoided
        # Store all alternatives [electrification, e-H2, e-CH4]
        self.alt_diffs = [None, self.alt_cost_elz, self.alt_cost_meth]
        self.bci = [None, self.alt_bci_elz, self.alt_bci_meth]
        self.acacs = [None, self.alt_sub_elz, self.alt_sub_meth]
        self.cac_diff = [None, self.alt_cac_diff_elz, self.alt_cac_diff_meth]
        self.alt_tot_co2_avoided = [None, self.alt_tot_co2_avoided_elz, self.alt_tot_co2_avoided_meth]
        
        
class Steel():
    """
    Definition...
    
    Comments:
        - Currently based on values from Rosner et al., 2023, but these should be adapted to SE and future conditions!
            - E.g. by adapting electricity, carbon, and pelletizing emissions (maybe not, since it would not change the emission difference?)
            - Should heating be included, as industrial heating is a separate category?
        - What is the reference case? A new BF-BOF plant, or simply refurbishing of existing plants?
        - For OPEX version, should consider coke input (vs. methane) vs. hydrogen + biocarbon?
    """
    # Reference case
    ref_cost = 600 # [€/tSteel] WHAT IS THE COST OF REPLACING NEW MILLS? NOT THE SAME AS CONSTRUCTING THEM?
    ref_ems = 1700 # [kgCO2/tSteel] Bhasker et al., 2020
    # Methane case
    cost_no_ch4 = 480 # [€/tSteel]
    ems_no_ch4 = 721 # [kgCO2/tSteel]
    ch4_cons = 215.4 # [kgCH4/tSteel]
    # Hydrogen case
    cost_no_h2 = 460 # [€/tSteel]
    ems_no_h2 = 644 # [kgCO2/tSteel]
    h2_cons = 76.0 # [kgH2/tSteel]
    # CCS
    cc_rate = 0.9 # Fraction of CO2 emissions captured
    
    # Changes based on cac_mode and/or gas infrastructure (Not implemented)
    # if cac_mode == 'opex':
        
    
    def __init__(self, gas_scen, cac_mode, use_ccs):
        """
        Creating instance of steel production end-use class.

        Parameters
        ----------
        None.

        Returns
        -------
        None.
        """
        self.use_ccs = use_ccs
        
    def economics(self, gas_type):
        """
        Calculating end use costs.

        Returns
        -------
        None.
        """
        temp = 0 
        
    def carbon_abatement(self, gas_type, alt_lcoe, alt_nci, bg_eff, alt_npc, alt_nci_life, gas_prod, lifetime, ep, p_i, carbon):
        """
        Calculating carbon abatement cost.
        
        Returns
        -------
        cac : float
            Carbon abatement cost [€/tCO2eq]
        
        """
        self.gas_type = gas_type
        self.lifetime = lifetime
        self.ep = ep
        self.p_i = p_i
        self.carbon = carbon
        if gas_type == "ch4":
            self.ch4_fuel_cost = self.ch4_cons * 13.9 * alt_lcoe / 1000 # [€/tSteel]
            self.ch4_fuel_nci = self.ch4_cons * 13.9 * alt_nci / 1000 # [kgCO2eq/tSteel]
            self.ch4_cost = (self.ch4_fuel_cost + self.cost_no_ch4) / (self.ch4_cons*13.9/1000) # [€/MWh]
            self.ch4_nci = (self.ch4_fuel_nci + self.ems_no_ch4) / (self.ch4_cons*13.9*1000/1000) # [tCO2eq/MWh]
            if self.use_ccs == 'yes' or self.use_ccs == 'Yes':
                self.co2_cap = (self.ch4_cons / 16) * 44 * self.cc_rate / (self.ch4_cons*13.9*1000/1000) # [tCO2eq/MWh]
            else:
                self.co2_cap = 0
            self.d_cost = (self.ch4_cost - self.ref_cost) / (self.ch4_cons*13.9/1000) # [€/MWh]
            self.d_ems = (self.ref_ems - self.ch4_nci - self.co2_cap) / (self.ch4_cons*13.9*1000/1000) # [kgCO2eq/MWh]
            self.d_cost_mwh = self.d_cost # [€/MWh]
            self.d_ems_mwh = self.d_ems # [kgCO2eq/MWh]
            self.d_cost_bg = self.d_cost_mwh * bg_eff # [€/MWh biogas]
            self.d_ems_bg = self.d_ems_mwh * bg_eff # [tCO2eq/MWh biogas]
            self.tot_co2_avoided = self.d_ems_mwh * gas_prod * 13.9 * lifetime / 1000 # [tCO2eq]
            # Levelized cost of steel
            self.lcox = self.ch4_cost # [€/tSteel]
        elif gas_type == "h2":
            self.h2_fuel_cost = self.h2_cons * 33.3 * alt_lcoe / 1000 # [€/tSteel]
            self.h2_fuel_nci = self.h2_cons* 33.3 * alt_nci / 1000 # [kgCO2eq/tSteel]
            self.h2_cost = self.h2_fuel_cost + self.cost_no_h2 # [€/tSteel]
            self.h2_nci = self.h2_fuel_nci + self.ems_no_h2# [kgCO2eq/tSteel]
            self.d_cost = (self.h2_cost - self.ref_cost) / (self.h2_cons*33.3/1000) # [€/MWh]
            self.d_ems = (self.ref_ems - self.h2_nci) / (self.h2_cons*33.3*1000/1000) # [kgCO2eq/MWh]
            self.d_cost_mwh = self.d_cost # [€/MWh]
            self.d_ems_mwh = self.d_ems # [kgCO2eq/MWh]
            self.d_cost_bg = self.d_cost_mwh * bg_eff # [€/MWh biogas]
            self.d_ems_bg = self.d_ems_mwh * bg_eff # [tCO2eq/MWh biogas]
            self.tot_co2_avoided = self.d_ems_mwh * gas_prod * 13.9 * lifetime / 1000 # [tCO2eq]
            # Levelized cost of steel
            self.lcox = self.h2_cost # [€/tSteel]
        
        # Carbon abatement cost
        self.cac = self.d_cost / self.d_ems # [€/tCO2eq]
        self.cac_bg = self.cac * self.d_ems_bg # [€/MWh biogas]
        
        # Levelized cost of carbon abatement
        self.lcca = alt_npc / self.tot_co2_avoided
        
        # For efficiency calculations
        self.el_yr = 0 # Add this later on
        
    
    def competitiveness(self, alts):
        """
        Calculating abatement cost difference compared to reference low-carbon alternative.
        
        Returns
        -------
        cac_diff : float
            Carbon abatement cost difference [€/tCO2eq]
        
        """
        # Saving original pathway data
        if self.gas_type == 'ch4':
            self.pw_cost = self.ch4_cost
            self.pw_nci = self.ch4_nci
        elif self.gas_type == 'h2':
            self.pw_cost = self.h2_cost
            self.pw_nci = self.h2_nci
        self.pw_cac = self.cac
        self.pw_cac_bg = self.cac_bg
        self.pw_d_cost = self.d_cost
        self.pw_d_ems = self.d_ems
        self.pw_d_cost_bg = self.d_cost_bg
        self.pw_d_ems_bg = self.d_ems_bg
        self.pw_co2_avoided = self.tot_co2_avoided
        self.pw_lcca = self.lcca
        self.pw_lcox = self.lcox
        # Direct electrification alternative (not an option)
        # self.carbon_abatement('el', self.elec.price_base, self.elec.ems, 1)
        # self.alt_cost_el = self.bev_cost # [€/km]
        # self.alt_nci_el = self.bev_nci # [kgCO2eq/km]
        self.alt_cac_el = None # [€/tCO2eq]
        self.alt_tot_co2_avoided_el = None
        # self.alt_d_cost_el = self.d_cost # [€/km]
        # self.alt_d_ems_el = self.d_ems # [tCO2eq/km]
        # self.alt_cac_diff_el = self.pw_cac - self.alt_cac_el # Determine CAC difference (THIS DOESN'T MAKE SENSE WHEN CAC IS NEGATIVE!!!)
        # self.alt_cost_diff_el = self.pw_d_cost - self.alt_d_cost_el # [€/km] Determine TCO difference
        # self.alt_cost_diff_rel_el = (self.alt_cost_diff_el / self.alt_d_cost_el) * 100 # [%]
        # self.alt_ems_diff_el = (self.pw_d_ems - self.alt_d_ems_el) * 1000 # [kgCO2eq/km] Determine emission difference
        # if self.alt_ems_diff_el <= 0:
        #     self.alt_sub_el = 10000
        # else:
        #     self.alt_sub_el = self.alt_cost_diff_el / (self.alt_ems_diff_el/1000) # [€/tCO2eq]
        # self.alt_bci_el = 100 * self.pw_cost / self.alt_cost_el # [%]
        # Electrolytic hydrogen
        self.carbon_abatement('h2', alts['elz_h2'].prod_lcoe, alts['elz_h2'].prod_nci, 1, alts['elz_h2'].prod_npc, alts['elz_h2'].prod_nci_life, alts['elz_h2'].gas_yr, self.lifetime, self.ep, self.p_i, self.carbon)
        self.alt_cost_elz = self.h2_cost # [€/km]
        self.alt_nci_elz = self.h2_nci # [kgCO2eq/km]
        self.alt_cac_elz = self.cac # [€/tCO2eq]
        self.alt_d_cost_elz = self.d_cost # [€/km]
        self.alt_d_ems_elz = self.d_ems # [tCO2eq/km]
        if self.pw_cac > 0 or self.alt_cac_elz > 0:
            self.alt_cac_diff_elz = self.pw_cac - self.alt_cac_elz # Determine CAC difference
        else:
            self.alt_cac_diff_elz = None
        self.alt_cost_diff_elz = self.pw_d_cost - self.alt_d_cost_elz # [€/km] Determine TCO difference
        self.alt_cost_diff_rel_elz = (self.alt_cost_diff_elz / self.alt_d_cost_elz) * 100 # [%]
        self.alt_ems_diff_elz = (self.pw_d_ems - self.alt_d_ems_elz) * 1000 # [kgCO2eq/km] Determine emission difference
        if self.alt_ems_diff_elz <= 0:
            self.alt_sub_elz = 10000
        else:
            self.alt_sub_elz = self.alt_cost_diff_elz / (self.alt_ems_diff_elz/1000) # [€/tCO2eq]
        self.alt_bci_elz = 100 * self.pw_cost / self.alt_cost_elz # [%]
        self.alt_tot_co2_avoided_elz = self.tot_co2_avoided
        # Synthetic methane
        self.carbon_abatement('ch4', alts['e-ch4'].prod_lcoe, alts['e-ch4'].prod_nci, 1, alts['e-ch4'].prod_npc, alts['e-ch4'].prod_nci_life, alts['e-ch4'].gas_yr, self.lifetime, self.ep, self.p_i, self.carbon)
        self.alt_cost_meth = self.ch4_cost # [€/km]
        self.alt_nci_meth = self.ch4_nci # [kgCO2eq/km]
        self.alt_cac_meth = self.cac # [€/tCO2eq]
        self.alt_d_cost_meth = self.d_cost # [€/km]
        self.alt_d_ems_meth = self.d_ems # [tCO2eq/km]
        if self.pw_cac > 0 or self.alt_cac_meth > 0:
            self.alt_cac_diff_meth = self.pw_cac - self.alt_cac_meth # Determine CAC difference
        else:
            self.alt_cac_diff_meth = None
        self.alt_cost_diff_meth = self.pw_d_cost - self.alt_d_cost_meth # [€/km] Determine TCO difference
        self.alt_cost_diff_rel_meth = (self.alt_cost_diff_meth / self.alt_d_cost_meth) * 100 # [%]
        self.alt_ems_diff_meth = (self.pw_d_ems - self.alt_d_ems_meth) * 1000 # [kgCO2eq/km] Determine emission difference
        if self.alt_ems_diff_meth <= 0:
            self.alt_sub_meth = 10000
        else:
            self.alt_sub_meth = self.alt_cost_diff_meth / (self.alt_ems_diff_meth/1000) # [€/tCO2eq]
        self.alt_bci_meth = 100 * self.pw_cost / self.alt_cost_meth # [%]
        self.alt_tot_co2_avoided_meth = self.tot_co2_avoided
        # Store all alternatives [electrification, e-H2, e-CH4]
        self.alt_diffs = [None, self.alt_cost_elz, self.alt_cost_meth]
        self.bci = [None, self.alt_bci_elz, self.alt_bci_meth]
        self.acacs = [None, self.alt_sub_elz, self.alt_sub_meth]
        self.cac_diff = [None, self.alt_cac_diff_elz, self.alt_cac_diff_meth]
        self.alt_tot_co2_avoided = [None, self.alt_tot_co2_avoided_elz, self.alt_tot_co2_avoided_meth]


class Ammonia():
    """
    Definition...
    """
    # Attibutes
    lifetime = 25 # [years]
    discount = 8 # [%]
    ng_cost = 50 # [€/MWh]
    ng_ems = 205 # [kgCO2/MWh]
    
    def __init__(self, time, elec, gas_scen, cac_mode, use_ccs):
        """
        Creating instance of ammonia production end-use class.

        Parameters
        ----------
        None.

        Returns
        -------
        None.
        
        """
        self.nh3_cap = 100000 # [tNH3/yr]
        self.el_price = elec.price_base # [€/MWh]
        self.el_ems = elec.ems # [kgCO2eq/MWh]
        self.use_ccs = use_ccs
        if time == 'st':
            # Methane
            self.capex_ch4 = 1400 # [€/(tNH3/yr)]
            self.opex_fix_ch4 = 2.5 # [%]
            if self.use_ccs == 'yes' or self.use_ccs == 'Yes':
                self.el_cons_ch4 = 320 # [kWh/tMeOH]
                self.cc_rate = 0.9 # Fraction of CO2 emissions captured (90 % according to Mersch et al., 2024; IEA assuming 95 %)
            else:
                self.el_cons_ch4 = 83 # [kWh/tMeOH]
                self.cc_rate = 0 # Fraction of CO2 emissions captured (90 % according to Mersch et al., 2024; IEA assuming 95 %)
            self.ch4_cons = 8.9 # [MWh/tNH3]
            # Hydrogen
            self.capex_h2 = 750 # [€/(tNH3/yr)]
            self.opex_fix_h2 = 3 # [%]
            self.el_cons_h2 = 610 # [kWh/tNH3]
            self.h2_cons = 5.9 # [MWh/tNH3]
        elif time == 'lt':
            # Methane
            self.capex_ch4 = 1400 # [€/(tNH3/yr)]
            self.opex_fix_ch4 = 2.5 # [%]
            if self.use_ccs == 'yes' or self.use_ccs == 'Yes':
                self.el_cons_ch4 = 320 # [kWh/tMeOH]
                self.cc_rate = 0.9 # Fraction of CO2 emissions captured (90 % according to Mersch et al., 2024; IEA assuming 95 %)
            else:
                self.el_cons_ch4 = 83 # [kWh/tMeOH]
                self.cc_rate = 0 # Fraction of CO2 emissions captured (90 % according to Mersch et al., 2024; IEA assuming 95 %)
            self.ch4_cons = 8.9 # [MWh/tNH3]
            # Hydrogen
            self.capex_h2 = 750 # [€/(tNH3/yr)]
            self.opex_fix_h2 = 3 # [%]
            self.el_cons_h2 = 610 # [kWh/tNH3]
            self.h2_cons = 5.9 # [MWh/tNH3]
            
        # Changes based on cac_mode and/or gas infrastructure
        if cac_mode == 'opex':
            self.capex_ch4 = 0 # [€/(tNH3/yr)]
            self.capex_h2 = 0 # [€/(tNH3/yr)]
        
    def economics(self, gas_type):
        """
        Calculating end use costs.

        Returns
        -------
        None.
        """
        temp = 0 
        
    def carbon_abatement(self, gas_type, alt_lcoe, alt_nci, bg_eff, alt_npc, alt_nci_life, gas_prod, lifetime, ep, p_i, carbon):
        """
        Calculating carbon abatement cost.
        
        Returns
        -------
        cac : float
            Carbon abatement cost [€/tCO2eq]
        
        """
        self.gas_type = gas_type
        self.lifetime = lifetime
        self.ep = ep
        self.p_i = p_i
        self.carbon = carbon
        self.alt_npc = alt_npc
        # Reference system (methane-based)
        # Cost
        self.capex_cost = self.capex_ch4 * self.nh3_cap # [€]
        self.opex_cost = self.capex_cost * self.opex_fix_ch4 / 100 # [€/yr]
        self.el_cost = self.el_cons_ch4 * self.nh3_cap * self.el_price / 1000 # [€/yr]
        self.fuel_cost = self.ch4_cons * self.nh3_cap * self.ng_cost # [€/yr]
        self.ref_cost = kpi.lcoe(self.nh3_cap, self.capex_cost, self.opex_cost+self.el_cost+self.fuel_cost, 0, 0, [], self.lifetime, self.discount/100) # [€/tNH3]
        # Emissions
        self.el_emissions = self.el_cons_ch4 * self.nh3_cap * self.el_ems / 1000000 # [tCO2/yr]
        self.fuel_emissions = self.ch4_cons * self.nh3_cap * self.ng_ems / 1000 # [tCO2/yr]
        if self.use_ccs == 'yes' or self.use_ccs == 'Yes':
            self.ref_emissions = (self.el_emissions + (self.fuel_emissions*(1-self.cc_rate))) / self.nh3_cap # [tCO2/yr]
        else:
            self.ref_emissions = (self.el_emissions + self.fuel_emissions) / self.nh3_cap # [tCO2/yr]
        if gas_type == 'ch4':
            # Cost
            self.capex_cost = self.capex_ch4 * self.nh3_cap # [€]
            self.opex_cost = self.capex_cost * self.opex_fix_ch4 / 100 # [€/yr]
            self.el_cost = self.el_cons_ch4 * self.nh3_cap * self.el_price / 1000 # [€/yr]
            self.fuel_cost = self.ch4_cons * self.nh3_cap * alt_lcoe # [€/yr]
            self.ch4_cost = kpi.lcoe(self.nh3_cap, self.capex_cost, self.opex_cost+self.el_cost+self.fuel_cost, 0, 0, [], self.lifetime, self.discount/100) # [€/tNH3]
            # Emissions
            self.el_emissions = self.el_cons_ch4 * self.nh3_cap * self.el_ems / 1000000 # [tCO2/yr]
            self.bio_emissions = self.ng_ems * self.ch4_cons * self.nh3_cap / 1000 # [tCO2/yr]
            if self.use_ccs == 'yes' or self.use_ccs == 'Yes':
                self.co2_cap = self.bio_emissions * self.cc_rate # [tCO2/yr]
            else:
                self.co2_cap = 0
            self.fuel_emissions = self.ch4_cons * self.nh3_cap * alt_nci / 1000 # [tCO2/yr]
            self.ch4_nci = (self.el_emissions + self.fuel_emissions - self.co2_cap) / self.nh3_cap # [tCO2/yr]
            # Difference
            self.d_cost = (self.ch4_cost - self.ref_cost) # [€/tNH3]
            self.d_ems = (self.ref_emissions - self.ch4_nci) # [tCO2eq/tNH3]
            self.d_cost_mwh = self.d_cost / self.ch4_cons # [€/MWh]
            self.d_ems_mwh = self.d_ems / self.ch4_cons # [tCO2eq/MWh]
            self.d_cost_bg = self.d_cost_mwh * bg_eff # [€/MWh biogas]
            self.d_ems_bg = self.d_ems_mwh * bg_eff # [tCO2eq/MWh biogas]
            # Avoided CO2
            self.tot_co2_avoided = self.d_ems_mwh * gas_prod * 13.9 * lifetime / 1000 # [tCO2eq]
            # Levelized cost of ammonia
            self.lcox = self.ch4_cost # [€/tNH3]
            # Biogas perspective costs
            self.annual_nh3 = gas_prod * 13.9 / self.ch4_cons / 1000 # [tNH3/yr]
            self.annual_el_cons = self.el_cons_h2 * self.annual_nh3 # [kWh/yr]
            self.annual_el_cost = self.el_cons_ch4 * self.annual_nh3 * self.el_price / 1000 # [€/yr]
            self.annual_co2_cap = self.ch4_cons * self.annual_nh3 * self.ng_ems * self.cc_rate / 1000 # [tCO2/yr]
            self.annual_co2_stored = self.annual_co2_cap * (1-carbon.co2_chain_leakage) # [tCO2/yr]
            self.annual_co2_income = self.annual_co2_cap * carbon.co2_value * (1-carbon.co2_chain_leakage)
            self.annual_cdr_cost = self.annual_co2_cap * carbon.co2_cdr_cost_use
            self.annual_co2_demand = 0
            self.tot_el_cost = kpi.tot_capex(0, self.annual_el_cost, 0, [], 0, lifetime, self.discount/100)
            self.tot_co2_income = kpi.tot_capex(0, self.annual_co2_income, 0, [], 0, lifetime, self.discount/100)
            self.tot_cdr_cost = kpi.tot_capex(0, self.annual_cdr_cost, 0, [], 0, lifetime, self.discount/100)
            self.tot_co2_cost = 0
            # Biogas perspective emissions
            self.annual_fuel_emissions = (gas_prod * 13.9 * alt_nci / 1000 / 1000) - self.annual_co2_cap # [tCO2eq/yr]
            self.annual_el_emissions = self.annual_el_cons * self.el_ems / 1000 / 1000 # [tCO2eq/yr]
            self.annual_cdr_emissions = self.annual_co2_cap * carbon.co2_ems_use # [tCO2eq/yr]
            self.annual_co2_emissions = self.annual_fuel_emissions + self.annual_el_emissions + self.annual_cdr_emissions # [tCO2eq/yr]
            # Annual reference cost
            self.ref_annual_el_cost = self.el_cons_ch4 * self.annual_nh3 * self.el_price / 1000 # [€/yr]
            self.ref_tot_el_cost = kpi.tot_capex(0, self.ref_annual_el_cost, 0, [], 0, lifetime, self.discount/100)
            self.ref_annual_ch4_cost = self.ch4_cons * self.annual_nh3 * self.ng_cost
            self.ref_tot_ch4_cost = kpi.tot_capex(0, self.ref_annual_ch4_cost, 0, [], 0, lifetime, self.discount/100)
            self.ref_annual_co2_emissions = self.ch4_cons * self.annual_nh3 * self.ng_ems * (1-self.cc_rate+carbon.co2_chain_leakage) / 1000 # [tCO2/yr]
            self.ref_annual_co2_cap = self.ch4_cons * self.annual_nh3 * self.ng_ems * (self.cc_rate) / 1000 # [tCO2/yr]
            self.ref_annual_co2_cost = self.ref_annual_co2_emissions * carbon.co2_value
            self.ref_annual_cdr_cost = self.ref_annual_co2_cap * carbon.co2_cdr_cost_use
            self.ref_tot_co2_cost = kpi.tot_capex(0, self.ref_annual_co2_cost, 0, [], 0, lifetime, self.discount/100)
            self.ref_tot_cdr_cost = kpi.tot_capex(0, self.ref_annual_cdr_cost, 0, [], 0, lifetime, self.discount/100)
            self.ref_annual_cdr_emissions = self.ref_annual_co2_cap * carbon.co2_ems_use
            self.ref_annual_co2_emissions = self.ref_annual_co2_emissions + self.ref_annual_cdr_emissions
            self.use_capex = 0
            self.service = self.annual_nh3
            self.el_cons_yr = self.annual_el_cons
        if gas_type == 'h2':
            # Cost
            self.capex_cost = self.capex_h2 * self.nh3_cap # [€]
            self.opex_cost = self.capex_cost * self.opex_fix_h2 / 100 # [€/yr]
            self.el_cost = self.el_cons_h2 * self.nh3_cap * self.el_price / 1000 # [€/yr]
            self.fuel_cost = self.h2_cons * self.nh3_cap * alt_lcoe # [€/yr]
            self.h2_cost = kpi.lcoe(self.nh3_cap, self.capex_cost, self.opex_cost+self.el_cost+self.fuel_cost, 0, 0, [], self.lifetime, self.discount/100) # [€/tNH3]
            # Emissions
            self.el_emissions = self.el_cons_h2 * self.nh3_cap * self.el_ems / 1000000 # [tCO2/yr]
            self.bio_emissions = self.ng_ems * self.nh3_cap / 1000 # [tCO2/yr]
            self.fuel_emissions = self.h2_cons * self.nh3_cap * alt_nci / 1000 # [tCO2/yr]
            self.h2_nci = (self.el_emissions + self.fuel_emissions) / self.nh3_cap # [tCO2/yr]
            # Difference
            self.d_cost = (self.h2_cost - self.ref_cost) # [€/tNH3]
            self.d_ems = (self.ref_emissions - self.h2_nci) # [tCO2eq/tNH3]
            self.d_cost_mwh = self.d_cost / self.h2_cons # [€/MWh]
            self.d_ems_mwh = self.d_ems / self.h2_cons # [tCO2eq/MWh]
            self.d_cost_bg = self.d_cost_mwh * bg_eff # [€/MWh biogas]
            self.d_ems_bg = self.d_ems_mwh * bg_eff # [tCO2eq/MWh biogas]
            self.tot_co2_avoided = self.d_ems_mwh * gas_prod * 33.3 * lifetime / 1000 # [tCO2eq]
            # Levelized cost of ammonia
            self.lcox = self.h2_cost # [€/tNH3]
            # Biogas perspective costs
            self.annual_nh3 = gas_prod * 33.3 / self.h2_cons / 1000 # [tNH3/yr]
            self.annual_el_cons = self.el_cons_h2 * self.annual_nh3 # [kWh/yr]
            self.annual_el_cost = self.el_cons_h2 * self.annual_nh3 * self.el_price / 1000 # [€/yr]
            self.annual_co2_cap = 0 # [tCO2/yr]
            self.annual_co2_stored = self.annual_co2_cap * (1-carbon.co2_chain_leakage) # [tCO2/yr]
            self.annual_co2_income = self.annual_co2_cap * carbon.co2_value * (1-carbon.co2_chain_leakage)
            self.annual_cdr_cost = self.annual_co2_cap * carbon.co2_cdr_cost_use
            self.annual_co2_demand = 0
            self.tot_el_cost = kpi.tot_capex(0, self.annual_el_cost, 0, [], 0, lifetime, self.discount/100)
            self.tot_co2_income = kpi.tot_capex(0, self.annual_co2_income, 0, [], 0, lifetime, self.discount/100)
            self.tot_cdr_cost = kpi.tot_capex(0, self.annual_cdr_cost, 0, [], 0, lifetime, self.discount/100)
            self.tot_co2_cost = 0
            # Biogas perspective emissions
            self.annual_fuel_emissions = gas_prod * 33.3 * alt_nci / 1000 / 1000 # [tCO2eq/yr]
            self.annual_el_emissions = self.annual_el_cons * self.el_ems / 1000 / 1000 # [tCO2eq/yr]
            self.annual_cdr_emissions = self.annual_co2_cap * carbon.co2_ems_use # [tCO2eq/yr]
            self.annual_co2_emissions = self.annual_fuel_emissions + self.annual_el_emissions + self.annual_cdr_emissions # [tCO2eq/yr]
            # Annual reference cost
            self.ref_annual_el_cost = self.el_cons_ch4 * self.annual_nh3 * self.el_price / 1000 # [€/yr]
            self.ref_tot_el_cost = kpi.tot_capex(0, self.ref_annual_el_cost, 0, [], 0, lifetime, self.discount/100)
            self.ref_annual_ch4_cost = self.ch4_cons * self.annual_nh3 * self.ng_cost
            self.ref_tot_ch4_cost = kpi.tot_capex(0, self.ref_annual_ch4_cost, 0, [], 0, lifetime, self.discount/100)
            self.ref_annual_co2_emissions = (self.ch4_cons * self.annual_nh3 * self.ng_ems * (1-self.cc_rate+carbon.co2_chain_leakage) / 1000) # [tCO2/yr]
            self.ref_annual_co2_cap = self.ch4_cons * self.annual_nh3 * self.ng_ems * (self.cc_rate) / 1000 # [tCO2/yr]
            self.ref_annual_co2_cost = self.ref_annual_co2_emissions * carbon.co2_value
            self.ref_annual_cdr_cost = self.ref_annual_co2_cap * carbon.co2_cdr_cost_use
            self.ref_tot_co2_cost = kpi.tot_capex(0, self.ref_annual_co2_cost, 0, [], 0, lifetime, self.discount/100)
            self.ref_tot_cdr_cost = kpi.tot_capex(0, self.ref_annual_cdr_cost, 0, [], 0, lifetime, self.discount/100)
            self.use_capex = 0
            self.ref_annual_cdr_emissions = self.ref_annual_co2_cap * carbon.co2_ems_use
            self.ref_annual_co2_emissions = self.ref_annual_co2_emissions + self.ref_annual_cdr_emissions
            self.service = self.annual_nh3
            self.el_cons_yr = self.annual_el_cons
        
        # Carbon abatement cost
        self.cac = self.d_cost / self.d_ems # [€/tCO2]
        self.cac_bg = self.cac * self.d_ems_bg # [€/MWh biogas]
        
        # Total avoided emissions
        self.tot_ems_diff = (self.ref_annual_co2_emissions - self.annual_co2_emissions) * lifetime
        
        # Levelized cost of carbon abatement
        # Total end-use costs
        self.use_npc = self.tot_el_cost - self.tot_co2_income + self.tot_cdr_cost
        self.tot_npc = alt_npc + self.use_npc
        self.ref_npc = self.ref_tot_ch4_cost + self.ref_tot_el_cost + self.ref_tot_co2_cost + self.ref_tot_cdr_cost
        self.lcca = (self.tot_npc - self.ref_npc) / self.tot_ems_diff
        
        # Carbon balance
        self.use_cdr = self.tot_co2_income
        self.use_buy = 0
        self.ref_ems = self.ref_tot_co2_cost
        
        # For efficiency calculations
        self.el_yr = self.annual_el_cons
        self.service = self.annual_nh3
        
        
    def competitiveness(self, alts, bg_factor):
        """
        Calculating abatement cost difference compared to reference low-carbon alternative.
        
        Returns
        -------
        cac_diff : float
            Carbon abatement cost difference [€/tCO2eq]
        
        """
        # Saving original pathway data
        if self.gas_type == 'ch4':
            self.pw_cost = self.ch4_cost
            self.pw_nci = self.ch4_nci
        elif self.gas_type == 'h2':
            self.pw_cost = self.h2_cost
            self.pw_nci = self.h2_nci
        self.pw_service = self.service
        self.pw_el = self.el_cons_yr
        self.pw_co2_cap = self.annual_co2_cap
        self.pw_cac = self.cac
        self.pw_cac_bg = self.cac_bg
        self.pw_d_cost = self.d_cost
        self.pw_d_ems = self.d_ems
        self.pw_d_cost_bg = self.d_cost_bg
        self.pw_d_ems_bg = self.d_ems_bg
        self.pw_ref_co2_ems = self.ref_annual_co2_emissions
        self.pw_co2_tot = self.annual_co2_emissions
        self.pw_co2_el = self.annual_el_emissions
        self.pw_co2_cdr = self.annual_cdr_emissions
        self.pw_co2_avoided = self.tot_ems_diff #self.tot_co2_avoided
        self.pw_co2_cap = self.annual_co2_stored
        self.pw_ext_co2 = 0
        self.pw_use_cdr = self.use_cdr
        self.pw_use_buy = self.use_buy
        self.pw_ref_ems = self.ref_ems
        self.pw_alt_npc = self.alt_npc
        self.pw_npc = self.tot_npc
        self.pw_npc_breakdown = {'Fuel':self.pw_alt_npc, 'El':self.tot_el_cost, 'CDR':self.tot_cdr_cost, 'CO2 inc.':self.tot_co2_income}
        self.pw_npc_breakdown_bg = {'El':self.tot_el_cost*bg_factor, 'Truck':self.use_capex*bg_factor, 'CO2 ext':self.tot_co2_cost*bg_factor, 'CDR':self.tot_cdr_cost*bg_factor, 'CO2 inc':self.tot_co2_income*bg_factor, 'Sub':self.ref_npc*bg_factor}
        self.pw_use_capex = self.use_capex
        self.pw_tot_el_cost = self.tot_el_cost
        self.pw_tot_co2_income = self.tot_co2_income
        self.pw_tot_cdr_cost = self.tot_cdr_cost
        self.pw_tot_co2_cost = self.tot_co2_cost
        self.pw_ref_npc = self.ref_npc
        self.pw_ref_npc_breakdown = {'CAPEX': 0,'Fuel':self.ref_tot_ch4_cost, 'El':self.ref_tot_el_cost, 'CDR':self.ref_tot_cdr_cost, 'CO2 cost':self.ref_tot_co2_cost}
        self.pw_ref_tot_ch4_cost = self.ref_tot_ch4_cost
        self.pw_lcca = self.lcca
        self.pw_lcox = self.lcox
        # Direct electrification alternative (not an option)
        # self.carbon_abatement('el', self.elec.price_base, self.elec.ems, 1)
        # self.alt_cost_el = self.bev_cost # [€/km]
        # self.alt_nci_el = self.bev_nci # [kgCO2eq/km]
        self.alt_cac_el = None # [€/tCO2eq]
        self.alt_tot_co2_avoided_el = None
        # self.alt_d_cost_el = self.d_cost # [€/km]
        # self.alt_d_ems_el = self.d_ems # [tCO2eq/km]
        # self.alt_cac_diff_el = self.pw_cac - self.alt_cac_el # Determine CAC difference (THIS DOESN'T MAKE SENSE WHEN CAC IS NEGATIVE!!!)
        # self.alt_cost_diff_el = self.pw_d_cost - self.alt_d_cost_el # [€/km] Determine TCO difference
        # self.alt_cost_diff_rel_el = (self.alt_cost_diff_el / self.alt_d_cost_el) * 100 # [%]
        # self.alt_ems_diff_el = (self.pw_d_ems - self.alt_d_ems_el) * 1000 # [kgCO2eq/km] Determine emission difference
        # if self.alt_ems_diff_el <= 0:
        #     self.alt_sub_el = 10000
        # else:
        #     self.alt_sub_el = self.alt_cost_diff_el / (self.alt_ems_diff_el/1000) # [€/tCO2eq]
        # self.alt_bci_el = 100 * self.pw_cost / self.alt_cost_el # [%]
        # Electrolytic hydrogen
        self.carbon_abatement('h2', alts['elz_h2'].prod_lcoe, alts['elz_h2'].prod_nci, 1, alts['elz_h2'].prod_npc, alts['elz_h2'].prod_nci_life, alts['elz_h2'].gas_yr, self.lifetime, self.ep, self.p_i, self.carbon)
        self.alt_cost_elz = self.h2_cost # [€/km]
        self.alt_nci_elz = self.h2_nci # [kgCO2eq/km]
        self.alt_cac_elz = self.cac # [€/tCO2eq]
        self.alt_d_cost_elz = self.d_cost # [€/km]
        self.alt_d_ems_elz = self.d_ems # [tCO2eq/km]
        if self.pw_cac > 0 or self.alt_cac_elz > 0:
            self.alt_cac_diff_elz = self.pw_cac - self.alt_cac_elz # Determine CAC difference
        else:
            self.alt_cac_diff_elz = None
        self.alt_cost_diff_elz = self.pw_d_cost - self.alt_d_cost_elz # [€/km] Determine TCO difference
        self.alt_cost_diff_rel_elz = (self.alt_cost_diff_elz / self.alt_d_cost_elz) * 100 # [%]
        self.alt_ems_diff_elz = (self.pw_d_ems - self.alt_d_ems_elz) * 1000 # [kgCO2eq/km] Determine emission difference
        if self.alt_ems_diff_elz <= 0:
            self.alt_sub_elz = 10000
        else:
            self.alt_sub_elz = self.alt_cost_diff_elz / (self.alt_ems_diff_elz/1000) # [€/tCO2eq]
        self.alt_bci_elz = 100 * self.pw_cost / self.alt_cost_elz # [%]
        self.alt_tot_co2_avoided_elz = self.tot_co2_avoided
        # Synthetic methane
        self.carbon_abatement('ch4', alts['e-ch4'].prod_lcoe, alts['e-ch4'].prod_nci, 1, alts['e-ch4'].prod_npc, alts['e-ch4'].prod_nci_life, alts['e-ch4'].gas_yr, self.lifetime, self.ep, self.p_i, self.carbon)
        self.alt_cost_meth = self.ch4_cost # [€/km]
        self.alt_nci_meth = self.ch4_nci # [kgCO2eq/km]
        self.alt_cac_meth = self.cac # [€/tCO2eq]
        self.alt_d_cost_meth = self.d_cost # [€/km]
        self.alt_d_ems_meth = self.d_ems # [tCO2eq/km]
        if self.pw_cac > 0 or self.alt_cac_meth > 0:
            self.alt_cac_diff_meth = self.pw_cac - self.alt_cac_meth # Determine CAC difference
        else:
            self.alt_cac_diff_meth = None
        self.alt_cost_diff_meth = self.pw_d_cost - self.alt_d_cost_meth # [€/km] Determine TCO difference
        self.alt_cost_diff_rel_meth = (self.alt_cost_diff_meth / self.alt_d_cost_meth) * 100 # [%]
        self.alt_ems_diff_meth = (self.pw_d_ems - self.alt_d_ems_meth) * 1000 # [kgCO2eq/km] Determine emission difference
        if self.alt_ems_diff_meth <= 0:
            self.alt_sub_meth = 10000
        else:
            self.alt_sub_meth = self.alt_cost_diff_meth / (self.alt_ems_diff_meth/1000) # [€/tCO2eq]
        self.alt_bci_meth = 100 * self.pw_cost / self.alt_cost_meth # [%]
        self.alt_tot_co2_avoided_meth = self.tot_co2_avoided
        # Store all alternatives [electrification, e-H2, e-CH4]
        self.alt_diffs = [None, self.alt_cost_elz, self.alt_cost_meth]
        self.bci = [None, self.alt_bci_elz, self.alt_bci_meth]
        self.acacs = [None, self.alt_sub_elz, self.alt_sub_meth]
        self.cac_diff = [None, self.alt_cac_diff_elz, self.alt_cac_diff_meth]
        self.alt_tot_co2_avoided = [None, self.alt_tot_co2_avoided_elz, self.alt_tot_co2_avoided_meth]


class Methanol():
    """
    Definition...
    """
    # Attibutes
    lifetime = 25 # [years]
    discount = 8 # [%]
    ng_cost = 50 # [€/MWh]
    ng_ems = 205 # [kgCO2/MWh]
    
    def __init__(self, time, elec, dac, gas_scen, cac_mode, use_ccs):
        """
        Creating instance of methanol production end-use class.

        Parameters
        ----------
        None.

        Returns
        -------
        None.
        
        """
        # Storing inputs
        self.el_price = elec.price_base
        self.el_ems = elec.ems
        self.dac = dac
        self.use_ccs = use_ccs
        if time == 'st':
            # Methane
            self.capex_ch4 = 300 # [€/(tMeOH/yr)]
            self.opex_fix_ch4 = 2.5 # [%]
            if self.use_ccs == 'yes' or self.use_ccs == 'Yes':
                self.el_cons_ch4 = 180 # [kWh/tMeOH]
            else:
                self.el_cons_ch4 = 83 # [kWh/tMeOH]
            self.ch4_cons = 9.1 # [MWh/tMeOH]
            self.ch4_ems_frac = 0.3 # [% of CH4 input]
            self.cc_rate = 0.9 # Fraction of CO2 emissions captured
            # Hydrogen
            self.capex_h2 = 320 # [€/(tMeOH/yr)]
            self.opex_fix_h2 = 1.5 # [%]
            self.el_cons_h2 = 300 # [kWh/tMeOH]
            self.h2_cons = 6.6 # [MWh/tMeOH]
            self.co2_cons = 1430 # [kgCO2/tMeOH]
        elif time == 'lt':
            # Methane
            self.capex_ch4 = 300 # [€/(tMeOH/yr)]
            self.opex_fix_ch4 = 2.5 # [%]
            if self.use_ccs == 'yes' or self.use_ccs == 'Yes':
                self.el_cons_ch4 = 180 # [kWh/tMeOH]
            else:
                self.el_cons_ch4 = 83 # [kWh/tMeOH]
            self.ch4_cons = 9.1 # [MWh/tMeOH]
            self.ch4_ems_frac = 0.3 # [% of CH4 input]
            self.cc_rate = 0.9 # Fraction of CO2 emissions captured
            # Hydrogen
            self.capex_h2 = 155 # [€/(tMeOH/yr)]
            self.opex_fix_h2 = 1.5 # [%]
            self.el_cons_h2 = 300 # [kWh/tMeOH]
            self.h2_cons = 6.6 # [MWh/tMeOH]
            self.co2_cons = 1430 # [kgCO2/tMeOH]
            
        # Changes based on cac_mode and/or gas infrastructure
        if cac_mode == 'opex':
            self.capex_ch4 = 0 # [€/(tMeOH/yr)]
            self.capex_h2 = 0 # [€/(tMeOH/yr)]
        
    def economics(self, gas_type):
        """
        Calculating end use costs.

        Returns
        -------
        None.
        """
        temp = 0 
        
    def carbon_abatement(self, gas_type, alt_lcoe, alt_nci, bg_eff, alt_npc, alt_nci_life, gas_prod, lifetime, ep, p_i, carbon):
        """
        Calculating carbon abatement cost.
        
        Returns
        -------
        cac : float
            Carbon abatement cost [€/tCO2eq]
        
        """
        self.gas_type = gas_type
        self.meoh_cap = 100000 # [tMeOH/yr]
        self.lifetime = lifetime
        self.ep = ep
        self.p_i = p_i
        self.carbon = carbon
        self.alt_npc = alt_npc
        # Reference system
        # Cost
        self.capex_cost = self.capex_ch4 * self.meoh_cap # [€]
        self.opex_cost = self.capex_cost * self.opex_fix_ch4 / 100 # [€/yr]
        self.el_cost = self.el_cons_ch4 * self.meoh_cap * self.el_price / 1000 # [€/yr]
        self.fuel_cost = self.ch4_cons * self.meoh_cap * self.ng_cost # [€/yr]
        self.ref_cost = kpi.lcoe(self.meoh_cap, self.capex_cost, self.opex_cost+self.el_cost+self.fuel_cost, 0, 0, [], self.lifetime, self.discount/100) # [€/tMeOH]
        # Emissions
        self.el_emissions = self.el_cons_ch4 * self.meoh_cap * self.el_ems / 1000000 # [tCO2/yr]
        self.fuel_emissions = self.ch4_cons * self.meoh_cap * self.ng_ems * self.ch4_ems_frac / 1000 # [tCO2/yr]
        if self.use_ccs == 'yes' or self.use_ccs == 'Yes':
            self.ref_emissions = (self.el_emissions + (self.fuel_emissions*(1-self.cc_rate))) / self.meoh_cap # [tCO2/yr]
        else:
            self.ref_emissions = (self.el_emissions + self.fuel_emissions) / self.meoh_cap # [tCO2/yr]
        if gas_type == 'ch4':
            # Cost
            self.capex_cost = self.capex_ch4 * self.meoh_cap # [€]
            self.opex_cost = self.capex_cost * self.opex_fix_ch4 / 100 # [€/yr]
            self.el_cost = self.el_cons_ch4 * self.meoh_cap * self.el_price / 1000 # [€/yr]
            self.fuel_cost = self.ch4_cons * self.meoh_cap * alt_lcoe # [€/yr]
            self.ch4_cost = kpi.lcoe(self.meoh_cap, self.capex_cost, self.opex_cost+self.el_cost+self.fuel_cost, 0, 0, [], self.lifetime, self.discount/100) # [€/tMeOH]
            # Emissions
            self.el_emissions = self.el_cons_ch4 * self.meoh_cap * self.el_ems / 1000000 # [tCO2/yr]
            self.bio_emissions = self.ng_ems * self.ch4_cons * self.meoh_cap * self.ch4_ems_frac / 1000 # [tCO2/yr]
            if self.use_ccs == 'yes' or self.use_ccs == 'Yes':
                self.co2_cap = self.bio_emissions * self.cc_rate # [tCO2/yr]
            else:
                self.co2_cap = 0
            self.fuel_emissions = self.ch4_cons * self.meoh_cap * alt_nci / 1000 # [tCO2/yr]
            self.ch4_nci = (self.el_emissions + self.fuel_emissions - self.co2_cap) / self.meoh_cap # [tCO2/yr]
            # Difference
            self.d_cost = (self.ch4_cost - self.ref_cost) # [€/tMeOH]
            self.d_ems = (self.ref_emissions - self.ch4_nci) # [tCO2eq/tMeOH]
            self.d_cost_mwh = self.d_cost / self.ch4_cons # [€/MWh]
            self.d_ems_mwh = self.d_ems / self.ch4_cons # [tCO2eq/MWh]
            self.d_cost_bg = self.d_cost_mwh * bg_eff # [€/MWh biogas]
            self.d_ems_bg = self.d_ems_mwh * bg_eff # [tCO2eq/MWh biogas]
            # Avoided CO2
            self.tot_co2_avoided = self.d_ems_mwh * gas_prod * 13.9 * lifetime / 1000 # [tCO2eq]
            # Levelized cost of methanol
            self.lcox = self.ch4_cost # [€/tMeOH]
            self.annual_meoh = gas_prod * 13.9 / self.ch4_cons / 1000 # [tNH3/yr]
            self.annual_el_cons = self.el_cons_ch4 * self.annual_meoh # [kWh/yr]
            self.annual_el_cost = self.el_cons_ch4 * self.annual_meoh * self.el_price / 1000 # [€/yr]
            self.annual_co2_cap = self.ch4_cons * self.annual_meoh * self.ng_ems * self.ch4_ems_frac * self.cc_rate / 1000 # [tCO2/yr]
            self.annual_co2_stored = self.annual_co2_cap * (1-carbon.co2_chain_leakage)
            self.annual_co2_income = self.annual_co2_cap * carbon.co2_value * (1-carbon.co2_chain_leakage)
            self.annual_cdr_cost = self.annual_co2_cap * carbon.co2_cdr_cost_use
            self.annual_co2_demand = 0
            self.annual_co2_cost = self.annual_co2_demand * carbon.co2_value
            self.tot_el_cost = kpi.tot_capex(0, self.annual_el_cost, 0, [], 0, lifetime, self.discount/100)
            self.tot_co2_income = kpi.tot_capex(0, self.annual_co2_income, 0, [], 0, lifetime, self.discount/100)
            self.tot_cdr_cost = kpi.tot_capex(0, self.annual_cdr_cost, 0, [], 0, lifetime, self.discount/100)
            self.tot_co2_cost = kpi.tot_capex(0, self.annual_co2_cost, 0, [], 0, lifetime, self.discount/100)
            self.use_capex = 0
            # Biogas perspective emissions
            self.annual_fuel_emissions = (gas_prod * 13.9 * alt_nci / 1000 / 1000) - self.annual_co2_cap # [tCO2eq/yr]
            self.annual_el_emissions = self.annual_el_cons * self.el_ems / 1000 / 1000 # [tCO2eq/yr]
            self.annual_cdr_emissions = self.annual_co2_cap * carbon.co2_ems_use # [tCO2eq/yr]
            self.annual_co2_emissions = self.annual_fuel_emissions + self.annual_el_emissions + self.annual_cdr_emissions # [tCO2eq/yr]
            # Annual reference cost
            self.ref_annual_el_cost = self.el_cons_ch4 * self.annual_meoh * self.el_price / 1000 # [€/yr]
            self.ref_tot_el_cost = kpi.tot_capex(0, self.ref_annual_el_cost, 0, [], 0, lifetime, self.discount/100)
            self.ref_annual_ch4_cost = self.ch4_cons * self.annual_meoh * self.ng_cost # [€/yr]
            self.ref_tot_meoh_cost = kpi.tot_capex(0, self.ref_annual_ch4_cost, 0, [], 0, lifetime, self.discount/100)
            self.ref_annual_co2_emissions = self.ch4_cons * self.annual_meoh * self.ng_ems * ((self.ch4_ems_frac * (1-self.cc_rate+carbon.co2_chain_leakage)) + (1-self.ch4_ems_frac)) / 1000 # [tCO2/yr]
            self.ref_annual_co2_cap = self.ch4_cons * self.annual_meoh * self.ng_ems * self.ch4_ems_frac * (self.cc_rate) / 1000 # [tCO2/yr]
            self.ref_annual_co2_cost = self.ref_annual_co2_emissions * carbon.co2_value
            self.ref_tot_co2_cost = kpi.tot_capex(0, self.ref_annual_co2_cost, 0, [], 0, lifetime, self.discount/100)
            self.ref_annual_cdr_cost = self.ref_annual_co2_cap * carbon.co2_cdr_cost_use
            self.ref_tot_cdr_cost = kpi.tot_capex(0, self.ref_annual_cdr_cost, 0, [], 0, lifetime, self.discount/100)
            self.ref_annual_cdr_emissions = self.ref_annual_co2_cap * carbon.co2_ems_use # [tCO2eq/yr]
            self.ref_annual_co2_emissions = self.ref_annual_co2_emissions + self.ref_annual_cdr_emissions
            self.service = self.annual_meoh
            self.el_cons_yr = self.annual_el_cons
            self.co2_cap_yr = self.annual_co2_cap
        elif gas_type == 'h2':
            # Cost
            self.capex_cost = self.capex_h2 * self.meoh_cap # [€]
            self.opex_cost = self.capex_cost * self.opex_fix_h2 / 100 # [€/yr]
            self.el_cost = self.el_cons_h2 * self.meoh_cap * self.el_price / 1000 # [€/yr]
            self.fuel_cost = self.h2_cons * self.meoh_cap * alt_lcoe # [€/yr]
            self.co2_cost = self.co2_cons * self.meoh_cap * self.carbon.co2_value / 1000 # [€/yr]
            self.h2_cost = kpi.lcoe(self.meoh_cap, self.capex_cost, self.opex_cost+self.el_cost+self.fuel_cost+self.co2_cost, 0, 0, [], self.lifetime, self.discount/100) # [€/tMeOH]
            # Emissions
            self.el_emissions = self.el_cons_h2 * self.meoh_cap * self.el_ems / 1000000 # [tCO2/yr]
            self.bio_emissions = self.ng_ems * self.meoh_cap / 1000 # [tCO2/yr]
            self.ext_co2 = self.co2_cons * self.meoh_cap / 1000 # [tCO2/yr] Not crediting climate benefits of external CO2
            self.fuel_emissions = self.h2_cons * self.meoh_cap * alt_nci / 1000 # [tCO2/yr]
            self.h2_nci = (self.el_emissions + self.fuel_emissions + self.ext_co2) / self.meoh_cap # [tCO2/tMeOH]
            # Difference
            self.d_cost = (self.h2_cost - self.ref_cost) # [€/tMeOH]
            self.d_ems = (self.ref_emissions - self.h2_nci) # [tCO2eq/tMeOH]
            self.d_cost_mwh = self.d_cost / self.h2_cons # [€/MWh]
            self.d_ems_mwh = self.d_ems / self.h2_cons # [tCO2eq/MWh]
            self.d_cost_bg = self.d_cost_mwh * bg_eff # [€/MWh biogas]
            self.d_ems_bg = self.d_ems_mwh * bg_eff # [tCO2eq/MWh biogas]
            # Avoided CO2
            self.tot_co2_avoided = self.d_ems_mwh * gas_prod * 33.3 * lifetime / 1000 # [tCO2eq]
            # Levelized cost of transport
            self.lcox = self.h2_cost # [€/tMeOH]
            # Biogas perspective costs
            self.annual_meoh = gas_prod * 33.3 / self.h2_cons / 1000 # [tNH3/yr]
            self.annual_el_cons = self.el_cons_h2 * self.annual_meoh # [kWh/yr]
            self.annual_el_cost = self.el_cons_h2 * self.annual_meoh * self.el_price / 1000 # [€/yr]
            self.annual_co2_cap = 0 # [tCO2/yr]
            self.annual_co2_stored = self.annual_co2_cap * (1-carbon.co2_chain_leakage)
            self.annual_co2_income = self.annual_co2_cap * carbon.co2_value * (1-carbon.co2_chain_leakage)
            self.annual_cdr_cost = self.annual_co2_cap * carbon.co2_cdr_cost_use
            self.annual_co2_demand = self.co2_cons * self.annual_meoh / 1000 # [tCO2/yr]
            self.annual_co2_cost = self.annual_co2_demand * carbon.co2_value
            self.tot_el_cost = kpi.tot_capex(0, self.annual_el_cost, 0, [], 0, lifetime, self.discount/100)
            self.tot_co2_income = kpi.tot_capex(0, self.annual_co2_income, 0, [], 0, lifetime, self.discount/100)
            self.tot_co2_cost = kpi.tot_capex(0, self.annual_co2_cost, 0, [], 0, lifetime, self.discount/100)
            self.tot_cdr_cost = kpi.tot_capex(0, self.annual_cdr_cost, 0, [], 0, lifetime, self.discount/100)
            self.use_capex = 0
            # Biogas perspective emissions
            self.annual_fuel_emissions = gas_prod * 33.3 * alt_nci / 1000 / 1000 # [tCO2eq/yr]
            self.annual_el_emissions = self.annual_el_cons * self.el_ems / 1000 / 1000 # [tCO2eq/yr]
            self.annual_cdr_emissions = self.annual_co2_cap * carbon.co2_ems_use # [tCO2eq/yr]
            self.annual_co2_emissions = self.annual_fuel_emissions + self.annual_el_emissions + self.annual_cdr_emissions# + self.annual_co2_demand # [tCO2eq/yr] ALSO ACCOUNTING FOR EXTERNAL CO2 TO AVOID DOUBLE COUNTING
            # Annual reference cost
            self.ref_annual_el_cost = self.el_cons_ch4 * self.annual_meoh * self.el_price / 1000 # [€/yr]
            self.ref_tot_el_cost = kpi.tot_capex(0, self.ref_annual_el_cost, 0, [], 0, lifetime, self.discount/100)
            self.ref_annual_ch4_cost = self.ch4_cons * self.annual_meoh * self.ng_cost # [€/yr]
            self.ref_tot_meoh_cost = kpi.tot_capex(0, self.ref_annual_ch4_cost, 0, [], 0, lifetime, self.discount/100)
            self.ref_annual_co2_cap = self.ch4_cons * self.annual_meoh * self.ng_ems * self.ch4_ems_frac * (self.cc_rate) / 1000 # [tCO2/yr]
            self.ref_annual_co2_emissions = (self.ch4_cons * self.annual_meoh * self.ng_ems * ((self.ch4_ems_frac * (1-self.cc_rate+carbon.co2_chain_leakage))) / 1000)# + (1-self.ch4_ems_frac)) / 1000) # [tCO2/yr]
            self.ref_annual_co2_cost = self.ref_annual_co2_emissions * carbon.co2_value
            self.ref_tot_co2_cost = kpi.tot_capex(0, self.ref_annual_co2_cost, 0, [], 0, lifetime, self.discount/100)
            self.ref_annual_cdr_cost = self.ref_annual_co2_cap * carbon.co2_cdr_cost_use
            self.ref_tot_cdr_cost = kpi.tot_capex(0, self.ref_annual_cdr_cost, 0, [], 0, lifetime, self.discount/100)
            self.ref_annual_cdr_emissions = self.ref_annual_co2_cap * carbon.co2_ems_use # [tCO2eq/yr]
            self.ref_annual_co2_emissions = self.ref_annual_co2_emissions + self.ref_annual_cdr_emissions
            self.service = self.annual_meoh
            self.el_cons_yr = self.annual_el_cons
            self.co2_cap_yr = self.annual_co2_cap

        # Carbon abatement cost
        self.cac = self.d_cost / self.d_ems # [€/tCO2]
        self.cac_bg = self.cac * self.d_ems_bg # [€/MWh biogas]
        
        # Total avoided emissions
        self.tot_ems_diff = (self.ref_annual_co2_emissions - self.annual_co2_emissions) * lifetime
        
        # Levelized cost of carbon abatement
        # Total end-use costs
        self.use_npc = self.tot_el_cost - self.tot_co2_income  + self.tot_co2_cost + self.tot_cdr_cost
        self.tot_npc = alt_npc + self.use_npc
        self.ref_npc = self.ref_tot_el_cost + self.ref_tot_meoh_cost + self.ref_tot_co2_cost + self.ref_tot_cdr_cost
        self.lcca = (self.tot_npc - self.ref_npc) / self.tot_ems_diff
        
        # Carbon balance
        self.use_cdr = self.tot_co2_income
        self.use_buy = self.tot_co2_cost
        self.ref_ems = self.ref_tot_co2_cost
        
        # For efficiency calculations
        self.el_yr = self.annual_el_cons
        self.service = self.annual_meoh
        
    def competitiveness(self, alts, bg_factor):
        """
        Calculating abatement cost difference compared to reference low-carbon alternative.
        
        Returns
        -------
        cac_diff : float
            Carbon abatement cost difference [€/tCO2eq]
        
        """
        # Saving original pathway data
        if self.gas_type == 'ch4':
            self.pw_cost = self.ch4_cost
            self.pw_nci = self.ch4_nci
        elif self.gas_type == 'h2':
            self.pw_cost = self.h2_cost
            self.pw_nci = self.h2_nci
        self.pw_service = self.service
        self.pw_el = self.el_cons_yr
        self.pw_co2_cap = self.annual_co2_cap
        self.pw_cac = self.cac
        self.pw_cac_bg = self.cac_bg
        self.pw_d_cost = self.d_cost
        self.pw_d_ems = self.d_ems
        self.pw_d_cost_bg = self.d_cost_bg
        self.pw_d_ems_bg = self.d_ems_bg
        self.pw_ref_co2_ems = self.ref_annual_co2_emissions
        self.pw_co2_tot = self.annual_co2_emissions
        self.pw_co2_el = self.annual_el_emissions
        self.pw_co2_cdr = self.annual_cdr_emissions
        self.pw_co2_avoided = self.tot_ems_diff #self.tot_co2_avoided
        self.pw_co2_cap = self.annual_co2_stored
        self.pw_ext_co2 = self.annual_co2_demand
        self.pw_use_cdr = self.use_cdr
        self.pw_use_buy = self.use_buy
        self.pw_ref_ems = self.ref_ems
        self.pw_alt_npc = self.alt_npc
        self.pw_npc = self.tot_npc
        self.pw_use_capex = self.use_capex
        self.pw_tot_el_cost = self.tot_el_cost
        self.pw_tot_cdr_cost = self.tot_cdr_cost
        self.pw_tot_co2_income = self.tot_co2_income
        self.pw_tot_co2_cost = self.tot_co2_cost
        self.pw_npc_breakdown = {'Fuel':self.pw_alt_npc, 'El':self.tot_el_cost, 'CDR':self.tot_cdr_cost, 'CO2 cost':self.tot_co2_cost, 'CO2 inc.':self.tot_co2_income}
        self.pw_npc_breakdown_bg = {'El':self.tot_el_cost*bg_factor, 'Truck':self.use_capex*bg_factor, 'CO2 ext':self.tot_co2_cost*bg_factor, 'CDR':self.tot_cdr_cost*bg_factor, 'CO2 inc':self.tot_co2_income*bg_factor, 'Sub':self.ref_npc*bg_factor}
        self.pw_ref_npc = self.ref_npc
        self.pw_ref_npc_breakdown = {'CAPEX': 0, 'Fuel':self.ref_tot_meoh_cost, 'El':self.ref_tot_el_cost, 'CDR':self.ref_tot_cdr_cost, 'CO2 cost':self.ref_tot_co2_cost}
        self.pw_lcca = self.lcca
        self.pw_lcox = self.lcox
        # Direct electrification alternative (Not an option)
        # self.carbon_abatement('el', self.elec.price_base, self.elec.ems, 1)
        # self.alt_cost_el = self.bev_cost # [€/km]
        # self.alt_nci_el = self.bev_nci # [kgCO2eq/km]
        self.alt_cac_el = None # [€/tCO2eq]
        self.alt_tot_co2_avoided_el = None
        # self.alt_d_cost_el = self.d_cost # [€/km]
        # self.alt_d_ems_el = self.d_ems # [tCO2eq/km]
        # self.alt_cac_diff_el = self.pw_cac - self.alt_cac_el # Determine CAC difference (THIS DOESN'T MAKE SENSE WHEN CAC IS NEGATIVE!!!)
        # self.alt_cost_diff_el = self.pw_d_cost - self.alt_d_cost_el # [€/km] Determine TCO difference
        # self.alt_cost_diff_rel_el = (self.alt_cost_diff_el / self.alt_d_cost_el) * 100 # [%]
        # self.alt_ems_diff_el = (self.pw_d_ems - self.alt_d_ems_el) * 1000 # [kgCO2eq/km] Determine emission difference
        # if self.alt_ems_diff_el <= 0:
        #     self.alt_sub_el = 10000
        # else:
        #     self.alt_sub_el = self.alt_cost_diff_el / (self.alt_ems_diff_el/1000) # [€/tCO2eq]
        # self.alt_bci_el = 100 * self.pw_cost / self.alt_cost_el # [%]
        # Electrolytic hydrogen
        self.carbon_abatement('h2', alts['elz_h2'].prod_lcoe, alts['elz_h2'].prod_nci, 1, alts['elz_h2'].prod_npc, alts['elz_h2'].prod_nci_life, alts['elz_h2'].gas_yr, self.lifetime, self.ep, self.p_i, self.carbon)
        self.alt_cost_elz = self.h2_cost # [€/km]
        self.alt_nci_elz = self.h2_nci # [kgCO2eq/km]
        self.alt_cac_elz = self.cac # [€/tCO2eq]
        self.alt_d_cost_elz = self.d_cost # [€/km]
        self.alt_d_ems_elz = self.d_ems # [tCO2eq/km]
        if self.pw_cac > 0 or self.alt_cac_elz > 0:
            self.alt_cac_diff_elz = self.pw_cac - self.alt_cac_elz # Determine CAC difference
        else:
            self.alt_cac_diff_elz = None
        self.alt_cost_diff_elz = self.pw_d_cost - self.alt_d_cost_elz # [€/km] Determine TCO difference
        self.alt_cost_diff_rel_elz = (self.alt_cost_diff_elz / self.alt_d_cost_elz) * 100 # [%]
        self.alt_ems_diff_elz = (self.pw_d_ems - self.alt_d_ems_elz) * 1000 # [kgCO2eq/km] Determine emission difference
        if self.alt_ems_diff_elz <= 0:
            self.alt_sub_elz = 10000
        else:
            self.alt_sub_elz = self.alt_cost_diff_elz / (self.alt_ems_diff_elz/1000) # [€/tCO2eq]
        self.alt_bci_elz = 100 * self.pw_cost / self.alt_cost_elz # [%]
        self.alt_tot_co2_avoided_elz = self.tot_co2_avoided
        # Synthetic methane
        self.carbon_abatement('ch4', alts['e-ch4'].prod_lcoe, alts['e-ch4'].prod_nci, 1, alts['e-ch4'].prod_npc, alts['e-ch4'].prod_nci_life, alts['e-ch4'].gas_yr, self.lifetime, self.ep, self.p_i, self.carbon)
        self.alt_cost_meth = self.ch4_cost # [€/km]
        self.alt_nci_meth = self.ch4_nci # [kgCO2eq/km]
        self.alt_cac_meth = self.cac # [€/tCO2eq]
        self.alt_d_cost_meth = self.d_cost # [€/km]
        self.alt_d_ems_meth = self.d_ems # [tCO2eq/km]
        if self.pw_cac > 0 or self.alt_cac_meth > 0:
            self.alt_cac_diff_meth = self.pw_cac - self.alt_cac_meth # Determine CAC difference
        else:
            self.alt_cac_diff_meth = None
        self.alt_cost_diff_meth = self.pw_d_cost - self.alt_d_cost_meth # [€/km] Determine TCO difference
        self.alt_cost_diff_rel_meth = (self.alt_cost_diff_meth / self.alt_d_cost_meth) * 100 # [%]
        self.alt_ems_diff_meth = (self.pw_d_ems - self.alt_d_ems_meth) * 1000 # [kgCO2eq/km] Determine emission difference
        if self.alt_ems_diff_meth <= 0:
            self.alt_sub_meth = 10000
        else:
            self.alt_sub_meth = self.alt_cost_diff_meth / (self.alt_ems_diff_meth/1000) # [€/tCO2eq]
        self.alt_bci_meth = 100 * self.pw_cost / self.alt_cost_meth # [%]
        self.alt_tot_co2_avoided_meth = self.tot_co2_avoided
        # Store all alternatives [electrification, e-H2, e-CH4]
        self.alt_diffs = [None, self.alt_cost_elz, self.alt_cost_meth]
        self.bci = [None, self.alt_bci_elz, self.alt_bci_meth]
        self.acacs = [None, self.alt_sub_elz, self.alt_sub_meth]
        self.cac_diff = [None, self.alt_cac_diff_elz, self.alt_cac_diff_meth]
        self.alt_tot_co2_avoided = [None, self.alt_tot_co2_avoided_elz, self.alt_tot_co2_avoided_meth]
        
        
class Power():
    """
    Definition...
    
    Comments:
        - Should implement gas storage, since it will add extra cost to the H2 case!
    """
    # Attributes
    lifetime = 35 # [years]
    discount = 8 # [%]
    ng_cost = 50 # [€/MWh]
    ng_ems = 205 # [kgCO2/MWh]
    gt_flh = 1000 # [hrs/yr]
    cc_rate = 0.9 # Fraction of CO2 emissions captured
    
    def __init__(self, time, gas_scen, cac_mode, use_ccs):
        """
        Creating instance of electricity generation end-use class.
        Used for balancing/pek load generation.

        Parameters
        ----------
        None.

        Returns
        -------
        None.
        
        """
        self.use_ccs = use_ccs
        self.time = time
        if time == 'st':
            # Reference
            self.ref_ems = 1160 # [gCO2eq/kWhel] From EU28 average coal
            # Methane
            self.capex_ch4 = 475 # [€/kWel]
            self.opex_fix_ch4 = 7 # [%]
            self.ch4_eff = 0.40
            if self.use_ccs == 'yes' or self.use_ccs == 'Yes':
                self.cc_el = 0 # [kWh/tCO2]
            else:
                self.cc_el = 0 # [kWh/tCO2]
            # Hydrogen
            self.capex_h2 = 523 # [€/kWel]
            self.opex_fix_h2 = 7 # [%]
            self.h2_eff = 0.40
        elif time == 'lt':
            # Methane
            self.capex_ch4 = 475 # [€/kWel]
            self.opex_fix_ch4 = 7 # [%]
            self.ch4_eff = 0.42
            if self.use_ccs == 'yes' or self.use_ccs == 'Yes':
                self.cc_el = 0 # [kWh/tCO2]
            else:
                self.cc_el = 0 # [kWh/tCO2]
            # Hydrogen
            self.capex_h2 = 523 # [€/kWel]
            self.opex_fix_h2 = 7 # [%]
            self.h2_eff = 0.42
            # Reference
            self.ref_ems = self.ng_ems / self.ch4_eff # [gCO2eq/kWhel]
            
        # Changes based on cac_mode and/or gas infrastructure
        if cac_mode == 'opex':
            self.capex_ch4 = 0 # [€/(tMeOH/yr)]
            self.capex_h2 = 0 # [€/(tMeOH/yr)]
            
        
    def economics(self, gas_type):
        """
        Calculating end use costs.
        Includes compressed gas storage for balancing intermittent use (but what if there's a grid?).

        Returns
        -------
        None.
        """
        temp = 0 
        
    def carbon_abatement(self, gas_type, alt_lcoe, alt_nci, bg_eff, alt_npc, alt_nci_life, gas_prod, lifetime, ep, p_i, carbon):
        """
        Calculating carbon abatement cost.
        
        Returns
        -------
        cac : float
            Carbon abatement cost [€/tCO2eq]
        
        """
        self.gas_type = gas_type
        self.el_cap = 10 # [MWel]
        self.lifetime = lifetime
        self.ep = ep
        self.p_i = p_i
        self.carbon = carbon
        # Reference system (what should this be? Currently assuming fossil gas-fired OCGT)
        # Cost
        self.capex_cost = self.capex_ch4 * self.el_cap * 1000 # [€]
        self.opex_cost = self.capex_cost * self.opex_fix_ch4 / 100 # [€/yr]
        self.fuel_cons = self.el_cap * self.gt_flh / self.ch4_eff # [MWh/yr]
        self.fuel_cost = self.fuel_cons * self.ng_cost # [€/yr]
        self.ref_cost = kpi.lcoe(self.el_cap*self.gt_flh, self.capex_cost, self.opex_cost+self.fuel_cost, 0, 0, [], self.lifetime, self.discount/100) # [€/MWhel]
        # Emissions
        # if self.use_ccs == 'yes' or self.use_ccs == 'Yes':
            # self.ref_emissions = self.fuel_cons * self.ng_ems * (1-self.cc_rate) / (1000*self.el_cap*self.gt_flh) # [tCO2eq/MWhel]
        # else:
        # self.ref_emissions = self.fuel_cons * self.ng_ems / (1000*self.el_cap*self.gt_flh) # [tCO2eq/MWhel]
        self.ref_emissions = self.ref_ems / 1000 # [tCO2eq/MWhel]
        if gas_type == 'ch4':
            self.capex_cost = self.capex_ch4 * self.el_cap * 1000 # [€]
            self.opex_cost = self.capex_cost * self.opex_fix_ch4 / 100 # [€/yr]
            self.fuel_cons = self.el_cap * self.gt_flh / self.ch4_eff # [MWh/yr]
            self.fuel_cost = self.fuel_cons * alt_lcoe # [€/yr]
            self.ch4_cost = kpi.lcoe(self.el_cap*self.gt_flh, self.capex_cost, self.opex_cost+self.fuel_cost, 0, 0, [], self.lifetime, self.discount/100) # [€/MWhel]
            if self.use_ccs == 'yes' or self.use_ccs == 'Yes':
                self.co2_cap = self.fuel_cons * self.cc_rate / 13.9 * 44 / 16 * 1000 # [tCO2eq/yr]
            else:
                self.co2_cap = 0
            # Emissions
            self.ch4_nci = ((self.fuel_cons * alt_nci)-self.co2_cap) / (1000*self.el_cap*self.gt_flh) # [tCO2eq/MWhel]
            # Difference
            self.d_cost = (self.ch4_cost - self.ref_cost) # [€/MWhel]
            self.d_ems = (self.ref_emissions - self.ch4_nci) # [tCO2eq/MWhel]
            self.d_cost_mwh = self.d_cost * self.ch4_eff # [€/MWh]
            self.d_ems_mwh = self.d_ems * self.ch4_eff # [tCO2eq/MWh]
            self.d_cost_bg = self.d_cost_mwh * bg_eff # [€/MWh biogas]
            self.d_ems_bg = self.d_ems_mwh * bg_eff # [tCO2eq/MWh biogas]
            # Avoided CO2
            self.tot_co2_avoided = self.d_ems_mwh * gas_prod * 13.9 * lifetime / 1000 # [tCO2eq]
            # Levelized cost of electricity
            self.lcox = self.ch4_cost # [€/MWh]
        elif gas_type == 'h2':
            self.capex_cost = self.capex_h2 * self.el_cap * 1000 # [€]
            self.opex_cost = self.capex_cost * self.opex_fix_h2 / 100 # [€/yr]
            self.fuel_cons = self.el_cap * self.gt_flh / self.h2_eff # [MWh/yr]
            self.fuel_cost = self.fuel_cons * alt_lcoe # [€/yr]
            self.h2_cost = kpi.lcoe(self.el_cap*self.gt_flh, self.capex_cost, self.opex_cost+self.fuel_cost, 0, 0, [], self.lifetime, self.discount/100) # [€/MWhel]
            # Emissions
            self.h2_nci = self.fuel_cons * alt_nci / (1000*self.el_cap*self.gt_flh) # [tCO2eq/MWhel]
            # Difference
            self.d_cost = (self.h2_cost - self.ref_cost) # [€/MWhel]
            self.d_ems = (self.ref_emissions - self.h2_nci) # [tCO2eq/MWhel]
            self.d_cost_mwh = self.d_cost * self.h2_eff # [€/MWh]
            self.d_ems_mwh = self.d_ems * self.h2_eff # [tCO2eq/MWh]
            self.d_cost_bg = self.d_cost_mwh * bg_eff # [€/MWh biogas]
            self.d_ems_bg = self.d_ems_mwh * bg_eff # [tCO2eq/MWh biogas]
            # Avoided CO2
            self.tot_co2_avoided = self.d_ems_mwh * gas_prod * 33.3 * lifetime / 1000 # [tCO2eq]
            # Levelized cost of electricity
            self.lcox = self.h2_cost # [€/MWh]
            
        # Carbon abatement cost
        self.cac = self.d_cost / self.d_ems # [€/tCO2]
        self.cac_bg = self.cac * self.d_ems_bg # [€/MWh biogas]
        
        # Levelized cost of carbon abatement
        self.lcca = alt_npc / self.tot_co2_avoided
        
        # For efficiency calculations
        self.el_yr = 0 # Add here if relevant
        
        
    def competitiveness(self, alts):
        """
        Calculating abatement cost difference compared to reference low-carbon alternative.
        
        Returns
        -------
        cac_diff : float
            Carbon abatement cost difference [€/tCO2eq]
        
        """
        # Saving original pathway data
        if self.gas_type == 'ch4':
            self.pw_cost = self.ch4_cost
            self.pw_nci = self.ch4_nci
        elif self.gas_type == 'h2':
            self.pw_cost = self.h2_cost
            self.pw_nci = self.h2_nci
        self.pw_cac = self.cac
        self.pw_cac_bg = self.cac_bg
        self.pw_d_cost = self.d_cost
        self.pw_d_ems = self.d_ems
        self.pw_d_cost_bg = self.d_cost_bg
        self.pw_d_ems_bg = self.d_ems_bg
        self.pw_co2_avoided = self.tot_co2_avoided
        self.pw_lcca = self.lcca
        self.pw_lcox = self.lcox
        # Battery alternative (is this an option?)
        # self.carbon_abatement('el', self.elec.price_base, self.elec.ems, 1)
        # self.alt_cost_el = self.bev_cost # [€/km]
        # self.alt_nci_el = self.bev_nci # [kgCO2eq/km]
        self.alt_cac_el = None # [€/tCO2eq]
        self.alt_tot_co2_avoided_el = None
        # self.alt_d_cost_el = self.d_cost # [€/km]
        # self.alt_d_ems_el = self.d_ems # [tCO2eq/km]
        # self.alt_cac_diff_el = self.pw_cac - self.alt_cac_el # Determine CAC difference (THIS DOESN'T MAKE SENSE WHEN CAC IS NEGATIVE!!!)
        # self.alt_cost_diff_el = self.pw_d_cost - self.alt_d_cost_el # [€/km] Determine TCO difference
        # self.alt_cost_diff_rel_el = (self.alt_cost_diff_el / self.alt_d_cost_el) * 100 # [%]
        # self.alt_ems_diff_el = (self.pw_d_ems - self.alt_d_ems_el) * 1000 # [kgCO2eq/km] Determine emission difference
        # if self.alt_ems_diff_el <= 0:
        #     self.alt_sub_el = 10000
        # else:
        #     self.alt_sub_el = self.alt_cost_diff_el / (self.alt_ems_diff_el/1000) # [€/tCO2eq]
        # self.alt_bci_el = 100 * self.pw_cost / self.alt_cost_el # [%]
        # Electrolytic hydrogen
        self.carbon_abatement('h2', alts['elz_h2'].prod_lcoe, alts['elz_h2'].prod_nci, 1, alts['elz_h2'].prod_npc, alts['elz_h2'].prod_nci_life, alts['elz_h2'].gas_yr, self.lifetime, self.ep, self.p_i, self.carbon)
        self.alt_cost_elz = self.h2_cost # [€/km]
        self.alt_nci_elz = self.h2_nci # [kgCO2eq/km]
        self.alt_cac_elz = self.cac # [€/tCO2eq]
        self.alt_d_cost_elz = self.d_cost # [€/km]
        self.alt_d_ems_elz = self.d_ems # [tCO2eq/km]
        if self.pw_cac > 0 or self.alt_cac_elz > 0:
            self.alt_cac_diff_elz = self.pw_cac - self.alt_cac_elz # Determine CAC difference
        else:
            self.alt_cac_diff_elz = None
        self.alt_cost_diff_elz = self.pw_d_cost - self.alt_d_cost_elz # [€/km] Determine TCO difference
        self.alt_cost_diff_rel_elz = (self.alt_cost_diff_elz / self.alt_d_cost_elz) * 100 # [%]
        self.alt_ems_diff_elz = (self.pw_d_ems - self.alt_d_ems_elz) * 1000 # [kgCO2eq/km] Determine emission difference
        if self.alt_ems_diff_elz <= 0:
            self.alt_sub_elz = 10000
        else:
            self.alt_sub_elz = self.alt_cost_diff_elz / (self.alt_ems_diff_elz/1000) # [€/tCO2eq]
        self.alt_bci_elz = 100 * self.pw_cost / self.alt_cost_elz # [%]
        self.alt_tot_co2_avoided_elz = self.tot_co2_avoided
        # Synthetic methane
        self.carbon_abatement('ch4', alts['e-ch4'].prod_lcoe, alts['e-ch4'].prod_nci, 1, alts['e-ch4'].prod_npc, alts['e-ch4'].prod_nci_life, alts['e-ch4'].gas_yr, self.lifetime, self.ep, self.p_i, self.carbon)
        self.alt_cost_meth = self.ch4_cost # [€/km]
        self.alt_nci_meth = self.ch4_nci # [kgCO2eq/km]
        self.alt_cac_meth = self.cac # [€/tCO2eq]
        self.alt_d_cost_meth = self.d_cost # [€/km]
        self.alt_d_ems_meth = self.d_ems # [tCO2eq/km]
        if self.pw_cac > 0 or self.alt_cac_meth > 0:
            self.alt_cac_diff_meth = self.pw_cac - self.alt_cac_meth # Determine CAC difference
        else:
            self.alt_cac_diff_meth = None
        self.alt_cost_diff_meth = self.pw_d_cost - self.alt_d_cost_meth # [€/km] Determine TCO difference
        self.alt_cost_diff_rel_meth = (self.alt_cost_diff_meth / self.alt_d_cost_meth) * 100 # [%]
        self.alt_ems_diff_meth = (self.pw_d_ems - self.alt_d_ems_meth) * 1000 # [kgCO2eq/km] Determine emission difference
        if self.alt_ems_diff_meth <= 0:
            self.alt_sub_meth = 10000
        else:
            self.alt_sub_meth = self.alt_cost_diff_meth / (self.alt_ems_diff_meth/1000) # [€/tCO2eq]
        self.alt_bci_meth = 100 * self.pw_cost / self.alt_cost_meth # [%]
        self.alt_tot_co2_avoided_meth = self.tot_co2_avoided
        # Store all alternatives [electrification, e-H2, e-CH4]
        self.alt_diffs = [None, self.alt_cost_elz, self.alt_cost_meth]
        self.bci = [None, self.alt_bci_elz, self.alt_bci_meth]
        self.acacs = [None, self.alt_sub_elz, self.alt_sub_meth]
        self.cac_diff = [None, self.alt_cac_diff_elz, self.alt_cac_diff_meth]
        self.alt_tot_co2_avoided = [None, self.alt_tot_co2_avoided_elz, self.alt_tot_co2_avoided_meth]
            
        
class CHP():
    """
    Combined heat and power generation end-use class.

    """
    coal_price = 0 # [€/MWh]
    coal_ems = 350 # [kgCO2eq/MWh]
    bm_price = 30 # [€/MWh]
    bm_ems = 30 # [kgCO2eq/MWh]
    cap_el = 10000 # [kWel]
    discount = 8 # [%]
    cc_rate = 0.9 # Fraction of CO2 emissions captured

    def __init__(self, time, gas_scen, carbon, cac_mode, use_ccs):
        """
        Creating class instance and defining parameters based on background scenario.
        
        Comments:
            - Now assuming large-scale CCGT, but maybe small-scale is more likely for biogas?
                - A non-upgrading case even makes sense here, but hard to implement in rest of model?
            - Currently assuming they all have the same CF (for simplicity, but makes sense if local heat demand?)
                - If not, we need to match annual production rather than power capacity (I think?)
                - Or simply calculate LCOE first and then multiply with annual production?

        Parameters
        ----------
        None.

        Returns
        -------
        None.
        
        """
        self.use_ccs = use_ccs
        if time == 'st':
            # Reference (marginal electricity, coal, and heat, some biofuel(?))
            # Detailed values currently from (and existing GT sources): https://energy.ec.europa.eu/system/files/2020-10/final_report_levelised_costs_0.pdf
            # Electricity
            self.capex_coal = 2000 # [€/kWel]
            self.opex_coal = 2 # [%]
            self.lt_coal = 40 # [years]
            self.cf_coal = 0.8
            self.n_coal = 0.38
            self.coal_price = 10 # [€/MWh]
            self.co2_price = carbon.co2_value # [€/tCO2]
            # Heat
            self.capex_boiler = 800 # [€/kWth]
            self.opex_boiler = 4 # [%]
            self.lt_boiler = 25 # [years]
            self.cf_boiler = 0.8
            self.n_boiler = 0.85
            self.bm_price = 30 # [€/MWh]
            # Methane
            self.capex_ch4 = 900 # [€/kWel]
            self.opex_ch4 = 3 # [%]
            self.lt_ch4 = 35 # [years]
            self.cf_ch4 = 0.8
            self.n_el_ch4 = 0.55 # [el LHV]
            self.n_heat_ch4 = 0.3 # [th LHV]
            # Hydrogen
            self.capex_h2 = 1000 # [€/kWel]
            self.opex_h2 = 3 # [%]
            self.lt_h2 = 35 # [years]
            self.cf_h2 = 0.8
            self.n_el_h2 = 0.55 # [LHV]
            self.n_heat_h2 = 0.3 # [th LHV]
        elif time == 'lt':
            # Reference (marginal electricity, gas(?), and heat, some biofuel(?))
            # Detailed values currently from (and existing GT sources): https://energy.ec.europa.eu/system/files/2020-10/final_report_levelised_costs_0.pdf
            # Electricity
            self.capex_coal = 2000 # [€/kWel]
            self.opex_coal = 2 # [%]
            self.lt_coal = 40 # [years]
            self.cf_coal = 0.8
            self.n_coal = 0.38
            self.coal_price = 15 # [€/MWh]
            self.co2_price = carbon.co2_value # [€/tCO2]
            # Heat
            self.capex_boiler = 800 # [€/kWth]
            self.opex_boiler = 4 # [%]
            self.lt_boiler = 25 # [years]
            self.cf_boiler = 0.8
            self.n_boiler = 0.85
            self.bm_price = 30 # [€/MWh]
            # Methane
            self.capex_ch4 = 900 # [€/kWel]
            self.opex_ch4 = 3 # [%]
            self.lt_ch4 = 35 # [years]
            self.cf_ch4 = 0.8
            self.n_el_ch4 = 0.55 # [el LHV]
            self.n_heat_ch4 = 0.3 # [th LHV]
            # Hydrogen
            self.capex_h2 = 1000 # [€/kWel]
            self.opex_h2 = 3 # [%]
            self.lt_h2 = 35 # [years]
            self.cf_h2 = 0.8
            self.n_el_h2 = 0.55 # [LHV]
            self.n_heat_h2 = 0.3 # [th LHV]
            
        # Changes based on cac_mode and/or gas infrastructure
        if cac_mode == 'opex':
            self.capex_coal = 0
            self.capex_boiler = 0
            self.capex_ch4 = 0 
            self.capex_h2 = 0 
            self.lt_coal = 30
            self.lt_boiler = 30
            self.lt_ch4 = 30
            self.lt_h2 = 30
            self.cf_coal = 0.8
            self.cf_boiler = 0.8
            self.cf_ch4 = 0.8
            self.cf_h2 = 0.8
            
        
    def economics(self, gas_type):
        """
        Calculating end use costs.

        Returns
        -------
        None.
        """
        temp = 0 
        
    def carbon_abatement(self, gas_type, alt_lcoe, alt_nci, bg_eff, alt_npc, alt_nci_life, gas_prod, lifetime, ep, p_i, carbon):
        """
        Calculating carbon abatement cost.
        Based on assume electrical capacity (10 MW)
        
        Returns
        -------
        cac : float
            Carbon abatement cost [€/tCO2eq]
        
        """
        self.gas_type = gas_type
        self.lifetime = lifetime
        self.ep = ep
        self.p_i = p_i
        self.carbon = carbon
        # Reference
        # Electricity
        # Cost (LCOE)
        self.capex_cost = self.capex_coal * self.cap_el # [€]
        self.opex_cost = self.capex_cost* self.opex_coal / 100 # [€/yr]
        self.fuel_dem = self.cap_el * self.cf_coal * 8760 / (1000 * self.n_coal) # [MWh/yr]
        self.fuel_cost = self.fuel_dem * self.coal_price # [€/yr]
        self.el_gen = self.cap_el * self.cf_coal * 8760 / 1000 # [MWhel/yr]
        self.ref_cost_el = kpi.lcoe(self.el_gen, self.capex_cost, self.opex_cost+self.fuel_cost, 0, 0, [], self.lt_coal, self.discount/100) # [€/MWhel]
        # Emissions
        # if self.use_ccs == 'yes' or 'Yes':
        #     self.fuel_ems = self.fuel_dem * self.coal_ems * (1-self.cc_rate) / 1000 # [tCO2eq/yr]
        # else:
        self.fuel_ems = self.fuel_dem * self.coal_ems / 1000 # [tCO2eq/yr]
        self.ref_el_nci = self.fuel_ems / self.el_gen # [tCO2eq/MWhel]
        # Heat (LCOHt)
        if gas_type == 'ch4':
            self.cap_heat = self.cap_el / self.n_el_ch4 * self.n_heat_ch4 # [kW]
        elif gas_type == 'h2':
            self.cap_heat = self.cap_el / self.n_el_h2 * self.n_heat_h2 # [kW]
        self.capex_cost = self.capex_boiler * self.cap_heat # [€]
        self.opex_cost = self.capex_cost* self.opex_boiler / 100 # [€/yr]
        self.fuel_dem = self.cap_heat * self.cf_boiler * 8760 / (1000 * self.n_boiler) # [MWh/yr]
        self.fuel_cost = self.fuel_dem * self.bm_price # [€/yr]
        self.heat_gen = self.cap_heat * self.cf_boiler * 8760 / 1000 # [MWhel/yr]
        self.ref_cost_heat = kpi.lcoe(self.heat_gen, self.capex_cost, self.opex_cost+self.fuel_cost, 0, 0, [], self.lt_boiler, self.discount/100) # [€/MWhel]
        # Emissions
        # if self.use_ccs == 'yes' or self.use_ccs == 'Yes':
        #     self.fuel_ems = self.fuel_dem * self.bm_ems * (1-self.cc_rate) / 1000 # [tCO2eq/yr]
        # else:
        self.fuel_ems = self.fuel_dem * self.bm_ems / 1000 # [tCO2eq/yr]
        self.ref_heat_nci = self.fuel_ems / self.heat_gen # [tCO2eq/MWhel]
        if gas_type == 'ch4': # Methane
            # Cost
            self.capex_cost = self.capex_ch4 * self.cap_el # [€]
            self.opex_cost = self.capex_cost* self.opex_ch4 / 100 # [€/yr]
            self.fuel_dem = self.cap_el * self.cf_ch4 * 8760 / (1000 * self.n_el_ch4) # [MWh/yr]
            self.fuel_cost = self.fuel_dem * alt_lcoe # [€/yr]
            self.el_gen = self.cap_el * self.cf_ch4 * 8760 / 1000 # [MWhel/yr]
            self.heat_gen = self.cap_heat * self.cf_ch4 * 8760 / 1000 # [MWhel/yr]
            self.ch4_cost = kpi.lcoe(self.el_gen+self.heat_gen, self.capex_cost, self.opex_cost+self.fuel_cost, 0, 0, [], self.lt_ch4, self.discount/100) # [€/MWhel]
            # Emissions
            self.fuel_ems = self.fuel_dem * alt_nci / 1000 # [tCO2eq/yr]
            if self.use_ccs == 'yes' or self.use_ccs == 'Yes':
                self.co2_cap = self.fuel_dem / 13.9 * 44 / 16 * self.cc_rate # [tCO2eq/yr]
            else:
                self.co2_cap = 0
            self.ch4_nci = (self.fuel_ems - self.co2_cap) / self.el_gen # [tCO2eq/MWhel]
            # Difference
            self.d_cost = (self.ch4_cost - ((self.ref_cost_el*self.n_el_ch4) + (self.ref_cost_heat*self.n_heat_ch4))) # [€/MWh]
            self.d_ems = ((self.ref_el_nci*self.n_el_ch4) + (self.ref_heat_nci*self.n_heat_ch4) - self.ch4_nci) # [tCO2eq/MWhel]
            self.d_cost_mwh = self.d_cost * (self.n_el_ch4+self.n_heat_ch4) # [€/MWh]
            self.d_ems_mwh = self.d_ems * (self.n_el_ch4+self.n_heat_ch4) # [tCO2eq/MWh]
            self.d_cost_bg = self.d_cost_mwh * bg_eff # [€/MWh biogas]
            self.d_ems_bg = self.d_ems_mwh * bg_eff # [tCO2eq/MWh biogas]
            # Avoided CO2
            self.tot_co2_avoided = self.d_ems_mwh * gas_prod * 13.9 * lifetime / 1000 # [tCO2eq]
            # Levelized cost of X
            self.lcox = self.ch4_cost # [€/X]
        elif gas_type == 'h2': # Methane
            # Cost
            self.capex_cost = self.capex_h2 * self.cap_el # [€]
            self.opex_cost = self.capex_cost* self.opex_h2 / 100 # [€/yr]
            self.fuel_dem = self.cap_el * self.cf_h2 * 8760 / (1000 * self.n_el_h2) # [MWh/yr]
            self.fuel_cost = self.fuel_dem * alt_lcoe # [€/yr]
            self.el_gen = self.cap_el * self.cf_h2 * 8760 / 1000 # [MWhel/yr]
            self.heat_gen = self.cap_heat * self.cf_h2 * 8760 / 1000 # [MWhel/yr]
            self.h2_cost = kpi.lcoe(self.el_gen+self.heat_gen, self.capex_cost, self.opex_cost+self.fuel_cost, 0, 0, [], self.lt_h2, self.discount/100) # [€/MWhel]
            # Emissions
            self.fuel_ems = self.fuel_dem * alt_nci / 1000 # [tCO2eq/yr]
            self.h2_nci = self.fuel_ems / self.el_gen # [tCO2eq/MWhel]
            # Difference
            self.d_cost = (self.h2_cost - ((self.ref_cost_el*self.n_el_h2) + (self.ref_cost_heat*self.n_heat_h2))) # [€/MWh]
            self.d_ems = ((self.ref_el_nci*self.n_el_h2) + (self.ref_heat_nci*self.n_heat_h2) - self.h2_nci) # [tCO2eq/MWhel]
            self.d_cost_mwh = self.d_cost * (self.n_el_h2+self.n_heat_h2) # [€/MWh]
            self.d_ems_mwh = self.d_ems * (self.n_el_h2+self.n_heat_h2) # [tCO2eq/MWh]
            self.d_cost_bg = self.d_cost_mwh * bg_eff # [€/MWh biogas]
            self.d_ems_bg = self.d_ems_mwh * bg_eff # [tCO2eq/MWh biogas]
            # Avoided CO2
            self.tot_co2_avoided = self.d_ems_mwh * gas_prod * 13.9 * lifetime / 1000 # [tCO2eq]
            # Levelized cost of X
            self.lcox = self.h2_cost # [€/X]
            
        # Carbon abatement cost
        self.cac = self.d_cost / self.d_ems # [€/tCO2]
        self.cac_bg = self.cac * self.d_ems_bg # [€/MWh biogas]
        
        # Levelized cost of carbon abatement
        self.lcca = alt_npc / self.tot_co2_avoided
        
        # For efficiency calculations
        self.el_yr = 0 # Add here if relevant
        
        
    def competitiveness(self, alts):
        """
        Calculating abatement cost difference compared to reference low-carbon alternative.
        
        Returns
        -------
        cac_diff : float
            Carbon abatement cost difference [€/tCO2eq]
        
        """
        # Saving original pathway data
        if self.gas_type == 'ch4':
            self.pw_cost = self.ch4_cost
            self.pw_nci = self.ch4_nci
        elif self.gas_type == 'h2':
            self.pw_cost = self.h2_cost
            self.pw_nci = self.h2_nci
        self.pw_cac = self.cac
        self.pw_cac_bg = self.cac_bg
        self.pw_d_cost = self.d_cost
        self.pw_d_ems = self.d_ems
        self.pw_d_cost_bg = self.d_cost_bg
        self.pw_d_ems_bg = self.d_ems_bg
        self.pw_co2_avoided = self.tot_co2_avoided
        self.pw_lcca = self.lcca
        self.pw_lcox = self.lcox
        # Battery alternative (not an option)
        # self.carbon_abatement('el', self.elec.price_base, self.elec.ems, 1)
        # self.alt_cost_el = self.bev_cost # [€/km]
        # self.alt_nci_el = self.bev_nci # [kgCO2eq/km]
        self.alt_cac_el = None # [€/tCO2eq]
        self.alt_tot_co2_avoided_el = None
        # self.alt_d_cost_el = self.d_cost # [€/km]
        # self.alt_d_ems_el = self.d_ems # [tCO2eq/km]
        # self.alt_cac_diff_el = self.pw_cac - self.alt_cac_el # Determine CAC difference (THIS DOESN'T MAKE SENSE WHEN CAC IS NEGATIVE!!!)
        # self.alt_cost_diff_el = self.pw_d_cost - self.alt_d_cost_el # [€/km] Determine TCO difference
        # self.alt_cost_diff_rel_el = (self.alt_cost_diff_el / self.alt_d_cost_el) * 100 # [%]
        # self.alt_ems_diff_el = (self.pw_d_ems - self.alt_d_ems_el) * 1000 # [kgCO2eq/km] Determine emission difference
        # if self.alt_ems_diff_el <= 0:
        #     self.alt_sub_el = 10000
        # else:
        #     self.alt_sub_el = self.alt_cost_diff_el / (self.alt_ems_diff_el/1000) # [€/tCO2eq]
        # self.alt_bci_el = 100 * self.pw_cost / self.alt_cost_el # [%]
        # Electrolytic hydrogen
        self.carbon_abatement('h2', alts['elz_h2'].prod_lcoe, alts['elz_h2'].prod_nci, 1, alts['elz_h2'].prod_npc, alts['elz_h2'].prod_nci_life, alts['elz_h2'].gas_yr, self.lifetime, self.ep, self.p_i, self.carbon)
        self.alt_cost_elz = self.h2_cost # [€/km]
        self.alt_nci_elz = self.h2_nci # [kgCO2eq/km]
        self.alt_cac_elz = self.cac # [€/tCO2eq]
        self.alt_d_cost_elz = self.d_cost # [€/km]
        self.alt_d_ems_elz = self.d_ems # [tCO2eq/km]
        if self.pw_cac > 0 or self.alt_cac_elz > 0:
            self.alt_cac_diff_elz = self.pw_cac - self.alt_cac_elz # Determine CAC difference
        else:
            self.alt_cac_diff_elz = None
        self.alt_cost_diff_elz = self.pw_d_cost - self.alt_d_cost_elz # [€/km] Determine TCO difference
        self.alt_cost_diff_rel_elz = (self.alt_cost_diff_elz / self.alt_d_cost_elz) * 100 # [%]
        self.alt_ems_diff_elz = (self.pw_d_ems - self.alt_d_ems_elz) * 1000 # [kgCO2eq/km] Determine emission difference
        if self.alt_ems_diff_elz <= 0:
            self.alt_sub_elz = 10000
        else:
            self.alt_sub_elz = self.alt_cost_diff_elz / (self.alt_ems_diff_elz/1000) # [€/tCO2eq]
        self.alt_bci_elz = 100 * self.pw_cost / self.alt_cost_elz # [%]
        self.alt_tot_co2_avoided_elz = self.tot_co2_avoided
        # Synthetic methane
        self.carbon_abatement('ch4', alts['e-ch4'].prod_lcoe, alts['e-ch4'].prod_nci, 1, alts['e-ch4'].prod_npc, alts['e-ch4'].prod_nci_life, alts['e-ch4'].gas_yr, self.lifetime, self.ep, self.p_i, self.carbon)
        self.alt_cost_meth = self.ch4_cost # [€/km]
        self.alt_nci_meth = self.ch4_nci # [kgCO2eq/km]
        self.alt_cac_meth = self.cac # [€/tCO2eq]
        self.alt_d_cost_meth = self.d_cost # [€/km]
        self.alt_d_ems_meth = self.d_ems # [tCO2eq/km]
        if self.pw_cac > 0 or self.alt_cac_meth > 0:
            self.alt_cac_diff_meth = self.pw_cac - self.alt_cac_meth # Determine CAC difference
        else:
            self.alt_cac_diff_meth = None
        self.alt_cost_diff_meth = self.pw_d_cost - self.alt_d_cost_meth # [€/km] Determine TCO difference
        self.alt_cost_diff_rel_meth = (self.alt_cost_diff_meth / self.alt_d_cost_meth) * 100 # [%]
        self.alt_ems_diff_meth = (self.pw_d_ems - self.alt_d_ems_meth) * 1000 # [kgCO2eq/km] Determine emission difference
        if self.alt_ems_diff_meth <= 0:
            self.alt_sub_meth = 10000
        else:
            self.alt_sub_meth = self.alt_cost_diff_meth / (self.alt_ems_diff_meth/1000) # [€/tCO2eq]
        self.alt_bci_meth = 100 * self.pw_cost / self.alt_cost_meth # [%]
        self.alt_tot_co2_avoided_meth = self.tot_co2_avoided
        # Store all alternatives [electrification, e-H2, e-CH4]
        self.alt_diffs = [None, self.alt_cost_elz, self.alt_cost_meth]
        self.bci = [None, self.alt_bci_elz, self.alt_bci_meth]
        self.acacs = [None, self.alt_sub_elz, self.alt_sub_meth]
        self.cac_diff = [None, self.alt_cac_diff_elz, self.alt_cac_diff_meth]
        self.alt_tot_co2_avoided = [None, self.alt_tot_co2_avoided_elz, self.alt_tot_co2_avoided_meth]
        


""" Calculations """

def compression(n_gas, p_out, p_in, N, k, Z, T_in, n_is, n_mot):
    """
    Describe...
    
    Comments:
        - Non-ideal gas compression relevant for H2 if we reach high pressures!
    
    Parameters
    ----------
    n_gas : float
        Gas flow rate [mol/s]
    p_out : float
        Output pressure [bar]
    p_in : float
        Input pressure [bar]
    N : float
        Ratio of specific heat [-]
    k : float
        Output pressure [bar]
    Z : float
        Compressibility factor [-]
    T_in : float
        Input temperature [-]
    n_is : float
        Isentropic efficiency [-]
    n_mot : float
        Mechanical efficiency  [-]
        
    Returns
    -------
    el : float
        Electricity consumption [kW]
    
    """
    # Compression constants and equation
    R = 8.314 # Ideal gas constant          
    el = N * (k/(k-1)) * (Z/n_is) * (T_in+273.15) * R * n_gas * (((p_out/p_in)**((k-1)/(N*k)))-1) / (n_mot*1000) # [kW]
    
    return el








