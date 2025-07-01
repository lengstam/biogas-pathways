# -*- coding: utf-8 -*-
"""
Created on Sun Apr 27 16:33:04 2025

@author: enls0001
"""

"""
Script containing biogas pathway technology classes.
"""

import kpis as kpi

""" CONVERSION CLASSES """

class Upgrading():
    """
    Description...
    """
    heat_price = 30 # [€/MWh]
    
    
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
            if time == 'st': # Short-term values
                self.co2_cap_rate = 0.99
                self.el_dem = 0.1 # [kWh/Nm3]
                self.heat_dem = 0.5 # [kWh/Nm3]
                self.capex_cost = 2500 # [€/(Nm3/h)]
                self.capex_ref = 1500 # [Nm3/h]
                self.sf = 0.5
                self.opex_fix = 5 # [% of CAPEX]
            elif time == 'lt':
                self.co2_cap_rate = 0.99
                self.el_dem = 0.1 # [kWh/Nm3]
                self.heat_dem = 0.5 # [kWh/Nm3]
                self.capex_cost = 2500 # [€/(Nm3/h)]
                self.capex_ref = 1500 # [Nm3/h]
                self.sf = 0.5
                self.opex_fix = 5 # [% of CAPEX]
            else:
                print(f"{time} is not a valid time horizon.")
                return
        elif tech == "me":
            if time == 'st':
                self.co2_cap_rate = 0.98
                self.el_dem = 0.3 # [kWh/Nm3]
                self.heat_dem = 0 # [kWh/Nm3]
                self.capex_cost = 2500 # [€/(Nm3/h)]
                self.capex_ref = 1500 # [Nm3/h]
                self.sf = 0.5
                self.opex_fix = 5 # [% of CAPEX]
            elif time == 'lt':
                self.co2_cap_rate = 0.98
                self.el_dem = 0.3 # [kWh/Nm3]
                self.heat_dem = 0 # [kWh/Nm3]
                self.capex_cost = 2500 # [€/(Nm3/h)]
                self.capex_ref = 1500 # [Nm3/h]
                self.sf = 0.5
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
        self.bg_flh = biogas.bg_flh
        self.bg_size = biogas.bg_size
        self.bg_ch4_hr = biogas.bg_ch4_hr
        self.bg_ch4_yr = biogas.bg_ch4_hr * biogas.bg_flh * 16 / 1000
        self.bg_co2_hr = biogas.bg_co2_hr
        # Calculations
        self.gas_hr = (self.bg_flh/self.flh) * self.bg_ch4_hr * 16 / 1000 # [kg/h]
        self.gas_yr = self.gas_hr * self.flh # [kg/yr]
        self.co2_cap_hr = (self.bg_flh/self.flh) * self.bg_co2_hr * self.co2_cap_rate * 44 / 1000 # [kg/h]
        self.co2_ems_bio_hr = ((self.bg_flh/self.flh) * self.bg_co2_hr * 44 / 1000) - self.co2_cap_hr # [kg/h]
        self.co2_cap_yr = self.co2_cap_hr * self.flh # [kg/yr]
        self.co2_ems_bio_yr = self.co2_ems_bio_hr * self.flh # [kg/yr]
        self.el_hr = self.bg_size * (self.bg_flh/self.flh) * self.el_dem # [kW]
        self.el_yr = self.el_hr * self.flh # [kWh/yr]
        self.heat_hr = self.bg_size * (self.bg_flh/self.flh) * self.heat_dem # [kW]
        self.heat_yr = self.heat_hr * self.flh # [kWh/yr]
        self.bg_eff = self.gas_yr / self.bg_ch4_yr
        
    def economics(self, bg_price, bg_st_days, bg_st_capex_cost, bg_st_opex_fix, lifetime, discount, carbon):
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
        # Technology
        self.capex = (self.bg_flh/self.flh) * self.capex_ref * self.capex_cost * ((self.bg_size/self.capex_ref)**self.sf) # [€]
        self.opex = self.capex * self.opex_fix / 100 # [€/yr]
        self.el_cost = self.el_yr * self.el_price / 1000 # [€/yr]
        self.heat_cost = self.heat_yr * self.heat_price / 1000 # [€/MWh]
        self.opex_tot = self.opex + self.el_cost + self.heat_cost # [€/yr]
        # Biogas
        self.bg_cost = self.bg_ch4_yr * 13.9 * self.biogas.bg_price / 1000 # [€/yr]
        if self.mode == 'base': # Exception since class can be called from other conversion classes
            self.bg_st_capex = 0 
            self.bg_st_opex = 0 
        else:
            self.bg_st_capex = bg_st_capex_cost * self.bg_st_days * 24 * self.bg_ch4_hr * 16 / 1000000 # [€] Biogas storage CAPEX
            self.bg_st_opex = self.bg_st_capex * bg_st_opex_fix / 100 # [€/yr]
        # Carbon
        self.cdr_cost = carbon.co2_cdr_cost * self.co2_cap_yr / 1000 # [€/yr]
        self.cdr_inc = carbon.co2_value * self.co2_cap_yr * (1-carbon.co2_chain_leakage) / 1000 # [€/yr]
        # LCOE
        self.prod_lcoe = kpi.lcoe(energy=self.gas_yr*13.9/1000, capex=self.capex+self.bg_st_capex, opex=self.opex_tot+self.bg_cost+self.bg_st_opex+self.cdr_cost, income=self.cdr_inc, lt=lifetime, dr=discount/100) # [€/MWh]
        self.prod_lcom = kpi.lcoe(energy=self.gas_yr, capex=self.capex+self.bg_st_capex, opex=self.opex_tot+self.bg_cost+self.bg_st_opex+self.cdr_cost, income=self.cdr_inc, lt=lifetime, dr=discount/100) # [€/kgCH4]
        self.prod_lcoe_no_cdr = kpi.lcoe(energy=self.gas_yr*13.9/1000, capex=self.capex+self.bg_st_capex, opex=self.opex_tot+self.bg_cost+self.bg_st_opex, income=0, lt=lifetime, dr=discount/100) # [€/MWh]
        self.prod_lcom_no_cdr = kpi.lcoe(energy=self.gas_yr, capex=self.capex+self.bg_st_capex, opex=self.opex_tot+self.bg_cost+self.bg_st_opex, income=0, lt=lifetime, dr=discount/100) # [€/kgCH4]
        # LCOE breakdown
        self.lcoe_bg = kpi.lcoe(energy=self.gas_yr*13.9/1000, capex=self.bg_st_capex, opex=self.bg_cost+self.bg_st_opex, income=0, lt=lifetime, dr=discount/100) # [€/MWh]
        self.lcoe_tech = kpi.lcoe(energy=self.gas_yr*13.9/1000, capex=self.capex, opex=self.opex, income=0, lt=lifetime, dr=discount/100) # [€/MWh]
        self.lcoe_el = kpi.lcoe(energy=self.gas_yr*13.9/1000, capex=0, opex=self.el_cost, income=0, lt=lifetime, dr=discount/100) # [€/MWh]
        self.lcoe_cdr = kpi.lcoe(energy=self.gas_yr*13.9/1000, capex=0, opex=self.cdr_cost, income=0, lt=lifetime, dr=discount/100) # [€/MWh]
        self.lcoe_cdr_neg = kpi.lcoe(energy=self.gas_yr*13.9/1000, capex=0, opex=0, income=self.cdr_inc, lt=lifetime, dr=discount/100) # [€/MWh]
        
    def emissions(self, el_ems, bg_ems, carbon):
        """
        Calculates operational emissions and negative and/or avoided emissions.

        Parameters
        ----------
        el_ems : TYPE
            DESCRIPTION.
        bg_ems : TYPE
            DESCRIPTION.
        carbon : TYPE
            DESCRIPTION.

        Returns
        -------
        None.

        """
        self.prod_ems_tot = (self.bg_ch4_yr * bg_ems / 1000) + (self.el_yr * el_ems / 1000) + (carbon.co2_ems*self.co2_cap_yr) # [kgCO2eq/yr]
        self.prod_nci_tot = self.prod_ems_tot - ((1-carbon.co2_chain_leakage)*self.co2_cap_yr) # [kgCO2eq/yr]
        self.cdr_bio_ems_tot = self.co2_cap_yr * carbon.co2_chain_leakage # [kgCO2eq/yr]
        self.prod_ems = self.prod_ems_tot / (self.gas_yr*13.9/1000) # [kgCO2eq/MWh]
        self.prod_nci = self.prod_nci_tot / (self.gas_yr*13.9/1000) # [kgCO2eq/MWh]
        self.cdr_bio_ems = self.cdr_bio_ems_tot / (self.gas_yr*13.9/1000) # [kgCO2eq/MWh]
        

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
            if time == 'st':
                self.eff = 0.99 # [CO2 conversion]
                self.capex_cost = 800 # [€/kWth]
                self.capex_ref = 5000 # [kWth]
                self.sf = 0.7
                self.opex_fix = 3 # [% of CAPEX]
                self.el_dem = 0.5 # [kWh/Nm3CH4]
                self.heat_dem = 0 # [kWh/Nm3CH4]
            elif time == 'lt':
                self.eff = 0.99 # [CO2 conversion]
                self.capex_cost = 500 # [€/kWth]
                self.capex_ref = 5000 # [kWth]
                self.sf = 0.7
                self.opex_fix = 3 # [% of CAPEX]
                self.el_dem = 0.5 # [kWh/Nm3CH4]
                self.heat_dem = 0 # [kWh/Nm3CH4]
        elif tech == 'cat':
            if time == 'st':
                self.eff = 0.99 # [CO2 conversion]
                self.capex_cost = 600 # [€/kWth]
                self.capex_ref = 5000 # [kWth]
                self.sf = 0.6
                self.opex_fix = 4 # [% of CAPEX]
                self.el_dem = 0.2 # [kWh/Nm3CH4]
                self.heat_dem = 0.5 # [kWh/Nm3CH4]
            elif time == 'lt':
                self.eff = 0.99 # [CO2 conversion]
                self.capex_cost = 400 # [€/kWth]
                self.capex_ref = 5000 # [kWth]
                self.sf = 0.6
                self.opex_fix = 4 # [% of CAPEX]
                self.el_dem = 0.2 # [kWh/Nm3CH4]
                self.heat_dem = 0.5 # [kWh/Nm3CH4]
        else:
            print(f"{tech} is not a valid methanation technology.")
            return
        
        # CO2 parameters
        if co2 == 'bg': # Biogas
            self.co2_cost = 0 # [€/tCO2]
        elif co2 == 'dac': # Direct air capture
            self.co2_cost = dac.cost # [€/tCO2]
            # Need to find more accurate data/model this
        else:
            print(f"{co2} is not a valid CO2 source.")
            return
            
        # Electrolyzer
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
        if self.mode == 'base':
            self.flh = biogas.bg_flh
            self.el_price = elec.price_base
            self.bg_st_days = elec.bg_st_days_base
        elif self.mode == 'flex':
            self.flh = elec.flh_flex
            self.el_price = elec.price_flex
            self.bg_st_days = elec.bg_st_days_flex
        self.bg_flh = biogas.bg_flh
        self.bg_size = biogas.bg_size
        self.bg_ch4_hr = biogas.bg_ch4_hr
        self.bg_ch4_yr = biogas.bg_ch4_hr * biogas.bg_flh * 16 / 1000
        self.bg_co2_hr = biogas.bg_co2_hr
        # Calculations
        self.ch4_meth_hr = (self.bg_flh/self.flh) * self.bg_co2_hr * self.eff * 16 / 1000 # [kg/h]
        self.ch4_meth_yr = self.ch4_meth_hr * self.flh # [kg/yr]
        self.gas_hr = self.ch4_meth_hr + ((self.bg_flh/self.flh)* self.bg_ch4_hr * 16 / 1000) # [kg/h]
        self.gas_yr = self.gas_hr * self.flh # [kg/yr]
        self.reac_el_hr = self.el_dem * self.ch4_meth_hr * 1000 / 16 * 0.0224 # [kW]
        self.reac_el_yr = self.reac_el_hr * self.flh # [kWh/yr]
        # Electrolyzer operation
        biogas.meth_eff = self.eff
        self.elz.operation(elec, biogas)
        # Sum
        self.el_hr = self.elz.el_hr + self.reac_el_hr # [kW]
        self.el_yr = self.elz.el_yr + self.reac_el_yr # [kW]
        self.bg_eff = self.gas_yr / self.bg_ch4_yr
           
    def economics(self, bg_price, bg_st_days, bg_st_capex_cost, bg_st_opex_fix, lifetime, discount, carbon):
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
        # Reactor
        self.reac_capex = self.capex_ref * self.capex_cost * ((self.ch4_meth_hr*13.9/self.capex_ref)**self.sf) # [€]
        self.reac_opex = self.reac_capex * self.opex_fix / 100 # [€/yr]
        self.reac_el_cost = self.reac_el_yr * self.el_price / 1000 # [€/yr]
        self.reac_opex_tot = self.reac_opex + self.reac_el_cost # [€/yr]
        # Electrolyzer
        self.elz.economics(bg_price, self.bg_st_days, bg_st_capex_cost, bg_st_opex_fix, lifetime, discount, carbon)
        # Biogas
        self.bg_cost = self.bg_ch4_yr * 13.9 * bg_price / 1000 # [€/yr]
        self.bg_st_capex = bg_st_capex_cost * self.bg_st_days * 24 * (self.bg_ch4_hr*16/0.63) / 1000000 # [€] Biogas storage CAPEX
        self.bg_st_opex = self.bg_st_capex * bg_st_opex_fix / 100 # [€/yr]
        # LCOE
        self.prod_lcoe = kpi.lcoe(energy=self.gas_yr*13.9/1000, capex=self.reac_capex+self.bg_st_capex+self.elz.capex, opex=self.reac_opex_tot+self.bg_cost+self.bg_st_opex+self.elz.opex_tot, income=0, lt=lifetime, dr=discount/100) # [€/MWh]
        self.prod_lcom = kpi.lcoe(energy=self.gas_yr, capex=self.reac_capex+self.bg_st_capex+self.elz.capex, opex=self.reac_opex_tot+self.bg_cost+self.bg_st_opex+self.elz.opex_tot, income=0, lt=lifetime, dr=discount/100) # [€/kgCH4]
        # LCOE breakdown
        self.lcoe_bg = kpi.lcoe(energy=self.gas_yr*13.9/1000, capex=self.bg_st_capex, opex=self.bg_cost+self.bg_st_opex, income=0, lt=lifetime, dr=discount/100) # [€/MWh]
        self.lcoe_tech = kpi.lcoe(energy=self.gas_yr*13.9/1000, capex=self.reac_capex+self.elz.capex, opex=self.reac_opex+self.elz.opex, income=0, lt=lifetime, dr=discount/100) # [€/MWh]
        self.lcoe_el = kpi.lcoe(energy=self.gas_yr*13.9/1000, capex=0, opex=self.reac_el_cost+self.elz.el_cost, income=0, lt=lifetime, dr=discount/100) # [€/MWh]
        self.lcoe_cdr = kpi.lcoe(energy=self.gas_yr*13.9/1000, capex=0, opex=0, income=0, lt=lifetime, dr=discount/100) # [€/MWh]
        self.lcoe_cdr_neg = kpi.lcoe(energy=self.gas_yr*13.9/1000, capex=0, opex=0, income=0, lt=lifetime, dr=discount/100) # [€/MWh]
        
    def emissions(self, el_ems, bg_ems, carbon):
        """
        Calculates operational emissions and negative and/or avoided emissions.

        Parameters
        ----------
        el_ems : TYPE
            DESCRIPTION.
        bg_ems : TYPE
            DESCRIPTION.
        carbon : TYPE
            DESCRIPTION.

        Returns
        -------
        None.

        """
        self.prod_ems_tot = (self.bg_ch4_yr * bg_ems / 1000) + (self.el_yr * el_ems / 1000) # [kgCO2eq/yr]
        self.prod_nci_tot = self.prod_ems_tot # [kgCO2eq/yr]
        self.cdr_bio_ems_tot = 0 # [kgCO2eq/yr]
        self.prod_ems = self.prod_ems_tot / (self.gas_yr*13.9/1000) # [kgCO2eq/MWh]
        self.prod_nci = self.prod_nci_tot / (self.gas_yr*13.9/1000) # [kgCO2eq/MWh]
        self.cdr_bio_ems = self.cdr_bio_ems_tot / (self.gas_yr*13.9/1000) # [kgCO2eq/MWh]

            
