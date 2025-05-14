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
    
    
    def __init__(self, tech):
        """
        Creating instance of upgrading class for a specific technology type.

        Parameters
        ----------
        tech : str
            Upgrading technology type, amine scrubbing (as) or membrane (me)

        Returns
        -------
        None.

        """
        self.gas_type = 'ch4'
        if tech == "as":
            self.co2_cap_rate = 0.99
            self.el_dem = 0.1 # [kWh/Nm3]
            self.heat_dem = 0.5 # [kWh/Nm3]
            self.capex_cost = 2500 # [€/(Nm3/h)]
            self.capex_ref = 1500 # [Nm3/h]
            self.sf = 0.5
            self.opex_fix = 5 # [% of CAPEX]
        elif tech == "me":
            self.co2_cap_rate = 0.98
            self.el_dem = 0.3 # [kWh/Nm3]
            self.heat_dem = 0 # [kWh/Nm3]
            self.capex_cost = 2500 # [€/(Nm3/h)]
            self.capex_ref = 1500 # [Nm3/h]
            self.sf = 0.5
            self.opex_fix = 5 # [% of CAPEX]
        else:
            print(f"{tech} is not a valid upgrading technology.")
            return
        
    def operation(self, flh, bg_flh, bg_size, bg_ch4_hr, bg_co2_hr):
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
        self.flh = flh
        self.bg_flh = bg_flh
        self.bg_size = bg_size
        self.bg_ch4_hr = bg_ch4_hr
        self.bg_ch4_yr = bg_ch4_hr * flh * 16 / 1000
        self.bg_co2_hr = bg_co2_hr
        # Calculations
        self.gas_hr = (bg_flh/flh) * bg_ch4_hr * 16 / 1000 # [kg/h]
        self.gas_yr = bg_ch4_hr * flh * 16 / 1000 # [kg/yr]
        self.co2_cap_hr = (bg_flh/flh) * bg_co2_hr * self.co2_cap_rate * 44 / 1000 # [kg/h]
        self.co2_ems_bio_hr = ((bg_flh/flh) * bg_co2_hr * 44 / 1000) - self.co2_cap_hr # [kg/h]
        self.co2_cap_yr = bg_co2_hr * flh * 44 * self.co2_cap_rate / 1000 # [kg/yr]
        self.co2_ems_bio_yr = (bg_co2_hr * flh * 44 / 1000) - self.co2_cap_yr # [kg/yr]
        self.el_hr = bg_size * (bg_flh/flh) * self.el_dem # [kW]
        self.el_yr = self.el_hr * flh # [kWh/yr]
        
    def economics(self, el_price, bg_price, bg_st_days, bg_st_capex_cost, bg_st_opex_fix, lifetime, discount, carbon):
        """
        Calculating technology costs.

        Parameters
        ----------
        el_price : TYPE
            DESCRIPTION.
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
        self.el_cost = self.el_yr * el_price / 1000 # [€/yr]
        self.opex_tot = self.opex + self.el_cost # [€/yr]
        # Biogas
        self.bg_cost = self.bg_ch4_yr * 13.9 * bg_price / 1000 # [€/yr]
        self.bg_st_capex = bg_st_capex_cost * bg_st_days * 24 * self.bg_ch4_hr * 16 / 1000000 # [€] Biogas storage CAPEX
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
    
     
    def __init__(self, tech, co2, elz):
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
        # Technology parameters
        self.gas_type = 'ch4'
        if tech == 'bio':
            self.eff = 0.99 # [CO2 conversion]
            self.capex_cost = 800 # [€/kWth]
            self.capex_ref = 5000 # [kWth]
            self.sf = 0.7
            self.opex_fix = 3 # [% of CAPEX]
            self.el_dem = 0.5 # [kWh/Nm3CH4]
            self.heat_dem = 0 # [kWh/Nm3CH4]
        elif tech == 'cat':
            self.eff = 0.99 # [CO2 conversion]
            self.capex_cost = 600 # [€/kWth]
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
            self.co2_cost = 100 # [€/tCO2]
            # Need to find more accurate data/model this
        else:
            print(f"{co2} is not a valid CO2 source.")
            return
            
        # Electrolyzer
        self.elz = Electrolysis(elz)
        
    def operation(self, flh, bg_flh, bg_size, bg_ch4_hr, bg_co2_hr):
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
        self.flh = flh
        self.bg_flh = bg_flh
        self.bg_size = bg_size
        self.bg_ch4_hr = bg_ch4_hr
        self.bg_ch4_yr = bg_ch4_hr * flh * 16 / 1000
        self.bg_co2_hr = bg_co2_hr
        # Calculations
        self.ch4_meth_hr = (bg_flh/flh) * bg_co2_hr * self.eff * 16 / 1000 # [kg/h]
        self.ch4_meth_yr = self.ch4_meth_hr * flh # [kg/yr]
        self.gas_hr = self.ch4_meth_hr + ((bg_flh/flh)* bg_ch4_hr * 16 / 1000) # [kg/h]
        self.gas_yr = self.gas_hr * flh # [kg/yr]
        self.reac_el_hr = self.el_dem * self.ch4_meth_hr * 1000 / 16 * 0.0224 # [kW]
        self.reac_el_yr = self.reac_el_hr * flh # [kWh/yr]
        # Electrolyzer operation
        self.elz.operation(flh, bg_flh, bg_size, bg_ch4_hr, bg_co2_hr*self.eff)
        # Sum
        self.el_hr = self.elz.el_hr + self.reac_el_hr # [kW]
        self.el_yr = self.elz.el_yr + self.reac_el_yr # [kW]
           
    def economics(self, el_price, bg_price, bg_st_days, bg_st_capex_cost, bg_st_opex_fix, lifetime, discount, carbon):
        """
        Calculating technology costs.

        Parameters
        ----------
        el_price : TYPE
            DESCRIPTION.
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
        self.reac_capex = (self.bg_flh/self.flh) * self.capex_ref * self.capex_cost * ((self.ch4_meth_hr*13.9/self.capex_ref)**self.sf) # [€]
        self.reac_opex = self.reac_capex * self.opex_fix / 100 # [€/yr]
        self.reac_el_cost = self.reac_el_yr * el_price / 1000 # [€/yr]
        self.reac_opex_tot = self.reac_opex + self.reac_el_cost # [€/yr]
        # Electrolyzer
        self.elz.economics(el_price, bg_price, bg_st_days, bg_st_capex_cost, bg_st_opex_fix, lifetime, discount, carbon)
        # Biogas
        self.bg_cost = self.bg_ch4_yr * 13.9 * bg_price / 1000 # [€/yr]
        self.bg_st_capex = bg_st_capex_cost * bg_st_days * 24 * self.bg_ch4_hr * 16 / 1000000 # [€] Biogas storage CAPEX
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
    
    
    def __init__(self, tech):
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
        if tech == 'pem':
            self.eff = 0.65 # [LHV]
            self.capex_cost = 1200 # [€/kWel]
            self.capex_ref = 5000 # [kW]
            self.sf = 0.8
            self.opex_fix = 3 # [% of CAPEX]
        elif tech == 'alk':
            self.eff = 0.60 # [LHV]
            self.capex_cost = 800 # [€/kWel]
            self.capex_ref = 5000 # [kW]
            self.sf = 0.8
            self.opex_fix = 3 # [% of CAPEX]
        else:
            print(f"{tech} is not a valid electrolyzer technology.")
            return
        
    def operation(self, flh, bg_flh, bg_size, bg_ch4_hr, bg_co2_hr):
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
        self.flh = flh
        self.bg_flh = bg_flh
        self.bg_size = bg_size
        self.bg_ch4_hr = bg_ch4_hr
        self.bg_co2_hr = bg_co2_hr
        # Calculations
        self.gas_hr = (bg_flh/flh) * bg_co2_hr * 4 * 2 / 1000 # [kg/h]
        self.gas_yr = self.gas_hr * flh # [kg/yr]
        self.el_hr = self.gas_hr * 33.3 / self.eff # [kW]
        self.el_yr = self.el_hr * flh # [kWh/yr]
        
    def economics(self, el_price, bg_price, h2_st_days, h2_st_capex_cost, h2_st_opex_fix, lifetime, discount, carbon):
        """
        Calculating technology costs.

        Parameters
        ----------
        el_price : TYPE
            DESCRIPTION.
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
        self.capex = (self.bg_flh/self.flh) * self.capex_ref * self.capex_cost * ((self.el_hr/self.capex_ref)**self.sf) # [€]
        self.opex = self.capex * self.opex_fix / 100 # [€/yr]
        self.el_cost = self.el_yr * el_price / 1000 # [€/yr]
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
    
    
    def __init__(self, tech, gas):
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
        self.gas_type = 'h2'
        if gas == 'bm': # Biomethane (i.e. upgrading included)
            if tech == 'gf': # Gas-fired SMR
                self.h2_yield = 0.3 # [kgH2/kgCH4]
                self.capex_cost = 60000 # [€/(kgH2/h)]
                self.capex_ref = 1000 # [kgH2/h]
                self.sf = 0.7
                self.opex_fix = 5 # [% of CAPEX]
                self.el_dem = 1 # [kWh/kgH2]
                self.co2_cap_rate = 0.9
                self.upgr = Upgrading('me') # Upgrading parameters (WHICH TECHNOLOGY TO USE?)
            elif tech == 'el': # e-SMR
                self.h2_yield = 0.4 # [kgH2/kgCH4]
                self.capex_cost = 50000 # [€/(kgH2/h)]
                self.capex_ref = 1000 # [kgH2/h]
                self.sf = 0.7
                self.opex_fix = 5 # [% of CAPEX]
                self.el_dem = 10 # [kWh/kgH2]
                self.co2_cap_rate = 1
                self.upgr = Upgrading('me') # Upgrading parameters (WHICH TECHNOLOGY TO USE?)
            else:
                print(f"{tech} is not a valid SMR technology.")
                return
        elif gas == 'bg':
            if tech == 'gf': # Gas-fired SMR
                self.h2_yield = 0.3 # [kgH2/kgCH4]
                self.capex_cost = 70000 # [€/(kgH2/h)]
                self.capex_ref = 1000 # [kgH2/h]
                self.sf = 0.7
                self.opex_fix = 5 # [% of CAPEX]
                self.el_dem = 1.2 # [kWh/kgH2]
                self.co2_cap_rate = 0.9
            elif tech == 'el': # e-SMR
                self.h2_yield = 0.4 # [kgH2/kgCH4]
                self.capex_cost = 60000 # [€/(kgH2/h)]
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
                
        
    def operation(self, flh, bg_flh, bg_size, bg_ch4_hr, bg_co2_hr):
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
        self.flh = flh
        self.bg_flh = bg_flh
        self.bg_size = bg_size
        self.bg_ch4_hr = bg_ch4_hr
        self.bg_ch4_yr = bg_ch4_hr * flh * 16 / 1000
        self.bg_co2_hr = bg_co2_hr
        # Calculations
        if self.gas == 'bm':
            self.upgr.operation(flh, bg_flh, bg_size, bg_ch4_hr, bg_co2_hr) # Biogas upgrading
            self.ref_co2_cap_hr = (bg_flh/flh) * self.co2_cap_rate * (bg_ch4_hr) * 44 / 1000 # [kgCO2/h]
            self.co2_cap_hr = self.ref_co2_cap_hr + self.upgr.co2_cap_hr # [kgCO2/yr]
        elif self.gas == 'bg':
            self.ref_co2_cap_hr = (bg_flh/flh) * self.co2_cap_rate * (bg_co2_hr + bg_ch4_hr) * 44 / 1000 # [kgCO2/h]
            self.co2_cap_hr = self.ref_co2_cap_hr # [kgCO2/h]
        self.gas_hr = (bg_flh/flh) * bg_ch4_hr * 16 * self.h2_yield / 1000 # [kgH2/h]
        self.gas_yr = self.gas_hr * flh # [kgH2/yr]
        self.co2_ems_bio_hr = ((bg_flh/flh) * (bg_co2_hr+bg_ch4_hr) * 44 / 1000) - self.co2_cap_hr # [kgCO2/h]
        self.co2_cap_yr = self.co2_cap_hr * flh # [kgCO2/yr]
        self.co2_ems_bio_yr = self.co2_ems_bio_hr * flh # [kgCO2/yr]
        self.ref_el_hr = self.gas_hr * self.el_dem # [kW]
        self.ref_el_yr = self.ref_el_hr * flh # [kWh/yr]
        if self.gas == 'bm':
            self.el_hr = self.ref_el_hr + self.upgr.el_hr # [kW]
            self.el_yr = self.ref_el_yr + self.upgr.el_yr # [kWh/yr]
        elif self.gas == 'bg':
            self.el_hr = self.ref_el_hr # [kW]
            self.el_yr = self.ref_el_yr # [kWh/yr]
            
            
    def economics(self, el_price, bg_price, bg_st_days, bg_st_capex_cost, bg_st_opex_fix, lifetime, discount, carbon):
        """
        Calculating technology costs.

        Parameters
        ----------
        el_price : TYPE
            DESCRIPTION.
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
        self.capex = (self.bg_flh/self.flh) * self.capex_ref * self.capex_cost * ((self.gas_hr/self.capex_ref)**self.sf) # [€]
        self.opex = self.capex * self.opex_fix / 100 # [€/yr]
        self.el_cost = self.el_yr * el_price / 1000 # [€/yr]
        self.opex_tot = self.opex + self.el_cost # [€/yr]
        # Biogas
        self.bg_cost = self.bg_ch4_yr * 13.9 * bg_price / 1000 # [€/yr]
        self.bg_st_capex = bg_st_capex_cost * bg_st_days * 24 * self.bg_ch4_hr * 16 / 1000000 # [€] Biogas storage CAPEX
        self.bg_st_opex = self.bg_st_capex * bg_st_opex_fix / 100 # [€/yr]
        # Upgrading (only if included!)
        
        # Carbon
        self.cdr_cost = carbon.co2_cdr_cost * self.co2_cap_yr / 1000 # [€/yr]
        self.cdr_inc = carbon.co2_value * self.co2_cap_yr * (1-carbon.co2_chain_leakage) / 1000 # [€/yr]
        # LCOE
        self.prod_lcoe = kpi.lcoe(energy=self.gas_yr*33.3/1000, capex=self.capex+self.bg_st_capex, opex=self.opex_tot+self.bg_cost+self.bg_st_opex+self.cdr_cost, income=self.cdr_inc, lt=lifetime, dr=discount/100) # [€/MWh]
        self.prod_lcoh = kpi.lcoe(energy=self.gas_yr, capex=self.capex+self.bg_st_capex, opex=self.opex_tot+self.bg_cost+self.bg_st_opex+self.cdr_cost, income=self.cdr_inc, lt=lifetime, dr=discount/100) # [€/kgH2]
        self.prod_lcoe_no_cdr = kpi.lcoe(energy=self.gas_yr*33.3/1000, capex=self.capex+self.bg_st_capex, opex=self.opex_tot+self.bg_cost+self.bg_st_opex, income=0, lt=lifetime, dr=discount/100) # [€/MWh]
        self.prod_lcoh_no_cdr = kpi.lcoe(energy=self.gas_yr, capex=self.capex+self.bg_st_capex, opex=self.opex_tot+self.bg_cost+self.bg_st_opex, income=0, lt=lifetime, dr=discount/100) # [€/kgCH4]
        # LCOE breakdown
        self.lcoe_bg = kpi.lcoe(energy=self.gas_yr*33.3/1000, capex=self.bg_st_capex, opex=self.bg_cost+self.bg_st_opex, income=0, lt=lifetime, dr=discount/100) # [€/MWh]
        self.lcoe_tech = kpi.lcoe(energy=self.gas_yr*33.3/1000, capex=self.capex, opex=self.opex, income=0, lt=lifetime, dr=discount/100) # [€/MWh]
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
    
    
    def __init__(self, tech):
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
        # Pyrolysis parameters
        if tech == 'pla':
            self.h2_yield = 0.25 # [kgH2/kgCH4]
            self.capex_cost = 120000 # [€/(kgH2/h)]
            self.capex_ref = 1000 # [kgH2/h]
            self.sf = 0.8
            self.opex_fix = 3 # [% of CAPEX]
            self.el_dem = 18 # [kWh/kgH2]
            self.mpc_yield = 3 # [kgC/kgH2]
        else:
            print(f"{tech} is not a valid pyrolysis technology.")
            return
        
        # Upgrading parameters (WHICH TECHNOLOGY TO USE?)
        self.upgr = Upgrading('me')     
        
    def operation(self, flh, bg_flh, bg_size, bg_ch4_hr, bg_co2_hr):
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
        self.flh = flh
        self.bg_flh = bg_flh
        self.bg_size = bg_size
        self.bg_ch4_hr = bg_ch4_hr
        self.bg_ch4_yr = bg_ch4_hr * flh * 16 / 1000
        self.bg_co2_hr = bg_co2_hr
        # Calculations
        # Biogas upgrading
        self.upgr.operation(flh, bg_flh, bg_size, bg_ch4_hr, bg_co2_hr)
        # Pyrolysis
        self.gas_hr = (bg_flh/flh) * bg_ch4_hr * 16 * self.h2_yield / 1000 # [kgH2/h]
        self.gas_yr = self.gas_hr * flh # [kgH2/yr]
        self.mpc_hr = (bg_flh/flh) * self.mpc_yield * self.gas_hr # [kgCO2/hr]
        self.mpc_yr = self.mpc_hr * flh # [kgCO2/yr]
        self.mp_el_hr = self.gas_hr * self.el_dem # [kW]
        self.mp_el_yr = self.mp_el_hr * flh # [kWh/yr]
        self.el_hr = self.mp_el_hr + self.upgr.el_hr # [kW]
        self.el_yr = self.mp_el_yr + self.upgr.el_yr # [kWh/yr]
        
    def economics(self, el_price, bg_price, bg_st_days, bg_st_capex_cost, bg_st_opex_fix, lifetime, discount, carbon):
        """
        Calculating technology costs.

        Parameters
        ----------
        el_price : TYPE
            DESCRIPTION.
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
        self.capex = (self.bg_flh/self.flh) * self.capex_ref * self.capex_cost * ((self.gas_hr/self.capex_ref)**self.sf) # [€]
        self.opex = self.capex * self.opex_fix / 100 # [€/yr]
        self.el_cost = self.el_yr * el_price / 1000 # [€/yr]
        self.opex_tot = self.opex + self.el_cost # [€/yr]
        # Biogas
        self.bg_cost = self.bg_ch4_yr * 13.9 * bg_price / 1000 # [€/yr]
        self.bg_st_capex = bg_st_capex_cost * bg_st_days * 24 * self.bg_ch4_hr * 16 / 1000000 # [€] Biogas storage CAPEX
        self.bg_st_opex = self.bg_st_capex * bg_st_opex_fix / 100 # [€/yr]
        # Upgrading
        self.upgr.economics(el_price, bg_price, bg_st_days, bg_st_capex_cost, bg_st_opex_fix, lifetime, discount, carbon)
        # Carbon
        self.cdr_cost_co2 = carbon.co2_cdr_cost * self.upgr.co2_cap_yr / 1000 # [€/yr]
        self.cdr_inc_co2 = carbon.co2_value * self.upgr.co2_cap_yr * (1-carbon.co2_chain_leakage) / 1000 # [€/yr]
        self.cdr_cost_mpc = carbon.mpc_cdr_cost * self.mpc_yr / 1000 # [€/yr]
        self.cdr_inc_mpc = carbon.mpc_value * self.mpc_yr * (1-carbon.mpc_chain_leakage) / 1000 # [€/yr]
        # LCOE
        self.prod_lcoe = kpi.lcoe(energy=self.gas_yr*33.3/1000, capex=self.capex+self.bg_st_capex+self.upgr.capex, opex=self.opex_tot+self.upgr.opex_tot+self.bg_cost+self.bg_st_opex+self.cdr_cost_co2+self.cdr_cost_mpc, income=self.cdr_inc_co2+self.cdr_inc_mpc, lt=lifetime, dr=discount/100) # [€/MWh]
        self.prod_lcoh = kpi.lcoe(energy=self.gas_yr, capex=self.capex+self.bg_st_capex, opex=self.opex_tot+self.bg_cost+self.bg_st_opex+self.cdr_cost_co2+self.cdr_cost_mpc, income=self.cdr_inc_co2+self.cdr_inc_mpc, lt=lifetime, dr=discount/100) # [€/kgCH4]
        self.prod_lcoe_no_cdr = kpi.lcoe(energy=self.gas_yr*33.3/1000, capex=self.capex+self.bg_st_capex, opex=self.opex_tot+self.bg_cost+self.bg_st_opex, income=0, lt=lifetime, dr=discount/100) # [€/MWh]
        self.prod_lcoh_no_cdr = kpi.lcoe(energy=self.gas_yr, capex=self.capex+self.bg_st_capex, opex=self.opex_tot+self.bg_cost+self.bg_st_opex, income=0, lt=lifetime, dr=discount/100) # [€/kgCH4]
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
    
    def __init__(self, tech, dist):
        """
        Creating instance of road distribution class for a specific gas phase.
        
        Comments:
            - Should add gas storages as well!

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
        self.dist = dist
        if tech == 'liq' and dist != 'ons':
            # Methane
            self.capex_cost_ch4 = 7500 # [€/(kgCH4/h)]
            self.capex_ref_ch4 = 1000 # [kgCH4/h]
            self.sf_ch4 = 0.8
            self.opex_fix_ch4 = 3 # [% of CAPEX]
            self.el_dem_ch4 = 0.8 # [kWh/kgCH4]
            if dist == 'srt': # Short distance (50 km)
                self.road_cost_ch4 = 10 # [€/tLCH4]
            elif dist == 'lng': # Long distance (300 km)
                self.road_cost_ch4 = 40 # [€/tLCH4]
            elif dist != 'srt' and dist != 'lng' and dist != 'ons':
                print(f"{dist} is not a valid distance for road distribution.")
                return
            # Hydrogen
            self.capex_cost_h2 = 80000 # [€/(kgH2/h)]
            self.capex_ref_h2 = 1000 # [kgH2/h]
            self.sf_h2 = 0.8
            self.opex_fix_h2 = 3 # [% of CAPEX]
            self.el_dem_h2 = 10 # [kWh/kgH2]
            if dist == 'srt': # Short distance (50 km)
                self.road_cost_h2 = 60 # [€/tLH2]
            elif dist == 'lng': # Long distance (300 km)
                self.road_cost_h2 = 230 # [€/tLH2]
            elif dist != 'srt' and dist != 'lng' and dist != 'ons':
                print(f"{dist} is not a valid distance for road distribution.")
                return
            
        elif tech == 'cmp' and dist != 'ons':
            # Methane
            self.capex_cost_ch4 = 30000 # [€/kW]
            self.capex_ref_ch4 = 1 # [kW]
            self.sf_ch4 = 0.5
            self.opex_fix_ch4 = 5 # [% of CAPEX]
            self.el_dem_ch4 = 0 # [kWh/kgCH4] calculated in economics function
            if dist == 'srt': # Short distance (50 km)
                self.road_cost_ch4 = 50 # [€/tCCH4]
            elif dist == 'lng': # Long distance (300 km)
                self.road_cost_ch4 = 200 # [€/tCCH4]
            elif dist != 'srt' and dist != 'lng' and dist != 'ons':
                print(f"{dist} is not a valid distance for road distribution.")
                return
            # Hydrogen
            self.capex_cost_h2 = 60000 # [€/(kgH2/h)]
            self.capex_ref_h2 = 1 # [kgH2/h]
            self.sf_h2 = 0.5
            self.opex_fix_h2 = 5 # [% of CAPEX]
            self.el_dem_h2 = 0 # [kWh/kgH2] calculated in economics function
            if dist == 'srt': # Short distance (50 km)
                self.road_cost_h2 = 360 # [€/tCH2]
            elif dist == 'lng': # Long distance (300 km)
                self.road_cost_h2 = 1500 # [€/tCH2]
            elif dist != 'srt' and dist != 'lng' and dist != 'ons':
                print(f"{dist} is not a valid distance for road distribution.")
                return
            
        elif dist == 'ons':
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
            
                
    def economics(self, gas_type, flh, bg_flh, gas_hr, gas_yr, el_price, lifetime, discount):
        """
        Calculating distribution costs.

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
                self.capex = (bg_flh/flh) * self.capex_cost_ch4 * self.capex_ref_ch4 * ((self.cmp_el/self.capex_ref_ch4)**self.sf_ch4) # [€]
            elif self.tech == 'liq' and self.dist != 'ons': # Liquefaction
                self.capex = (bg_flh/flh) * self.capex_cost_ch4 * self.capex_ref_ch4 * ((gas_hr/self.capex_ref_ch4)**self.sf_ch4) # [€]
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
            self.dist_lcogas = kpi.lcoe(energy=gas_yr, capex=self.capex, opex=self.opex_tot+self.dist_cost, income=0, lt=lifetime, dr=discount/100) # [€/MWh]
            # LCOE breakdown
            self.lcoe_tech = kpi.lcoe(energy=gas_yr*13.9/1000, capex=self.capex, opex=self.opex, income=0, lt=lifetime, dr=discount/100) # [€/MWh]
            self.lcoe_el = kpi.lcoe(energy=gas_yr*13.9/1000, capex=0, opex=self.el_cost, income=0, lt=lifetime, dr=discount/100) # [€/MWh]
            self.lcoe_dist = kpi.lcoe(energy=gas_yr*13.9/1000, capex=0, opex=self.dist_cost, income=0, lt=lifetime, dr=discount/100) # [€/MWh]
            
        elif gas_type == 'h2':
            if self.tech == 'cmp' and self.dist != 'ons': # Compression
                self.n_gas = gas_hr * (1000 / 2) / 3600 # [mol/s]
                self.cmp_el = compression(n_gas=self.n_gas, p_out=200, p_in=1, N=4, k=1.4, Z=1.2, T_in=40, n_is=0.7, n_mot=0.95) # [kW]
                self.el_dem_h2 = self.cmp_el / gas_hr # [kWh/kgh2]
                self.capex = (bg_flh/flh) * self.capex_cost_h2 * self.capex_ref_h2 * ((self.cmp_el/self.capex_ref_h2)**self.sf_h2) # [€]
            elif self.tech == 'liq' and self.dist != 'ons': # Liquefaction
                self.capex = (bg_flh/flh) * self.capex_cost_h2 * self.capex_ref_h2 * ((gas_hr/self.capex_ref_h2)**self.sf_h2) # [€]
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
            self.dist_lcogas = kpi.lcoe(energy=gas_yr, capex=self.capex, opex=self.opex_tot+self.dist_cost, income=0, lt=lifetime, dr=discount/100) # [€/MWh]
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
        
        
""" END-USE CLASSES """
        
        
class Trucks():
    """
    Definition...
    """
    
    def __init__(self):
        """
        Creating instance of .

        Parameters
        ----------
        None.

        Returns
        -------
        None.
        """
        self.diesel_cons = 25 # [l/100km]
        self.diesel_price = 1.5 # [€/l]
        self.ch4_cons = 22 * 13.9 / 1000 # [MWh/100km]
        self.h2_cons = 7 * 33.3 / 1000 # [MWh/100km]
        
    
    def economics(self):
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
        
        
    def carbon_abatement(self, gas_type, alt_lcoe, alt_nci, diesel_ems):
        
        # Reference (diesel)
        self.diesel_fuel_cost = self.diesel_cons * self.diesel_price # [€/100km]
        self.diesel_fuel_nci = self.diesel_cons * diesel_ems # [kgCO2eq/100km]
        # Alternatives
        if gas_type == 'ch4':
            self.alt_fuel_cost = self.ch4_cons * alt_lcoe # [€/100km]
            self.alt_fuel_nci = self.ch4_cons * alt_nci # [€/100km]
            self.d_cost = (self.alt_fuel_cost - self.diesel_fuel_cost) / self.ch4_cons # [€/MWh]
            self.d_ems = (self.diesel_fuel_nci - self.alt_fuel_nci) / (self.ch4_cons*1000) # [tCO2eq/MWh]
        elif gas_type == 'h2':
            self.alt_fuel_cost = self.h2_cons * alt_lcoe # [€/100km]
            self.alt_fuel_nci = self.h2_cons * alt_nci # [€/100km]
            self.d_cost = (self.alt_fuel_cost - self.diesel_fuel_cost) / self.h2_cons # [€/MWh]
            self.d_ems = (self.diesel_fuel_nci - self.alt_fuel_nci) / (self.h2_cons*1000) # [tCO2eq/MWh]
        
        # Carbon abatement cost
        self.cac = self.d_cost / self.d_ems # [€/tCO2eq]

        



""" Calculations """

def compression(n_gas, p_out, p_in, N, k, Z, T_in, n_is, n_mot):
    """
    Describe...
    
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








