# -*- coding: utf-8 -*-
"""
Created on Sun Apr 27 16:33:04 2025

@author: enls0001
"""

"""
Script containing biogas pathway technology classes.
"""

import kpis as kpi

class Upgrading():
    """
    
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
        self.ch4_hr = (bg_flh/flh) * bg_ch4_hr * 16 / 1000 # [kg/h]
        self.ch4_yr = bg_ch4_hr * flh * 16 / 1000 # [kg/yr]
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
        self.prod_lcoe = kpi.lcoe(energy=self.ch4_yr*13.9/1000, capex=self.capex+self.bg_st_capex, opex=self.opex_tot+self.bg_cost+self.bg_st_opex+self.cdr_cost, income=self.cdr_inc, lt=lifetime, dr=discount/100) # [€/MWh]
        self.prod_lcom = kpi.lcoe(energy=self.ch4_yr, capex=self.capex+self.bg_st_capex, opex=self.opex_tot+self.bg_cost+self.bg_st_opex+self.cdr_cost, income=self.cdr_inc, lt=lifetime, dr=discount/100) # [€/kgCH4]
        self.prod_lcoe_no_cdr = kpi.lcoe(energy=self.ch4_yr*13.9/1000, capex=self.capex+self.bg_st_capex, opex=self.opex_tot+self.bg_cost+self.bg_st_opex, income=0, lt=lifetime, dr=discount/100) # [€/MWh]
        self.prod_lcom_no_cdr = kpi.lcoe(energy=self.ch4_yr, capex=self.capex+self.bg_st_capex, opex=self.opex_tot+self.bg_cost+self.bg_st_opex, income=0, lt=lifetime, dr=discount/100) # [€/kgCH4]
        
        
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
        self.prod_ems = self.prod_ems_tot / (self.ch4_yr*13.9/1000) # [kgCO2eq/MWh]
        self.prod_nci = self.prod_nci_tot / (self.ch4_yr*13.9/1000) # [kgCO2eq/MWh]
        self.cdr_bio_ems = self.cdr_bio_ems_tot / (self.ch4_yr*13.9/1000) # [kgCO2eq/MWh]
        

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
        self.ch4_hr = (bg_flh/flh) * bg_co2_hr * self.eff * 16 / 1000 # [kg/h]
        self.ch4_yr = self.ch4_hr * flh # [kg/yr]
        self.ch4_tot_hr = self.ch4_hr + ((bg_flh/flh)* bg_ch4_hr * 16 / 1000) # [kg/h]
        self.ch4_tot_yr = self.ch4_tot_hr * flh # [kg/yr]
        self.reac_el_hr = self.el_dem * self.ch4_hr * 1000 / 16 * 0.0224 # [kW]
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
        self.reac_capex = (self.bg_flh/self.flh) * self.capex_ref * self.capex_cost * ((self.ch4_hr*13.9/self.capex_ref)**self.sf) # [€]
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
        self.prod_lcoe = kpi.lcoe(energy=self.ch4_tot_yr*13.9/1000, capex=self.reac_capex+self.bg_st_capex+self.elz.capex, opex=self.reac_opex_tot+self.bg_cost+self.bg_st_opex+self.elz.opex_tot, income=0, lt=lifetime, dr=discount/100) # [€/MWh]
        self.prod_lcom = kpi.lcoe(energy=self.ch4_tot_yr, capex=self.reac_capex+self.bg_st_capex+self.elz.capex, opex=self.reac_opex_tot+self.bg_cost+self.bg_st_opex+self.elz.opex_tot, income=0, lt=lifetime, dr=discount/100) # [€/kgCH4]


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
        self.prod_ems = self.prod_ems_tot / (self.ch4_tot_yr*13.9/1000) # [kgCO2eq/MWh]
        self.prod_nci = self.prod_nci_tot / (self.ch4_tot_yr*13.9/1000) # [kgCO2eq/MWh]
        self.cdr_bio_ems = self.cdr_bio_ems_tot / (self.ch4_tot_yr*13.9/1000) # [kgCO2eq/MWh]

            
            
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
        self.h2_hr = (bg_flh/flh) * bg_co2_hr * 4 * 2 / 1000 # [kg/h]
        self.h2_yr = self.h2_hr * flh # [kg/yr]
        self.el_hr = self.h2_hr * 33.3 / self.eff # [kW]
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
        self.prod_lcoe = kpi.lcoe(energy=self.h2_yr*33.3/1000, capex=self.capex+self.h2_st_capex, opex=self.opex_tot+self.h2_st_opex, income=0, lt=lifetime, dr=discount/100) # [€/MWh]
        self.prod_lcoh = kpi.lcoe(energy=self.h2_yr, capex=self.capex+self.h2_st_capex, opex=self.opex_tot+self.h2_st_opex, income=0, lt=lifetime, dr=discount/100) # [€/kgCH4]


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
        self.prod_ems = self.prod_ems_tot / (self.h2_yr*33.3/1000) # [kgCO2eq/MWh]
        self.prod_nci = self.prod_nci_tot / (self.h2_yr*33.3/1000) # [kgCO2eq/MWh]
        self.cdr_bio_ems = self.cdr_bio_ems_tot / (self.h2_yr*33.3/1000) # [kgCO2eq/MWh]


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
        self.h2_hr = (bg_flh/flh) * bg_ch4_hr * 16 * self.h2_yield / 1000 # [kgH2/h]
        self.h2_yr = self.h2_hr * flh # [kgH2/yr]
        self.co2_ems_bio_hr = ((bg_flh/flh) * (bg_co2_hr+bg_ch4_hr) * 44 / 1000) - self.co2_cap_hr # [kgCO2/h]
        self.co2_cap_yr = self.co2_cap_hr * flh # [kgCO2/yr]
        self.co2_ems_bio_yr = self.co2_ems_bio_hr * flh # [kgCO2/yr]
        self.ref_el_hr = self.h2_hr * self.el_dem # [kW]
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
        self.capex = (self.bg_flh/self.flh) * self.capex_ref * self.capex_cost * ((self.h2_hr/self.capex_ref)**self.sf) # [€]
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
        self.prod_lcoe = kpi.lcoe(energy=self.h2_yr*33.3/1000, capex=self.capex+self.bg_st_capex, opex=self.opex_tot+self.bg_cost+self.bg_st_opex+self.cdr_cost, income=self.cdr_inc, lt=lifetime, dr=discount/100) # [€/MWh]
        self.prod_lcoh = kpi.lcoe(energy=self.h2_yr, capex=self.capex+self.bg_st_capex, opex=self.opex_tot+self.bg_cost+self.bg_st_opex+self.cdr_cost, income=self.cdr_inc, lt=lifetime, dr=discount/100) # [€/kgCH4]
        self.prod_lcoe_no_cdr = kpi.lcoe(energy=self.h2_yr*33.3/1000, capex=self.capex+self.bg_st_capex, opex=self.opex_tot+self.bg_cost+self.bg_st_opex, income=0, lt=lifetime, dr=discount/100) # [€/MWh]
        self.prod_lcoh_no_cdr = kpi.lcoe(energy=self.h2_yr, capex=self.capex+self.bg_st_capex, opex=self.opex_tot+self.bg_cost+self.bg_st_opex, income=0, lt=lifetime, dr=discount/100) # [€/kgCH4]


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
        self.prod_ems = self.prod_ems_tot / (self.h2_yr*33.3/1000) # [kgCO2eq/MWh]
        self.prod_nci = self.prod_nci_tot / (self.h2_yr*33.3/1000) # [kgCO2eq/MWh]
        self.cdr_bio_ems = self.cdr_bio_ems_tot / (self.h2_yr*33.3/1000) # [kgCO2eq/MWh]
        
                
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
        self.h2_hr = (bg_flh/flh) * bg_ch4_hr * 16 * self.h2_yield / 1000 # [kgH2/h]
        self.h2_yr = self.h2_hr * flh # [kgH2/yr]
        self.mpc_hr = (bg_flh/flh) * self.mpc_yield * self.h2_hr # [kgCO2/hr]
        self.mpc_yr = self.mpc_hr * flh # [kgCO2/yr]
        self.mp_el_hr = self.h2_hr * self.el_dem # [kW]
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
        self.capex = (self.bg_flh/self.flh) * self.capex_ref * self.capex_cost * ((self.h2_hr/self.capex_ref)**self.sf) # [€]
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
        self.prod_lcoe = kpi.lcoe(energy=self.h2_yr*33.3/1000, capex=self.capex+self.bg_st_capex, opex=self.opex_tot+self.bg_cost+self.bg_st_opex+self.cdr_cost_co2+self.cdr_cost_mpc, income=self.cdr_inc_co2+self.cdr_inc_mpc, lt=lifetime, dr=discount/100) # [€/MWh]
        self.prod_lcoh = kpi.lcoe(energy=self.h2_yr, capex=self.capex+self.bg_st_capex, opex=self.opex_tot+self.bg_cost+self.bg_st_opex+self.cdr_cost_co2+self.cdr_cost_mpc, income=self.cdr_inc_co2+self.cdr_inc_mpc, lt=lifetime, dr=discount/100) # [€/kgCH4]
        self.prod_lcoe_no_cdr = kpi.lcoe(energy=self.h2_yr*33.3/1000, capex=self.capex+self.bg_st_capex, opex=self.opex_tot+self.bg_cost+self.bg_st_opex, income=0, lt=lifetime, dr=discount/100) # [€/MWh]
        self.prod_lcoh_no_cdr = kpi.lcoe(energy=self.h2_yr, capex=self.capex+self.bg_st_capex, opex=self.opex_tot+self.bg_cost+self.bg_st_opex, income=0, lt=lifetime, dr=discount/100) # [€/kgCH4]

        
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
        self.prod_ems = self.prod_ems_tot / (self.h2_yr*33.3/1000) # [kgCO2eq/MWh]
        self.prod_nci = self.prod_nci_tot / (self.h2_yr*33.3/1000) # [kgCO2eq/MWh]
        self.cdr_bio_ems = self.cdr_bio_ems_tot / (self.h2_yr*33.3/1000) # [kgCO2eq/MWh]
        
        
        
        
        
        
        
        
        
        
