class Electrolysis():
    """
    Description...
    """
    
    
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
        # Electrolysis parameters
        if tech == 'pem':
            if time == 'st':
                self.eff = 0.65 # [LHV]
                self.capex_cost = 1200 # [€/kWel]
                self.capex_ref = 5000 # [kW]
                self.sf = 0.8
                self.opex_fix = 3 # [% of CAPEX]
            elif time == 'lt':
                self.eff = 0.65 # [LHV]
                self.capex_cost = 500 # [€/kWel]
                self.capex_ref = 5000 # [kW]
                self.sf = 0.8
                self.opex_fix = 3 # [% of CAPEX]
        elif tech == 'alk':
            if time == 'st':
                self.eff = 0.60 # [LHV]
                self.capex_cost = 1000 # [€/kWel]
                self.capex_ref = 5000 # [kW]
                self.sf = 0.8
                self.opex_fix = 3 # [% of CAPEX]
            elif time == 'lt':
                self.eff = 0.60 # [LHV]
                self.capex_cost = 400 # [€/kWel]
                self.capex_ref = 5000 # [kW]
                self.sf = 0.8
                self.opex_fix = 3 # [% of CAPEX]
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
        self.bg_flh = biogas.bg_flh
        self.bg_size = biogas.bg_size
        self.bg_ch4_hr = biogas.bg_ch4_hr
        if biogas.meth_eff is float or int:
            self.bg_co2_hr = biogas.bg_co2_hr * biogas.meth_eff
        else:
            self.bg_co2_hr = biogas.bg_co2_hr
        # Calculations
        self.gas_hr = (self.bg_flh/self.flh) * self.bg_co2_hr * 4 * 2 / 1000 # [kg/h]
        self.gas_yr = self.gas_hr * self.flh # [kg/yr]
        self.el_hr = self.gas_hr * 33.3 / self.eff # [kW]
        self.el_yr = self.el_hr * self.flh # [kWh/yr]
        self.bg_eff = 1 # Not viable for electrolysis
        
    def economics(self, bg_price, h2_st_days, h2_st_capex_cost, h2_st_opex_fix, lifetime, discount, carbon):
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
        self.capex = self.capex_ref * self.capex_cost * ((self.el_hr/self.capex_ref)**self.sf) # [€]
        self.opex = self.capex * self.opex_fix / 100 # [€/yr]
        self.el_cost = self.el_yr * self.el_price / 1000 # [€/yr]
        self.opex_tot = self.opex + self.el_cost # [€/yr]
        # H2 storage?
        self.h2_st_capex = 0 # [€] Biogas storage CAPEX
        self.h2_st_opex = self.h2_st_capex * h2_st_opex_fix / 100 # [€/yr]
        # LCOE
        self.prod_lcoe = kpi.lcoe(energy=self.gas_yr*33.3/1000, capex=self.capex+self.h2_st_capex, opex=self.opex_tot+self.h2_st_opex, income=0, lt=lifetime, dr=discount/100) # [€/MWh]
        self.prod_lcoh = kpi.lcoe(energy=self.gas_yr, capex=self.capex+self.h2_st_capex, opex=self.opex_tot+self.h2_st_opex, income=0, lt=lifetime, dr=discount/100) # [€/kgCH4]
        # LCOE breakdown
        self.lcoe_bg = kpi.lcoe(energy=self.gas_yr*33.3/1000, capex=0, opex=0, income=0, lt=lifetime, dr=discount/100) # [€/MWh]
        self.lcoe_tech = kpi.lcoe(energy=self.gas_yr*33.3/1000, capex=self.capex+self.h2_st_capex, opex=self.opex+self.h2_st_opex, income=0, lt=lifetime, dr=discount/100) # [€/MWh]
        self.lcoe_el = kpi.lcoe(energy=self.gas_yr*33.3/1000, capex=0, opex=self.el_cost, income=0, lt=lifetime, dr=discount/100) # [€/MWh]
        self.lcoe_cdr = kpi.lcoe(energy=self.gas_yr*33.3/1000, capex=0, opex=0, income=0, lt=lifetime, dr=discount/100) # [€/MWh]
        self.lcoe_cdr_neg = kpi.lcoe(energy=self.gas_yr*33.3/1000, capex=0, opex=0, income=0, lt=lifetime, dr=discount/100) # [€/MWh]
        
    def emissions(self, el_ems, bg_ems, carbon):
        """
        Calculates operational emissions and negative and/or avoided emissions.

        Parameters
        ----------
        el_ems : TYPE
            DESCRIPTION.
        bg_ems : TYPE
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
        if gas == 'bm': # Biomethane (i.e. upgrading included)
            if tech == 'gf': # Gas-fired SMR
                if time == 'st':
                    self.h2_yield = 0.3 # [kgH2/kgCH4]
                    self.capex_cost = 60000 # [€/(kgH2/h)]
                    self.capex_ref = 1000 # [kgH2/h]
                    self.sf = 0.7
                    self.opex_fix = 5 # [% of CAPEX]
                    self.el_dem = 1 # [kWh/kgH2]
                    self.co2_cap_rate = 0.9
                    self.upgr = Upgrading('me', 'base', time) # Upgrading parameters (WHICH TECHNOLOGY TO USE?)
                elif time == 'lt':
                    self.h2_yield = 0.3 # [kgH2/kgCH4]
                    self.capex_cost = 55000 # [€/(kgH2/h)]
                    self.capex_ref = 1000 # [kgH2/h]
                    self.sf = 0.7
                    self.opex_fix = 5 # [% of CAPEX]
                    self.el_dem = 1 # [kWh/kgH2]
                    self.co2_cap_rate = 0.9
                    self.upgr = Upgrading('me', 'base', time) # Upgrading parameters (WHICH TECHNOLOGY TO USE?)
            elif tech == 'el': # e-SMR
                if time == 'st':
                    self.h2_yield = 0.4 # [kgH2/kgCH4]
                    self.capex_cost = 50000 # [€/(kgH2/h)]
                    self.capex_ref = 1000 # [kgH2/h]
                    self.sf = 0.7
                    self.opex_fix = 5 # [% of CAPEX]
                    self.el_dem = 10 # [kWh/kgH2]
                    self.co2_cap_rate = 1
                    self.upgr = Upgrading('me', 'base', time) # Upgrading parameters (WHICH TECHNOLOGY TO USE?)
                if time == 'lt':
                    self.h2_yield = 0.4 # [kgH2/kgCH4]
                    self.capex_cost = 45000 # [€/(kgH2/h)]
                    self.capex_ref = 1000 # [kgH2/h]
                    self.sf = 0.7
                    self.opex_fix = 5 # [% of CAPEX]
                    self.el_dem = 10 # [kWh/kgH2]
                    self.co2_cap_rate = 1
                    self.upgr = Upgrading('me', 'base', time) # Upgrading parameters (WHICH TECHNOLOGY TO USE?)
            else:
                print(f"{tech} is not a valid SMR technology.")
                return
        elif gas == 'bg':
            if tech == 'gf': # Gas-fired SMR
                if time == 'st':
                    self.h2_yield = 0.3 # [kgH2/kgCH4]
                    self.capex_cost = 70000 # [€/(kgH2/h)]
                    self.capex_ref = 1000 # [kgH2/h]
                    self.sf = 0.7
                    self.opex_fix = 5 # [% of CAPEX]
                    self.el_dem = 1.2 # [kWh/kgH2]
                    self.co2_cap_rate = 0.9
                elif time == 'lt':
                    self.h2_yield = 0.3 # [kgH2/kgCH4]
                    self.capex_cost = 65000 # [€/(kgH2/h)]
                    self.capex_ref = 1000 # [kgH2/h]
                    self.sf = 0.7
                    self.opex_fix = 5 # [% of CAPEX]
                    self.el_dem = 1.2 # [kWh/kgH2]
                    self.co2_cap_rate = 0.9
            elif tech == 'el': # e-SMR
                if time == 'st':
                    self.h2_yield = 0.4 # [kgH2/kgCH4]
                    self.capex_cost = 60000 # [€/(kgH2/h)]
                    self.capex_ref = 1000 # [kgH2/h]
                    self.sf = 0.7
                    self.opex_fix = 5 # [% of CAPEX]
                    self.el_dem = 11 # [kWh/kgH2]
                    self.co2_cap_rate = 1
                elif time == 'lt':
                    self.h2_yield = 0.4 # [kgH2/kgCH4]
                    self.capex_cost = 55000 # [€/(kgH2/h)]
                    self.capex_ref = 1000 # [kgH2/h]
                    self.sf = 0.7
                    self.opex_fix = 5 # [% of CAPEX]
                    self.el_dem = 11 # [kWh/kgH2]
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
        self.bg_flh = biogas.bg_flh
        self.bg_size = biogas.bg_size
        self.bg_ch4_hr = biogas.bg_ch4_hr
        self.bg_ch4_yr = biogas.bg_ch4_hr * biogas.bg_flh * 16 / 1000
        self.bg_co2_hr = biogas.bg_co2_hr
        # Calculations
        if self.gas == 'bm':
            self.upgr.operation(elec, biogas) # Biogas upgrading
            self.ref_co2_cap_hr = (self.bg_flh/self.flh) * self.co2_cap_rate * (self.bg_ch4_hr) * 44 / 1000 # [kgCO2/h]
            self.co2_cap_hr = self.ref_co2_cap_hr + self.upgr.co2_cap_hr # [kgCO2/yr]
        elif self.gas == 'bg':
            self.ref_co2_cap_hr = (self.bg_flh/self.flh) * self.co2_cap_rate * (self.bg_co2_hr + self.bg_ch4_hr) * 44 / 1000 # [kgCO2/h]
            self.co2_cap_hr = self.ref_co2_cap_hr # [kgCO2/h]
        self.gas_hr = (self.bg_flh/self.flh) * self.bg_ch4_hr * 16 * self.h2_yield / 1000 # [kgH2/h]
        self.gas_yr = self.gas_hr * self.flh # [kgH2/yr]
        self.co2_ems_bio_hr = ((self.bg_flh/self.flh) * (self.bg_co2_hr+self.bg_ch4_hr) * 44 / 1000) - self.co2_cap_hr # [kgCO2/h]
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
        self.bg_eff = (self.gas_yr*33.3) / (self.bg_ch4_yr*13.9)
            
            
    def economics(self, bg_price, bg_st_days, bg_st_capex_cost, bg_st_opex_fix, lifetime, discount, carbon):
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
        # Technology
        self.capex = self.capex_ref * self.capex_cost * ((self.gas_hr/self.capex_ref)**self.sf) # [€]
        self.opex = self.capex * self.opex_fix / 100 # [€/yr]
        self.el_cost = self.el_yr * self.el_price / 1000 # [€/yr]
        self.opex_tot = self.opex + self.el_cost # [€/yr]
        # Biogas
        self.bg_cost = self.bg_ch4_yr * 13.9 * bg_price / 1000 # [€/yr]
        # Upgrading (only if included!) and biogas/biomethane storage
        if self.gas == 'bm':
            self.upgr.economics(bg_price, self.bg_st_days, bg_st_capex_cost, bg_st_opex_fix, lifetime, discount, carbon)
            upgr_capex = self.upgr.capex
            upgr_opex = self.upgr.opex_tot
            self.bg_st_capex = bg_st_capex_cost * self.bg_st_days * 24 * self.bg_ch4_hr * 16 / 1000000 # [€] Biomethane storage CAPEX
            self.bg_st_opex = self.bg_st_capex * bg_st_opex_fix / 100 # [€/yr]
        elif self.gas == 'bg':
            upgr_capex = 0
            upgr_opex = 0
            self.bg_st_capex = bg_st_capex_cost * self.bg_st_days * 24 * ((self.bg_ch4_hr*16)/0.63) / 1000000 # [€] Biogas storage CAPEX
            self.bg_st_opex = self.bg_st_capex * bg_st_opex_fix / 100 # [€/yr]
        # Carbon
        self.cdr_cost = carbon.co2_cdr_cost * self.co2_cap_yr / 1000 # [€/yr]
        self.cdr_inc = carbon.co2_value * self.co2_cap_yr * (1-carbon.co2_chain_leakage) / 1000 # [€/yr]
        # LCOE
        self.prod_lcoe = kpi.lcoe(energy=self.gas_yr*33.3/1000, capex=self.capex+self.bg_st_capex+upgr_capex, opex=self.opex_tot+self.bg_cost+self.bg_st_opex+self.cdr_cost+upgr_opex, income=self.cdr_inc, lt=lifetime, dr=discount/100) # [€/MWh]
        self.prod_lcoh = kpi.lcoe(energy=self.gas_yr, capex=self.capex+self.bg_st_capex+upgr_capex, opex=self.opex_tot+self.bg_cost+self.bg_st_opex+self.cdr_cost+upgr_opex, income=self.cdr_inc, lt=lifetime, dr=discount/100) # [€/kgH2]
        self.prod_lcoe_no_cdr = kpi.lcoe(energy=self.gas_yr*33.3/1000, capex=self.capex+self.bg_st_capex+upgr_capex, opex=self.opex_tot+self.bg_cost+self.bg_st_opex+upgr_opex, income=0, lt=lifetime, dr=discount/100) # [€/MWh]
        self.prod_lcoh_no_cdr = kpi.lcoe(energy=self.gas_yr, capex=self.capex+self.bg_st_capex+upgr_capex, opex=self.opex_tot+self.bg_cost+self.bg_st_opex+upgr_opex, income=0, lt=lifetime, dr=discount/100) # [€/kgCH4]
        # LCOE breakdown
        self.lcoe_bg = kpi.lcoe(energy=self.gas_yr*33.3/1000, capex=self.bg_st_capex, opex=self.bg_cost+self.bg_st_opex, income=0, lt=lifetime, dr=discount/100) # [€/MWh]
        self.lcoe_tech = kpi.lcoe(energy=self.gas_yr*33.3/1000, capex=self.capex+upgr_capex, opex=self.opex+upgr_opex, income=0, lt=lifetime, dr=discount/100) # [€/MWh]
        self.lcoe_el = kpi.lcoe(energy=self.gas_yr*33.3/1000, capex=0, opex=self.el_cost, income=0, lt=lifetime, dr=discount/100) # [€/MWh]
        self.lcoe_cdr = kpi.lcoe(energy=self.gas_yr*33.3/1000, capex=0, opex=self.cdr_cost, income=0, lt=lifetime, dr=discount/100) # [€/MWh]
        self.lcoe_cdr_neg = kpi.lcoe(energy=self.gas_yr*33.3/1000, capex=0, opex=0, income=self.cdr_inc, lt=lifetime, dr=discount/100) # [€/MWh]
        
    def emissions(self, el_ems, bg_ems, carbon):
        """
        Calculates operational emissions and negative and/or avoided emissions.

        Parameters
        ----------
        el_ems : TYPE
            DESCRIPTION.
        bg_ems : TYPE
            DESCRIPTION.
        carbon : TYPE
            DESCRIPTION.

        Returns
        -------
        None.

        """
        self.prod_ems_tot = (self.bg_ch4_yr * bg_ems / 1000) + (self.el_yr * el_ems / 1000) + (carbon.co2_ems*self.co2_cap_yr) # [kgCO2eq/yr]
        self.prod_nci_tot = self.prod_ems_tot - ((1-carbon.co2_chain_leakage)*self.co2_cap_yr) # [kgCO2eq/yr]
        self.cdr_bio_ems_tot = self.co2_cap_yr * carbon.co2_chain_leakage # [kgCO2eq/yr]
        self.prod_ems = self.prod_ems_tot / (self.gas_yr*33.3/1000) # [kgCO2eq/MWh]
        self.prod_nci = self.prod_nci_tot / (self.gas_yr*33.3/1000) # [kgCO2eq/MWh]
        self.cdr_bio_ems = self.cdr_bio_ems_tot / (self.gas_yr*33.3/1000) # [kgCO2eq/MWh]
        
                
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
        if tech == 'pla':
            if time == 'st':
                self.h2_yield = 0.25 # [kgH2/kgCH4]
                self.capex_cost = 120000 # [€/(kgH2/h)]
                self.capex_ref = 1000 # [kgH2/h]
                self.sf = 0.8
                self.opex_fix = 3 # [% of CAPEX]
                self.el_dem = 18 # [kWh/kgH2]
                self.mpc_yield = 3 # [kgC/kgH2]
            elif time == 'lt':
                self.h2_yield = 0.25 # [kgH2/kgCH4]
                self.capex_cost = 70000 # [€/(kgH2/h)]
                self.capex_ref = 1000 # [kgH2/h]
                self.sf = 0.8
                self.opex_fix = 3 # [% of CAPEX]
                self.el_dem = 18 # [kWh/kgH2]
                self.mpc_yield = 3 # [kgC/kgH2]
        else:
            print(f"{tech} is not a valid pyrolysis technology.")
            return
        
        # Upgrading parameters (WHICH TECHNOLOGY TO USE? SHOULD IT BE FLEXIBLE OR NOT? CURRENTLY IS, BUT CCOULD NOT BE IF COMPLEMENTED W/ BM INSTEAD OF BG STORAGE)
        self.upgr = Upgrading('me', 'base', time) 
        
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
        self.bg_flh = biogas.bg_flh
        self.bg_size = biogas.bg_size
        self.bg_ch4_hr = biogas.bg_ch4_hr
        self.bg_ch4_yr = biogas.bg_ch4_hr * biogas.bg_flh * 16 / 1000
        self.bg_co2_hr = biogas.bg_co2_hr
        # Calculations
        # Biogas upgrading
        self.upgr.operation(elec, biogas)
        # Pyrolysis
        self.gas_hr = (self.bg_flh/self.flh) * self.bg_ch4_hr * 16 * self.h2_yield / 1000 # [kgH2/h]
        self.gas_yr = self.gas_hr * self.flh # [kgH2/yr]
        self.mpc_hr = self.mpc_yield * self.gas_hr # [kgCO2/hr]
        self.mpc_yr = self.mpc_hr * self.flh # [kgCO2/yr]
        self.mp_el_hr = self.gas_hr * self.el_dem # [kW]
        self.mp_el_yr = self.mp_el_hr * self.flh # [kWh/yr]
        self.el_hr = self.mp_el_hr + self.upgr.el_hr # [kW]
        self.el_yr = self.mp_el_yr + self.upgr.el_yr # [kWh/yr]
        self.bg_eff = (self.gas_yr*33.3) / (self.bg_ch4_yr*13.9)
        
    def economics(self, bg_price, bg_st_days, bg_st_capex_cost, bg_st_opex_fix, lifetime, discount, carbon):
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
        # Technology
        self.capex = self.capex_ref * self.capex_cost * ((self.gas_hr/self.capex_ref)**self.sf) # [€]
        self.opex = self.capex * self.opex_fix / 100 # [€/yr]
        self.el_cost = self.el_yr * self.el_price / 1000 # [€/yr]
        self.opex_tot = self.opex + self.el_cost # [€/yr]
        # Biogas (biomethane storage since assuming continuous upgrading)
        self.bg_cost = self.bg_ch4_yr * 13.9 * bg_price / 1000 # [€/yr]
        self.bg_st_capex = bg_st_capex_cost * self.bg_st_days * 24 * self.bg_ch4_hr * 16 / 1000000 # [€] Biogas storage CAPEX
        self.bg_st_opex = self.bg_st_capex * bg_st_opex_fix / 100 # [€/yr]
        # Upgrading
        self.upgr.economics(bg_price, self.bg_st_days, bg_st_capex_cost, bg_st_opex_fix, lifetime, discount, carbon) # IS BIOGAS STORAGE DOUBLE COUNTED?
        # Carbon
        self.cdr_cost_co2 = carbon.co2_cdr_cost * self.upgr.co2_cap_yr / 1000 # [€/yr]
        self.cdr_inc_co2 = carbon.co2_value * self.upgr.co2_cap_yr * (1-carbon.co2_chain_leakage) / 1000 # [€/yr]
        self.cdr_cost_mpc = carbon.mpc_cdr_cost * self.mpc_yr / 1000 # [€/yr]
        self.cdr_inc_mpc = carbon.mpc_value * self.mpc_yr * (1-carbon.mpc_chain_leakage) / 1000 # [€/yr]
        # LCOE
        self.prod_lcoe = kpi.lcoe(energy=self.gas_yr*33.3/1000, capex=self.capex+self.bg_st_capex+self.upgr.capex, opex=self.opex_tot+self.upgr.opex_tot+self.bg_cost+self.bg_st_opex+self.cdr_cost_co2+self.cdr_cost_mpc, income=self.cdr_inc_co2+self.cdr_inc_mpc, lt=lifetime, dr=discount/100) # [€/MWh]
        self.prod_lcoh = kpi.lcoe(energy=self.gas_yr, capex=self.capex+self.bg_st_capex+self.upgr.capex, opex=self.opex_tot+self.upgr.opex_tot+self.bg_cost+self.bg_st_opex+self.cdr_cost_co2+self.cdr_cost_mpc, income=self.cdr_inc_co2+self.cdr_inc_mpc, lt=lifetime, dr=discount/100) # [€/kgCH4]
        self.prod_lcoe_no_cdr = kpi.lcoe(energy=self.gas_yr*33.3/1000, capex=self.capex+self.bg_st_capex+self.upgr.capex, opex=self.opex_tot+self.upgr.opex_tot+self.bg_cost+self.bg_st_opex, income=0, lt=lifetime, dr=discount/100) # [€/MWh]
        self.prod_lcoh_no_cdr = kpi.lcoe(energy=self.gas_yr, capex=self.capex+self.bg_st_capex+self.upgr.capex, opex=self.opex_tot+self.upgr.opex_tot+self.bg_cost+self.bg_st_opex, income=0, lt=lifetime, dr=discount/100) # [€/kgCH4]
        # LCOE breakdown
        self.lcoe_bg = kpi.lcoe(energy=self.gas_yr*33.3/1000, capex=self.bg_st_capex, opex=self.bg_cost+self.bg_st_opex, income=0, lt=lifetime, dr=discount/100) # [€/MWh]
        self.lcoe_tech = kpi.lcoe(energy=self.gas_yr*33.3/1000, capex=self.capex+self.upgr.capex, opex=self.opex+self.upgr.opex, income=0, lt=lifetime, dr=discount/100) # [€/MWh]
        self.lcoe_el = kpi.lcoe(energy=self.gas_yr*33.3/1000, capex=0, opex=self.el_cost+self.upgr.el_cost, income=0, lt=lifetime, dr=discount/100) # [€/MWh]
        self.lcoe_cdr = kpi.lcoe(energy=self.gas_yr*33.3/1000, capex=0, opex=self.cdr_cost_co2+self.cdr_cost_mpc, income=0, lt=lifetime, dr=discount/100) # [€/MWh]
        self.lcoe_cdr_neg = kpi.lcoe(energy=self.gas_yr*33.3/1000, capex=0, opex=0, income=self.cdr_inc_co2+self.cdr_inc_mpc, lt=lifetime, dr=discount/100) # [€/MWh]
        
    def emissions(self, el_ems, bg_ems, carbon):
        """
        Calculates operational emissions and negative and/or avoided emissions.

        Parameters
        ----------
        el_ems : TYPE
            DESCRIPTION.
        bg_ems : TYPE
            DESCRIPTION.
        carbon : TYPE
            DESCRIPTION.

        Returns
        -------
        None.

        """
        self.prod_ems_tot = ((self.bg_ch4_yr * bg_ems / 1000) + (self.el_yr * el_ems / 1000) + (carbon.co2_ems*self.upgr.co2_cap_yr) + (carbon.mpc_ems*self.mpc_yr)) # [kgCO2eq/yr]
        self.prod_nci_tot = (self.prod_ems_tot - ((1-carbon.co2_chain_leakage)*self.upgr.co2_cap_yr) - ((1-carbon.mpc_chain_leakage)*self.mpc_yr*44/12)) # [kgCO2eq/yr]
        self.cdr_bio_ems_tot = (self.upgr.co2_cap_yr*carbon.co2_chain_leakage) + (self.mpc_yr*carbon.mpc_chain_leakage*44/12) # [kgCO2eq/yr]
        self.prod_ems = self.prod_ems_tot / (self.gas_yr*33.3/1000) # [kgCO2eq/MWh]
        self.prod_nci = self.prod_nci_tot / (self.gas_yr*33.3/1000) # [kgCO2eq/MWh]
        self.cdr_bio_ems = self.cdr_bio_ems_tot / (self.gas_yr*33.3/1000) # [kgCO2eq/MWh]
        
       
""" DISTRIBUTION CLASSES """ 
 
      
class Road():
    """
    Description...
    """
    
    def __init__(self, tech, dist, time):
        """
        Creating instance of road distribution class for a specific gas phase.
        
        Comments:
            - Should add gas storages as well!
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
                self.capex_cost_ch4 = 7500 # [€/(kgCH4/h)]
                self.capex_ref_ch4 = 1000 # [kgCH4/h]
                self.sf_ch4 = 0.8
                self.opex_fix_ch4 = 3 # [% of CAPEX]
                self.el_dem_ch4 = 0.8 # [kWh/kgCH4]
                if self.dist == 'srt': # Short distance (50 km)
                    self.road_cost_ch4 = 10 # [€/tLCH4]
                elif self.dist == 'lng': # Long distance (300 km)
                    self.road_cost_ch4 = 40 # [€/tLCH4]
                elif self.dist != 'srt' and self.dist != 'lng' and self.dist != 'ons':
                    print(f"{dist} is not a valid distance for road distribution.")
                    return
                # Hydrogen
                self.capex_cost_h2 = 80000 # [€/(kgH2/h)]
                self.capex_ref_h2 = 1000 # [kgH2/h]
                self.sf_h2 = 0.8
                self.opex_fix_h2 = 3 # [% of CAPEX]
                self.el_dem_h2 = 10 # [kWh/kgH2]
                if self.dist == 'srt': # Short distance (50 km)
                    self.road_cost_h2 = 60 # [€/tLH2]
                elif self.dist == 'lng': # Long distance (300 km)
                    self.road_cost_h2 = 230 # [€/tLH2]
                elif self.dist != 'srt' and self.dist != 'lng' and self.dist != 'ons':
                    print(f"{self.dist} is not a valid distance for road distribution.")
                    return
            elif time == 'lt':
                # Methane
                self.capex_cost_ch4 = 7500 # [€/(kgCH4/h)]
                self.capex_ref_ch4 = 1000 # [kgCH4/h]
                self.sf_ch4 = 0.8
                self.opex_fix_ch4 = 3 # [% of CAPEX]
                self.el_dem_ch4 = 0.8 # [kWh/kgCH4]
                if self.dist == 'srt': # Short distance (50 km)
                    self.road_cost_ch4 = 10 # [€/tLCH4]
                elif self.dist == 'lng': # Long distance (300 km)
                    self.road_cost_ch4 = 40 # [€/tLCH4]
                elif self.dist != 'srt' and self.dist != 'lng' and self.dist != 'ons':
                    print(f"{self.dist} is not a valid distance for road distribution.")
                    return
                # Hydrogen
                self.capex_cost_h2 = 80000 # [€/(kgH2/h)]
                self.capex_ref_h2 = 1000 # [kgH2/h]
                self.sf_h2 = 0.8
                self.opex_fix_h2 = 3 # [% of CAPEX]
                self.el_dem_h2 = 10 # [kWh/kgH2]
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
                self.capex_cost_ch4 = 30000 # [€/kW]
                self.capex_ref_ch4 = 1 # [kW]
                self.sf_ch4 = 0.5
                self.opex_fix_ch4 = 5 # [% of CAPEX]
                self.el_dem_ch4 = 0 # [kWh/kgCH4] calculated in economics function
                if self.dist == 'srt': # Short distance (50 km)
                    self.road_cost_ch4 = 50 # [€/tCCH4]
                elif self.dist == 'lng': # Long distance (300 km)
                    self.road_cost_ch4 = 200 # [€/tCCH4]
                elif self.dist != 'srt' and self.dist != 'lng' and self.dist != 'ons':
                    print(f"{self.dist} is not a valid distance for road distribution.")
                    return
                # Hydrogen
                self.capex_cost_h2 = 60000 # [€/(kgH2/h)]
                self.capex_ref_h2 = 1 # [kgH2/h]
                self.sf_h2 = 0.5
                self.opex_fix_h2 = 5 # [% of CAPEX]
                self.el_dem_h2 = 0 # [kWh/kgH2] calculated in economics function
                if self.dist == 'srt': # Short distance (50 km)
                    self.road_cost_h2 = 360 # [€/tCH2]
                elif self.dist == 'lng': # Long distance (300 km)
                    self.road_cost_h2 = 1500 # [€/tCH2]
                elif self.dist != 'srt' and self.dist != 'lng' and self.dist != 'ons':
                    print(f"{self.dist} is not a valid distance for road distribution.")
                    return
            elif time =='lt':
                # Methane
                self.capex_cost_ch4 = 30000 # [€/kW]
                self.capex_ref_ch4 = 1 # [kW]
                self.sf_ch4 = 0.5
                self.opex_fix_ch4 = 5 # [% of CAPEX]
                self.el_dem_ch4 = 0 # [kWh/kgCH4] calculated in economics function
                if self.dist == 'srt': # Short distance (50 km)
                    self.road_cost_ch4 = 50 # [€/tCCH4]
                elif self.dist == 'lng': # Long distance (300 km)
                    self.road_cost_ch4 = 200 # [€/tCCH4]
                elif self.dist != 'srt' and self.dist != 'lng' and self.dist != 'ons':
                    print(f"{self.dist} is not a valid distance for road distribution.")
                    return
                # Hydrogen
                self.capex_cost_h2 = 60000 # [€/(kgH2/h)]
                self.capex_ref_h2 = 1 # [kgH2/h]
                self.sf_h2 = 0.5
                self.opex_fix_h2 = 5 # [% of CAPEX]
                self.el_dem_h2 = 0 # [kWh/kgH2] calculated in economics function
                if self.dist == 'srt': # Short distance (50 km)
                    self.road_cost_h2 = 360 # [€/tCH2]
                elif self.dist == 'lng': # Long distance (300 km)
                    self.road_cost_h2 = 1500 # [€/tCH2]
                elif self.dist != 'srt' and self.dist != 'lng' and self.dist != 'ons':
                    print(f"{self.dist} is not a valid distance for road distribution.")
                    return
            
        elif self.dist == 'ons':
            # Methane
            self.capex_cost_ch4 = 0 # [€/(kgCH4/h)]
            self.capex_ref_ch4 = 1000 # [kgCH4/h]
            self.sf_ch4 = 0.8
            self.opex_fix_ch4 = 0 # [% of CAPEX]
            self.el_dem_ch4 = 0 # [kWh/kgCH4]
            self.road_cost_ch4 = 0 # [€/tLCH4]
            # Hydrogen
            self.capex_cost_h2 = 0 # [€/(kgH2/h)]
            self.capex_ref_h2 = 1000 # [kgH2/h]
            self.sf_h2 = 0.8
            self.opex_fix_h2 = 0 # [% of CAPEX]
            self.el_dem_h2 = 0 # [kWh/kgH2]
            self.road_cost_h2 = 0 # [€/tLH2]
        else:
            print(f"{tech} is not a valid road distribution technology.")
            
                
    def economics(self, gas_type, mode, gas_hr, gas_yr, el_price, lifetime, discount):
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
        if gas_type == 'ch4':
            if self.tech == 'cmp' and self.dist != 'ons': # Compression
                self.n_gas = gas_hr * (1000 / 16) / 3600 # [mol/s]
                self.cmp_el = compression(n_gas=self.n_gas, p_out=250, p_in=1, N=4, k=1.3, Z=1, T_in=40, n_is=0.7, n_mot=0.95) # [kW]
                self.el_dem_ch4 = self.cmp_el / gas_hr # [kWh/kgCH4]
                self.capex = self.capex_cost_ch4 * self.capex_ref_ch4 * ((self.cmp_el/self.capex_ref_ch4)**self.sf_ch4) # [€]
            elif self.tech == 'liq' and self.dist != 'ons': # Liquefaction
                self.capex = self.capex_cost_ch4 * self.capex_ref_ch4 * ((gas_hr/self.capex_ref_ch4)**self.sf_ch4) # [€]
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
            self.dist_lcoe = kpi.lcoe(energy=gas_yr*13.9/1000, capex=self.capex, opex=self.opex_tot+self.dist_cost, income=0, lt=lifetime, dr=discount/100) # [€/MWh]
            self.dist_lcogas = kpi.lcoe(energy=gas_yr, capex=self.capex, opex=self.opex_tot+self.dist_cost, income=0, lt=lifetime, dr=discount/100) # [€/kg]
            # LCOE breakdown
            self.lcoe_tech = kpi.lcoe(energy=gas_yr*13.9/1000, capex=self.capex, opex=self.opex, income=0, lt=lifetime, dr=discount/100) # [€/MWh]
            self.lcoe_el = kpi.lcoe(energy=gas_yr*13.9/1000, capex=0, opex=self.el_cost, income=0, lt=lifetime, dr=discount/100) # [€/MWh]
            self.lcoe_dist = kpi.lcoe(energy=gas_yr*13.9/1000, capex=0, opex=self.dist_cost, income=0, lt=lifetime, dr=discount/100) # [€/MWh]
            
        elif gas_type == 'h2':
            if self.tech == 'cmp' and self.dist != 'ons': # Compression
                self.n_gas = gas_hr * (1000 / 2) / 3600 # [mol/s]
                self.cmp_el = compression(n_gas=self.n_gas, p_out=200, p_in=1, N=4, k=1.4, Z=1.2, T_in=40, n_is=0.7, n_mot=0.95) # [kW]
                self.el_dem_h2 = self.cmp_el / gas_hr # [kWh/kgh2]
                self.capex = self.capex_cost_h2 * self.capex_ref_h2 * ((self.cmp_el/self.capex_ref_h2)**self.sf_h2) # [€]
            elif self.tech == 'liq' and self.dist != 'ons': # Liquefaction
                self.capex = self.capex_cost_h2 * self.capex_ref_h2 * ((gas_hr/self.capex_ref_h2)**self.sf_h2) # [€]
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
            self.dist_lcoe = kpi.lcoe(energy=gas_yr*33.3/1000, capex=self.capex, opex=self.opex_tot+self.dist_cost, income=0, lt=lifetime, dr=discount/100) # [€/MWh]
            self.dist_lcogas = kpi.lcoe(energy=gas_yr, capex=self.capex, opex=self.opex_tot+self.dist_cost, income=0, lt=lifetime, dr=discount/100) # [€/kg]
            # LCOE breakdown
            self.lcoe_tech = kpi.lcoe(energy=gas_yr*33.3/1000, capex=self.capex, opex=self.opex, income=0, lt=lifetime, dr=discount/100) # [€/MWh]
            self.lcoe_el = kpi.lcoe(energy=gas_yr*33.3/1000, capex=0, opex=self.el_cost, income=0, lt=lifetime, dr=discount/100) # [€/MWh]
            self.lcoe_dist = kpi.lcoe(energy=gas_yr*33.3/1000, capex=0, opex=self.dist_cost, income=0, lt=lifetime, dr=discount/100) # [€/MWh]
            
    def emissions(self):
        """
        Calculating distribution climate impact.
        
        Comments:
            - Not yet defined
        """
        self.dist_nci = 0 # [kgCO2eq/MWh]
        
        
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
    ch4_p = 80 # [bar]
    h2_p = 80 # [bar]
    pipe_lifetime = 50 # [years]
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
        # Compression
        if time == 'st':
            # Methane
            self.capex_cost_cmp_ch4 = 30000 # [€/kW]
            self.capex_ref_cmp_ch4 = 1 # [kW]
            self.sf_cmp_ch4 = 0.5
            self.opex_fix_cmp_ch4 = 5 # [% of CAPEX]
            self.el_dem_cmp_ch4 = 0 # [kWh/kgCH4] calculated in economics function
            # Hydrogen
            self.capex_cost_cmp_h2 = 60000 # [€/(kgH2/h)]
            self.capex_ref_cmp_h2 = 1 # [kgH2/h]
            self.sf_cmp_h2 = 0.5
            self.opex_fix_cmp_h2 = 5 # [% of CAPEX]
            self.el_dem_cmp_h2 = 0 # [kWh/kgH2] calculated in economics function
        elif time == 'lt':
            # Methane
            self.capex_cost_cmp_ch4 = 30000 # [€/kW]
            self.capex_ref_cmp_ch4 = 1 # [kW]
            self.sf_cmp_ch4 = 0.5
            self.opex_fix_cmp_ch4 = 5 # [% of CAPEX]
            self.el_dem_cmp_ch4 = 0 # [kWh/kgCH4] calculated in economics function
            # Hydrogen
            self.capex_cost_cmp_h2 = 60000 # [€/(kgH2/h)]
            self.capex_ref_cmp_h2 = 1 # [kgH2/h]
            self.sf_cmp_h2 = 0.5
            self.opex_fix_cmp_h2 = 5 # [% of CAPEX]
            self.el_dem_cmp_h2 = 0 # [kWh/kgH2] calculated in economics function
            
        # Injection
        if time == 'st':
            # Methane
            self.inj_capex_ch4 = 300000 # [€]
            # Hydrogen
            self.inj_capex_h2 = 300000 # [€]
        elif time == 'lt':
            # Methane
            self.inj_capex_ch4 = 300000 # [€]
            # Hydrogen
            self.inj_capex_h2 = 300000 # [€]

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
            self.distance = 1 # [km]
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
        
    def economics(self, gas_type, mode, gas_hr, gas_yr, el_price, lifetime, discount):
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
        if gas_type == 'ch4': # Methane
            # Compression
            self.n_gas = gas_hr * (1000 / 16) / 3600 # [mol/s]
            self.cmp_el = compression(n_gas=self.n_gas, p_out=self.ch4_p, p_in=1, N=4, k=1.3, Z=1, T_in=40, n_is=0.7, n_mot=0.95) # [kW]
            self.el_dem_cmp = self.cmp_el / gas_hr # [kWh/kgCH4]
            self.capex_cmp = self.capex_cost_cmp_ch4 * self.capex_ref_cmp_ch4 * ((self.cmp_el/self.capex_ref_cmp_ch4)**self.sf_cmp_ch4) # [€]
            self.opex_cmp = self.capex_cmp * self.opex_fix_cmp_ch4 / 100 # [€/yr]
            if self.dist != 'ons':
                self.el_yr = self.el_dem_cmp * gas_yr # [kWh/yr]
            elif self.dist == 'ons':
                self.el_yr = 0 # [kWh/yr]
            self.el_cost = self.el_yr * el_price / 1000 # [€/yr]
            # Plant level costs
            self.grid_cost_cmp = kpi.lcoe(gas_yr*13.9/1000, self.capex_cmp, self.opex_cmp + self.el_cost, 0, self.cmp_lifetime, self.discount/100) # [€/MWh]
            self.grid_cost_inj = kpi.lcoe(gas_yr*13.9/1000, self.inj_capex_ch4, 0, 0, self.inj_lifetime, self.discount/100) # [€/MWh]
            # Pipeline cost
            self.grid_cost_pip = self.pipe_ch4_cost * gas_yr * self.distance / 1000 / (gas_yr*13.9/1000) # [€/MWh]
            # Total grid cost
            self.dist_lcoe = self.grid_cost_cmp + self.grid_cost_inj + self.grid_cost_pip # [€/MWh]
            self.dist_lcogas = self.dist_lcoe * 13.9 / 1000 # [€/kgCH4]
        elif gas_type == 'h2': # Hydrogen
            # Compression
            self.n_gas = gas_hr * (1000 / 16) / 3600 # [mol/s]
            self.cmp_el = compression(n_gas=self.n_gas, p_out=self.h2_p, p_in=1, N=4, k=1.3, Z=1, T_in=40, n_is=0.7, n_mot=0.95) # [kW]
            self.el_dem_cmp = self.cmp_el / gas_hr # [kWh/kgH2]
            self.capex_cmp = self.capex_cost_cmp_h2 * self.capex_ref_cmp_h2 * ((self.cmp_el/self.capex_ref_cmp_h2)**self.sf_cmp_h2) # [€]
            self.opex_cmp = self.capex_cmp * self.opex_fix_cmp_h2 / 100 # [€/yr]
            if self.dist != 'ons':
                self.el_yr = self.el_dem_cmp * gas_yr # [kWh/yr]
            elif self.dist == 'ons':
                self.el_yr = 0 # [kWh/yr]
            self.el_cost = self.el_yr * el_price / 1000 # [€/yr]
            # Plant level costs
            self.grid_cost_cmp = kpi.lcoe(gas_yr*13.9/1000, self.capex_cmp, self.opex_cmp + self.el_cost, 0, self.cmp_lifetime, self.discount/100) # [€/MWh]
            self.grid_cost_inj = kpi.lcoe(gas_yr*13.9/1000, self.inj_capex_h2, 0, 0, self.inj_lifetime, self.discount/100) # [€/MWh]
            # Pipeline cost
            self.grid_cost_pip = self.pipe_h2_cost * gas_yr * self.distance / 1000 / (gas_yr*13.9/1000) # [€/MWh]
            # Total grid cost
            self.dist_lcoe = self.grid_cost_cmp + self.grid_cost_inj + self.grid_cost_pip # [€/MWh]
            self.dist_lcogas = self.dist_lcoe * 33.3 / 1000 # [€/kgCH4]
            
    def emissions(self):
        """
        Calculating distribution climate impact.
        
        Comments:
            - Not yet defined
        """
        self.dist_nci = 0 # [kgCO2eq/MWh]
        
        
""" END-USE CLASSES """
        
class Trucks():
    """
    Definition...
    
    Comments:
        - Is the payload the same for all vehicles?
        - Martin et al. (two papers) could be really good for this
    
    """  
    diesel_lhv = 10 # [kWh/l]
    h2_lhv = 33.3 # [kWh/kgH2]
    ch4_lhv = 13.9 # [kWh/kgCH4]
    
    def __init__(self, time, diesel_ems, gas_scen, cac_mode):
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
        self.diesel_ems = diesel_ems # [kgCO2eq/l]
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
            self.ch4_cons = 350 # [kWh/100km]
            self.h2_cons = 300 # [kWh/100km]
            # Truck
            self.ice_truck_capex = 120000 # [€]
            self.ch4_truck_capex = 180000 # [€]
            self.h2_truck_capex = 370000 # [€]
            self.ice_truck_opex = 2.5 # [%]
            self.ch4_truck_opex = 2.5 # [%]
            self.h2_truck_opex = 1.5 # [%]
            # HRS
            self.frs_capex = 2000000 # [€]
            self.mrs_capex = 4000000 # [€]
            self.hrs_capex = 6000000 # [€]
            self.frs_opex = 1.5 # [%]
            self.mrs_opex = 3 # [%]
            self.hrs_opex = 3 # [%]
            self.frs_uf = 1 
            self.mrs_uf = 0.8
            self.hrs_uf = 0.6
            self.frs_el = 0 # [kWh/kgH2]
            self.mrs_el = 2 # [kWh/kgH2]
            self.hrs_el = 5 # [kWh/kgH2]
        elif time == 'lt':
            # Fuel
            self.diesel_cons = 30 # [l/100km]
            self.diesel_price = 1 # [€/l]
            self.ch4_cons = 320 # [kWh/100km]
            self.h2_cons = 240 # [kWh/100km]
            # Truck
            self.ice_truck_capex = 130000 # [€]
            self.ch4_truck_capex = 150000 # [€]
            self.h2_truck_capex = 150000 # [€]
            self.ice_truck_opex = 2.5 # [%]
            self.ch4_truck_opex = 2.5 # [%]
            self.h2_truck_opex = 1.5 # [%]
            # HRS
            self.frs_capex = 2000000 # [€]
            self.mrs_capex = 2500000 # [€]
            self.hrs_capex = 3000000 # [€]
            self.frs_opex = 1.5 # [%]
            self.mrs_opex = 3 # [%]
            self.hrs_opex = 3 # [%]
            self.frs_uf = 1 
            self.mrs_uf = 1
            self.hrs_uf = 1
            self.frs_el = 0 # [kWh/kgH2]
            self.mrs_el = 2 # [kWh/kgH2]
            self.hrs_el = 4 # [kWh/kgH2]
        
        # Changes based on cac_mode and/or gas infrastructure
        if cac_mode == 'opex': # Set all CAPEX to zero
            self.ice_truck_capex = 0 # [€]
            self.ch4_truck_capex = 0 # [€]
            self.h2_truck_capex = 0 # [€]
            self.frs_capex = 0 # [€]
            self.mrs_capex = 0 # [€]
            self.hrs_capex = 0 # [€]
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
        
        
    def carbon_abatement(self, gas_type, alt_lcoe, alt_nci, bg_eff):
        """
        Calculating carbon abatement cost.
        
        Returns
        -------
        cac : float
            Carbon abatement cost [€/tCO2eq]
        
        """
        # Reference (diesel)
        # RS
        self.frs_opex_cost = self.frs_capex * self.frs_opex / 100 # [€/yr]
        self.frs_el_cost = 0 # [€/yr] (not implemented)
        self.diesel_rs_cost = kpi.lcoe(self.rs_fuel*1000000/self.diesel_lhv*self.frs_uf, self.frs_capex, self.frs_opex_cost+self.frs_el_cost, 0, self.rs_lifetime, self.discount/100) # [€/l]
        # Fuel
        self.diesel_cons_yr = self.diesel_cons * self.truck_distance / 100 # [l/yr]
        self.diesel_fuel_cost_yr = self.diesel_cons_yr * (self.diesel_price+self.diesel_rs_cost) # [€/yr]
        self.diesel_fuel_ems = self.diesel_cons_yr * self.diesel_ems # [kgCO2eq/yr]
        self.diesel_nci = self.diesel_fuel_ems / self.truck_distance # [kgCO2eq/km]
        # Total cost of ownership
        self.diesel_truck_opex_cost = self.ice_truck_capex * self.ice_truck_opex / 100 # [€/yr]
        self.diesel_truck_cost = kpi.lcoe(self.truck_distance, self.ice_truck_capex, self.diesel_fuel_cost_yr+self.diesel_truck_opex_cost, 0, self.truck_lifetime, self.discount/1000) # [€/km]
        # Alternatives
        if gas_type == 'ch4': # Methane
            # RS
            self.mrs_opex_cost = self.mrs_capex * self.mrs_opex / 100 # [€/yr]
            self.mrs_el_cost = 0 # [€/yr] (not implemented)
            self.ch4_rs_cost = kpi.lcoe(self.rs_fuel*1000*self.mrs_uf, self.mrs_capex, self.mrs_opex_cost+self.mrs_el_cost, 0, self.rs_lifetime, self.discount/100) # [€/MWhCH4]
            # Fuel
            # self.alt_fuel_cost = self.ch4_cons * alt_lcoe # [€/100km]
            # self.alt_fuel_nci = self.ch4_cons * alt_nci # [€/100km]
            self.ch4_cons_yr = self.ch4_cons * self.truck_distance / 100 / 1000 # [MWh/yr]
            self.ch4_fuel_cost_yr = self.ch4_cons_yr * (alt_lcoe+self.ch4_rs_cost) # [€/yr]
            self.ch4_fuel_ems = self.ch4_cons_yr * alt_nci # [kgCO2eq/yr]
            self.ch4_nci = self.ch4_fuel_ems / self.truck_distance # [kgCO2eq/km]
            # Total cost of ownership
            self.ch4_truck_opex_cost = self.ch4_truck_capex * self.ch4_truck_opex / 100 # [€/yr]
            self.ch4_truck_cost = kpi.lcoe(self.truck_distance, self.ch4_truck_capex, self.ch4_fuel_cost_yr+self.ch4_truck_opex_cost, 0, self.truck_lifetime, self.discount/100) # [€/km]
            # Difference
            self.d_cost = (self.ch4_truck_cost - self.diesel_truck_cost) # [€/km]
            self.d_ems = (self.diesel_nci - self.ch4_nci) / 1000 # [tCO2eq/km]
            self.d_cost_mwh = self.d_cost / (self.ch4_cons/100/1000) # [€/MWh]
            self.d_ems_mwh = self.d_ems / (self.ch4_cons/100/1000) # [tCO2eq/MWh]
            self.d_cost_bg = self.d_cost_mwh * bg_eff # [€/MWh biogas]
            self.d_ems_bg = self.d_ems_mwh * bg_eff # [tCO2eq/MWh biogas]
        elif gas_type == 'h2': # Hydrogen
            # RS
            self.hrs_opex_cost = self.hrs_capex * self.hrs_opex / 100 # [€/yr]
            self.hrs_el_cost = 0 # [€/yr] (not implemented)
            self.h2_rs_cost = kpi.lcoe(self.rs_fuel*1000*self.hrs_uf, self.hrs_capex, self.hrs_opex_cost+self.hrs_el_cost, 0, self.rs_lifetime, self.discount/100) # [€/MWhCH4]
            self.ucrf = (self.discount/100*((1+(self.discount/100))**self.rs_lifetime)) / (((1+(self.discount/100))**20)-1)
            self.h2_rs_cost2 = ((self.hrs_capex*self.ucrf) + self.hrs_opex_cost + self.hrs_el_cost) / (self.rs_fuel*1000*self.hrs_uf)
            # self.alt_fuel_cost = self.h2_cons * alt_lcoe # [€/100km]
            # self.alt_fuel_nci = self.h2_cons * alt_nci # [€/100km]
            self.h2_cons_yr = self.h2_cons * self.truck_distance / 100 / 1000 # [MWh/yr]
            self.h2_fuel_cost_yr = self.h2_cons_yr * (alt_lcoe+self.h2_rs_cost ) # [€/yr]
            self.h2_fuel_ems = self.h2_cons_yr * alt_nci # [kgCO2eq/yr]
            self.h2_nci = self.h2_fuel_ems / self.truck_distance # [kgCO2eq/km]
            # Total cost of ownership
            self.h2_truck_opex_cost = self.h2_truck_capex * self.h2_truck_opex / 100 # [€/yr]
            self.h2_truck_cost = kpi.lcoe(self.truck_distance, self.h2_truck_capex, self.h2_fuel_cost_yr+self.h2_truck_opex_cost, 0, self.truck_lifetime, self.discount/100) # [€/km]
            # Difference
            self.d_cost = (self.h2_truck_cost - self.diesel_truck_cost) # [€/km]
            self.d_ems = (self.diesel_nci - self.h2_nci) / 1000 # [tCO2eq/km]
            self.d_cost_mwh = self.d_cost / (self.h2_cons/100/1000) # [€/MWh]
            self.d_ems_mwh = self.d_ems / (self.h2_cons/100/1000) # [tCO2eq/MWh]
            self.d_cost_bg = self.d_cost_mwh * bg_eff # [€/MWh biogas]
            self.d_ems_bg = self.d_ems_mwh * bg_eff # [tCO2eq/MWh biogas]
        
        # Carbon abatement cost
        self.cac = self.d_cost / self.d_ems # [€/tCO2eq]
        self.cac_bg = self.cac * self.d_ems_bg # [€/MWh biogas]

        
class Steel():
    """
    Definition...
    
    Comments:
        - Currently based on values from Rosner et al., 2023, but these should be adapted to SE and future conditions!
            - E.g. by adapting electricity, carbon, and pelletizing emissions (maybe not, since it would not change the emission difference?)
            - Should heating be included, as industrial heating is a separate category?
        - What is the reference case? A new BF-BOF plant, or simply refurbishing of existing plants?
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
    
    # Changes based on cac_mode and/or gas infrastructure (Not implemented)
    # if cac_mode == 'opex':
        
    
    def __init__(self, gas_scen, cac_mode):
        """
        Creating instance of steel production end-use class.

        Parameters
        ----------
        None.

        Returns
        -------
        None.
        """
        
    def economics(self, gas_type):
        """
        Calculating end use costs.

        Returns
        -------
        None.
        """
        temp = 0 
        
    def carbon_abatement(self, gas_type, alt_lcoe, alt_nci, bg_eff):
        """
        Calculating carbon abatement cost.
        
        Returns
        -------
        cac : float
            Carbon abatement cost [€/tCO2eq]
        
        """    
        if gas_type == "ch4":
            self.alt_fuel_cost = self.ch4_cons * 13.9 * alt_lcoe / 1000 # [€/tSteel]
            self.alt_fuel_nci = self.ch4_cons * 13.9 * alt_nci / 1000 # [kgCO2eq/tSteel]
            self.alt_tot_cost = (self.alt_fuel_cost + self.cost_no_ch4) / (self.ch4_cons*13.9/1000) # [€/MWh]
            self.alt_tot_nci = (self.alt_fuel_nci + self.ems_no_ch4) / (self.ch4_cons*13.9*1000/1000) # [tCO2eq/MWh]
            self.d_cost = (self.alt_tot_cost - self.ref_cost)  / (self.ch4_cons*13.9/1000) # [€/MWh]
            self.d_ems = (self.ref_ems - self.alt_tot_nci) / (self.ch4_cons*13.9*1000/1000) # [kgCO2eq/MWh]
            self.d_cost_mwh = self.d_cost # [€/MWh]
            self.d_ems_mwh = self.d_ems # [kgCO2eq/MWh]
            self.d_cost_bg = self.d_cost_mwh * bg_eff # [€/MWh biogas]
            self.d_ems_bg = self.d_ems_mwh * bg_eff # [tCO2eq/MWh biogas]
        elif gas_type == "h2":
            self.alt_fuel_cost = self.h2_cons * 33.3 * alt_lcoe / 1000 # [€/tSteel]
            self.alt_fuel_nci = self.h2_cons* 33.3 * alt_nci / 1000 # [kgCO2eq/tSteel]
            self.alt_tot_cost = self.alt_fuel_cost + self.cost_no_h2 # [€/tSteel]
            self.alt_tot_nci = self.alt_fuel_nci + self.ems_no_h2# [kgCO2eq/tSteel]
            self.d_cost = (self.alt_tot_cost - self.ref_cost)  / (self.h2_cons*33.3/1000) # [€/MWh]
            self.d_ems = (self.ref_ems - self.alt_tot_nci) / (self.h2_cons*33.3*1000/1000) # [kgCO2eq/MWh]
            self.d_cost_mwh = self.d_cost # [€/MWh]
            self.d_ems_mwh = self.d_ems # [kgCO2eq/MWh]
            self.d_cost_bg = self.d_cost_mwh * bg_eff # [€/MWh biogas]
            self.d_ems_bg = self.d_ems_mwh * bg_eff # [tCO2eq/MWh biogas]
        
        # Carbon abatement cost
        self.cac = self.d_cost / self.d_ems # [€/tCO2eq]
        self.cac_bg = self.cac * self.d_ems_bg # [€/MWh biogas]


class Ammonia():
    """
    Definition...
    """
    # Attibutes
    lifetime = 25 # [years]
    discount = 8 # [%]
    ng_cost = 30 # [€/MWh]
    ng_ems = 200 # [kgCO2/MWh]
    
    def __init__(self, time, elec, gas_scen, cac_mode):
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
        if time == 'st':
            # Methane
            self.capex_ch4 = 1400 # [€/(tNH3/yr)]
            self.opex_fix_ch4 = 2.5 # [%]
            self.el_cons_ch4 = 83 # [kWh/tNH3]
            self.ch4_cons = 11 # [MWh/tNH3]
            # Hydrogen
            self.capex_h2 = 750 # [€/(tNH3/yr)]
            self.opex_fix_h2 = 3 # [%]
            self.el_cons_h2 = 650 # [kWh/tNH3]
            self.h2_cons = 6.3 # [MWh/tNH3]
        elif time == 'lt':
            # Methane
            self.capex_ch4 = 1400 # [€/(tNH3/yr)]
            self.opex_fix_ch4 = 2.5 # [%]
            self.el_cons_ch4 = 83 # [kWh/tNH3]
            self.ch4_cons = 8.9 # [MWh/tNH3]
            # Hydrogen
            self.capex_h2 = 750 # [€/(tNH3/yr)]
            self.opex_fix_h2 = 3 # [%]
            self.el_cons_h2 = 650 # [kWh/tNH3]
            self.h2_cons = 6.3 # [MWh/tNH3]
            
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
        
    def carbon_abatement(self, gas_type, alt_lcoe, alt_nci, bg_eff):
        """
        Calculating carbon abatement cost.
        
        Returns
        -------
        cac : float
            Carbon abatement cost [€/tCO2eq]
        
        """
        # Reference system (methane-based)
        # Cost
        self.capex_cost = self.capex_ch4 * self.nh3_cap # [€]
        self.opex_cost = self.capex_cost * self.opex_fix_ch4 / 100 # [€/yr]
        self.el_cost = self.el_cons_ch4 * self.nh3_cap * self.el_price / 1000 # [€/yr]
        self.fuel_cost = self.ch4_cons * self.nh3_cap * self.ng_cost # [€/yr]
        self.ref_cost = kpi.lcoe(self.nh3_cap, self.capex_cost, self.opex_cost+self.el_cost+self.fuel_cost, 0, self.lifetime, self.discount/100) # [€/tNH3]
        # Emissions
        self.el_emissions = self.el_cons_ch4 * self.nh3_cap * self.el_ems / 1000000 # [tCO2/yr]
        self.fuel_emissions = self.ch4_cons * self.nh3_cap * self.ng_ems / 1000 # [tCO2/yr]
        self.ref_emissions = (self.el_emissions + self.fuel_emissions) / self.nh3_cap # [tCO2/yr]
        if gas_type == 'ch4':
            # Cost
            self.capex_cost = self.capex_ch4 * self.nh3_cap # [€]
            self.opex_cost = self.capex_cost * self.opex_fix_ch4 / 100 # [€/yr]
            self.el_cost = self.el_cons_ch4 * self.nh3_cap * self.el_price / 1000 # [€/yr]
            self.fuel_cost = self.ch4_cons * self.nh3_cap * alt_lcoe # [€/yr]
            self.ch4_cost = kpi.lcoe(self.nh3_cap, self.capex_cost, self.opex_cost+self.el_cost+self.fuel_cost, 0, self.lifetime, self.discount/100) # [€/tNH3]
            # Emissions
            self.el_emissions = self.el_cons_ch4 * self.nh3_cap * self.el_ems / 1000000 # [tCO2/yr]
            self.bio_emissions = self.ng_ems * self.nh3_cap / 1000 # [tCO2/yr]
            self.fuel_emissions = self.ch4_cons * self.nh3_cap * alt_nci / 1000 # [tCO2/yr]
            self.ch4_emissions = (self.el_emissions + self.fuel_emissions) / self.nh3_cap # [tCO2/yr]
            # Difference
            self.d_cost = (self.ch4_cost - self.ref_cost) # [€/tNH3]
            self.d_ems = (self.ref_emissions - self.ch4_emissions) # [tCO2eq/tNH3]
            self.d_cost_mwh = self.d_cost / self.ch4_cons # [€/MWh]
            self.d_ems_mwh = self.d_ems / self.ch4_cons # [tCO2eq/MWh]
            self.d_cost_bg = self.d_cost_mwh * bg_eff # [€/MWh biogas]
            self.d_ems_bg = self.d_ems_mwh * bg_eff # [tCO2eq/MWh biogas]
        if gas_type == 'h2':
            # Cost
            self.capex_cost = self.capex_h2 * self.nh3_cap # [€]
            self.opex_cost = self.capex_cost * self.opex_fix_h2 / 100 # [€/yr]
            self.el_cost = self.el_cons_h2 * self.nh3_cap * self.el_price / 1000 # [€/yr]
            self.fuel_cost = self.h2_cons * self.nh3_cap * alt_lcoe # [€/yr]
            self.h2_cost = kpi.lcoe(self.nh3_cap, self.capex_cost, self.opex_cost+self.el_cost+self.fuel_cost, 0, self.lifetime, self.discount/100) # [€/tNH3]
            # Emissions
            self.el_emissions = self.el_cons_h2 * self.nh3_cap * self.el_ems / 1000000 # [tCO2/yr]
            self.bio_emissions = self.ng_ems * self.nh3_cap / 1000 # [tCO2/yr]
            self.fuel_emissions = self.h2_cons * self.nh3_cap * alt_nci / 1000 # [tCO2/yr]
            self.h2_emissions = (self.el_emissions + self.fuel_emissions) / self.nh3_cap # [tCO2/yr]
            # Difference
            self.d_cost = (self.h2_cost - self.ref_cost) # [€/tNH3]
            self.d_ems = (self.ref_emissions - self.h2_emissions) # [tCO2eq/tNH3]
            self.d_cost_mwh = self.d_cost / self.h2_cons # [€/MWh]
            self.d_ems_mwh = self.d_ems / self.h2_cons # [tCO2eq/MWh]
            self.d_cost_bg = self.d_cost_mwh * bg_eff # [€/MWh biogas]
            self.d_ems_bg = self.d_ems_mwh * bg_eff # [tCO2eq/MWh biogas]
            
        # Carbon abatement cost
        self.cac = self.d_cost / self.d_ems # [€/tCO2]
        self.cac_bg = self.cac * self.d_ems_bg # [€/MWh biogas]


class Methanol():
    """
    Definition...
    """
    # Attibutes
    lifetime = 25 # [years]
    discount = 8 # [%]
    ng_cost = 30 # [€/MWh]
    ng_ems = 200 # [kgCO2/MWh]
    
    def __init__(self, time, elec, dac, gas_scen, cac_mode):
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
        if time == 'st':
            # Methane
            self.capex_ch4 = 300 # [€/(tMeOH/yr)]
            self.opex_fix_ch4 = 2.5 # [%]
            self.el_cons_ch4 = 83 # [kWh/tMeOH]
            self.ch4_cons = 9.4 # [MWh/tMeOH]
            # Hydrogen
            self.capex_h2 = 320 # [€/(tMeOH/yr)]
            self.opex_fix_h2 = 1.5 # [%]
            self.el_cons_h2 = 754 # [kWh/tMeOH]
            self.h2_cons = 6.9 # [MWh/tMeOH]
            self.co2_cons = self.h2_cons * 1000 / 33.3 / 2.02 / 3 * 44.01 # [kgCO2/tMeOH]
        elif time == 'lt':
            # Methane
            self.capex_ch4 = 300 # [€/(tMeOH/yr)]
            self.opex_fix_ch4 = 2.5 # [%]
            self.el_cons_ch4 = 83 # [kWh/tMeOH]
            self.ch4_cons = 8.7 # [MWh/tMeOH]
            # Hydrogen
            self.capex_h2 = 155 # [€/(tMeOH/yr)]
            self.opex_fix_h2 = 1.5 # [%]
            self.el_cons_h2 = 754 # [kWh/tMeOH]
            self.h2_cons = 6.7 # [MWh/tMeOH]
            self.co2_cons = self.h2_cons * 1000 / 33.3 / 2.02 / 3 * 44.01 # [kgCO2/tMeOH]
            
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
        
    def carbon_abatement(self, gas_type, alt_lcoe, alt_nci, bg_eff):
        """
        Calculating carbon abatement cost.
        
        Returns
        -------
        cac : float
            Carbon abatement cost [€/tCO2eq]
        
        """
        self.meoh_cap = 100000 # [tMeOH/yr]
        # Reference system
        # Cost
        self.capex_cost = self.capex_ch4 * self.meoh_cap # [€]
        self.opex_cost = self.capex_cost * self.opex_fix_ch4 / 100 # [€/yr]
        self.el_cost = self.el_cons_ch4 * self.meoh_cap * self.el_price / 1000 # [€/yr]
        self.fuel_cost = self.ch4_cons * self.meoh_cap * self.ng_cost # [€/yr]
        self.ref_cost = kpi.lcoe(self.meoh_cap, self.capex_cost, self.opex_cost+self.el_cost+self.fuel_cost, 0, self.lifetime, self.discount/100) # [€/tMeOH]
        # Emissions
        self.el_emissions = self.el_cons_ch4 * self.meoh_cap * self.el_ems / 1000000 # [tCO2/yr]
        self.fuel_emissions = self.ch4_cons * self.meoh_cap * self.ng_ems / 1000 # [tCO2/yr]
        self.ref_emissions = (self.el_emissions + self.fuel_emissions) / self.meoh_cap # [tCO2/yr]
        if gas_type == 'ch4':
            # Cost
            self.capex_cost = self.capex_ch4 * self.meoh_cap # [€]
            self.opex_cost = self.capex_cost * self.opex_fix_ch4 / 100 # [€/yr]
            self.el_cost = self.el_cons_ch4 * self.meoh_cap * self.el_price / 1000 # [€/yr]
            self.fuel_cost = self.ch4_cons * self.meoh_cap * alt_lcoe # [€/yr]
            self.ch4_cost = kpi.lcoe(self.meoh_cap, self.capex_cost, self.opex_cost+self.el_cost+self.fuel_cost, 0, self.lifetime, self.discount/100) # [€/tMeOH]
            # Emissions
            self.el_emissions = self.el_cons_ch4 * self.meoh_cap * self.el_ems / 1000000 # [tCO2/yr]
            self.bio_emissions = self.ng_ems * self.meoh_cap / 1000 # [tCO2/yr]
            self.fuel_emissions = self.ch4_cons * self.meoh_cap * alt_nci / 1000 # [tCO2/yr]
            self.ch4_emissions = (self.el_emissions + self.fuel_emissions) / self.meoh_cap # [tCO2/yr]
            # Difference
            self.d_cost = (self.ch4_cost - self.ref_cost) # [€/tMeOH]
            self.d_ems = (self.ref_emissions - self.ch4_emissions) # [tCO2eq/tMeOH]
            self.d_cost_mwh = self.d_cost / self.ch4_cons # [€/MWh]
            self.d_ems_mwh = self.d_ems / self.ch4_cons # [tCO2eq/MWh]
            self.d_cost_bg = self.d_cost_mwh * bg_eff # [€/MWh biogas]
            self.d_ems_bg = self.d_ems_mwh * bg_eff # [tCO2eq/MWh biogas]
        elif gas_type == 'h2':
            # Cost
            self.capex_cost = self.capex_h2 * self.meoh_cap # [€]
            self.opex_cost = self.capex_cost * self.opex_fix_h2 / 100 # [€/yr]
            self.el_cost = self.el_cons_h2 * self.meoh_cap * self.el_price / 1000 # [€/yr]
            self.fuel_cost = self.h2_cons * self.meoh_cap * alt_lcoe # [€/yr]
            self.co2_cost = self.co2_cons * self.meoh_cap * self.dac.cost / 1000 # [€/yr]
            self.h2_cost = kpi.lcoe(self.meoh_cap, self.capex_cost, self.opex_cost+self.el_cost+self.fuel_cost+self.co2_cost, 0, self.lifetime, self.discount/100) # [€/tMeOH]
            # Emissions
            self.el_emissions = self.el_cons_h2 * self.meoh_cap * self.el_ems / 1000000 # [tCO2/yr]
            self.bio_emissions = self.ng_ems * self.meoh_cap / 1000 # [tCO2/yr]
            self.fuel_emissions = self.h2_cons * self.meoh_cap * alt_nci / 1000 # [tCO2/yr]
            self.h2_emissions = (self.el_emissions + self.fuel_emissions) / self.meoh_cap # [tCO2/tMeOH]
            # Difference
            self.d_cost = (self.h2_cost - self.ref_cost) # [€/tMeOH]
            self.d_ems = (self.ref_emissions - self.h2_emissions) # [tCO2eq/tMeOH]
            self.d_cost_mwh = self.d_cost / self.h2_cons # [€/MWh]
            self.d_ems_mwh = self.d_ems / self.h2_cons # [tCO2eq/MWh]
            self.d_cost_bg = self.d_cost_mwh * bg_eff # [€/MWh biogas]
            self.d_ems_bg = self.d_ems_mwh * bg_eff # [tCO2eq/MWh biogas]
            
        # Carbon abatement cost
        self.cac = self.d_cost / self.d_ems # [€/tCO2]
        self.cac_bg = self.cac * self.d_ems_bg # [€/MWh biogas]
        
        
class Power():
    """
    Definition...
    
    Comments:
        - Should implement gas storage, since it will add extra cost to the H2 case!
    """
    # Attributes
    lifetime = 35 # [years]
    discount = 8 # [%]
    ng_cost = 30 # [€/MWh]
    ng_ems = 200 # [kgCO2/MWh]
    gt_flh = 1000 # [hrs/yr]
    
    def __init__(self, time, gas_scen, cac_mode):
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
        
        if time == 'st':
            # Methane
            self.capex_ch4 = 475 # [€/kWel]
            self.opex_fix_ch4 = 7 # [%]
            self.ch4_eff = 0.43
            # Hydrogen
            self.capex_h2 = 523 # [€/kWel]
            self.opex_fix_h2 = 7 # [%]
            self.h2_eff = 0.43
        elif time == 'lt':
            # Methane
            self.capex_ch4 = 475 # [€/kWel]
            self.opex_fix_ch4 = 7 # [%]
            self.ch4_eff = 0.45
            # Hydrogen
            self.capex_h2 = 523 # [€/kWel]
            self.opex_fix_h2 = 7 # [%]
            self.h2_eff = 0.45
            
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
        
    def carbon_abatement(self, gas_type, alt_lcoe, alt_nci, bg_eff):
        """
        Calculating carbon abatement cost.
        
        Returns
        -------
        cac : float
            Carbon abatement cost [€/tCO2eq]
        
        """
        self.el_cap = 10 # [MWel]
        # Reference system (what should this be? Currently assuming fossil gas-fired OCGT)
        # Cost
        self.capex_cost = self.capex_ch4 * self.el_cap * 1000 # [€]
        self.opex_cost = self.capex_cost * self.opex_fix_ch4 / 100 # [€/yr]
        self.fuel_cons = self.el_cap * self.gt_flh / self.ch4_eff # [MWh/yr]
        self.fuel_cost = self.fuel_cons * self.ng_cost # [€/yr]
        self.ref_cost = kpi.lcoe(self.el_cap*self.gt_flh, self.capex_cost, self.opex_cost+self.fuel_cost, 0, self.lifetime, self.discount/100) # [€/MWhel]
        # Emissions
        self.ref_emissions = self.fuel_cons * self.ng_ems / (1000*self.el_cap*self.gt_flh) # [tCO2eq/MWhel]
        if gas_type == 'ch4':
            self.capex_cost = self.capex_ch4 * self.el_cap * 1000 # [€]
            self.opex_cost = self.capex_cost * self.opex_fix_ch4 / 100 # [€/yr]
            self.fuel_cons = self.el_cap * self.gt_flh / self.ch4_eff # [MWh/yr]
            self.fuel_cost = self.fuel_cons * alt_lcoe # [€/yr]
            self.ch4_cost = kpi.lcoe(self.el_cap*self.gt_flh, self.capex_cost, self.opex_cost+self.fuel_cost, 0, self.lifetime, self.discount/100) # [€/MWhel]
            # Emissions
            self.ch4_emissions = self.fuel_cons * alt_nci / (1000*self.el_cap*self.gt_flh) # [tCO2eq/MWhel]
            # Difference
            self.d_cost = (self.ch4_cost - self.ref_cost) # [€/MWhel]
            self.d_ems = (self.ref_emissions - self.ch4_emissions) # [tCO2eq/MWhel]
            self.d_cost_mwh = self.d_cost * self.ch4_eff # [€/MWh]
            self.d_ems_mwh = self.d_ems * self.ch4_eff # [tCO2eq/MWh]
            self.d_cost_bg = self.d_cost_mwh * bg_eff # [€/MWh biogas]
            self.d_ems_bg = self.d_ems_mwh * bg_eff # [tCO2eq/MWh biogas]
        elif gas_type == 'h2':
            self.capex_cost = self.capex_h2 * self.el_cap * 1000 # [€]
            self.opex_cost = self.capex_cost * self.opex_fix_h2 / 100 # [€/yr]
            self.fuel_cons = self.el_cap * self.gt_flh / self.h2_eff # [MWh/yr]
            self.fuel_cost = self.fuel_cons * alt_lcoe # [€/yr]
            self.h2_cost = kpi.lcoe(self.el_cap*self.gt_flh, self.capex_cost, self.opex_cost+self.fuel_cost, 0, self.lifetime, self.discount/100) # [€/MWhel]
            # Emissions
            self.h2_emissions = self.fuel_cons * alt_nci / (1000*self.el_cap*self.gt_flh) # [tCO2eq/MWhel]
            # Difference
            self.d_cost = (self.h2_cost - self.ref_cost) # [€/MWhel]
            self.d_ems = (self.ref_emissions - self.h2_emissions) # [tCO2eq/MWhel]
            self.d_cost_mwh = self.d_cost * self.h2_eff # [€/MWh]
            self.d_ems_mwh = self.d_ems * self.h2_eff # [tCO2eq/MWh]
            self.d_cost_bg = self.d_cost_mwh * bg_eff # [€/MWh biogas]
            self.d_ems_bg = self.d_ems_mwh * bg_eff # [tCO2eq/MWh biogas]
            
        # Carbon abatement cost
        self.cac = self.d_cost / self.d_ems # [€/tCO2]
        self.cac_bg = self.cac * self.d_ems_bg # [€/MWh biogas]
            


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








