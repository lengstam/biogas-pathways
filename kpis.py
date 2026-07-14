# -*- coding: utf-8 -*-
"""
Created on Thu Apr 24 12:44:19 2025

@author: enls0001
"""

"""
Script containing key performance indicator (KPI) calculations.
"""

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import matplotlib.patches as mpatches

def lcoe(energy, capex, opex, income, disc_cost, disc_years, lt, dr):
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
    lcoe : float
        Levelised cost of energy [€/MWh]

    """
    op = 0 # OPEX
    en = 0 # Energy
    dc = 0 # Discrete costs
    for i in range(1,lt+1):
        op += (opex - income) / ((1+dr)**i)
        en += energy / ((1+dr)**i)
        if i in disc_years:
            dc += disc_cost / ((1+dr)**i)
    lcoe = (capex + op + dc) / en
    
    return lcoe


def tot_capex(capex, opex, disc_cost, disc_years, residual, lt, dr):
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
    lcoe : float
        Levelised cost of energy [€/MWh]

    """
    op = 0
    dc = 0 # Discrete costs
    for i in range(1,lt+1):
        op += opex / ((1+dr)**i)
        if i in disc_years:
            dc += disc_cost / ((1+dr)**i)    
    res_value = capex * residual
    res = res_value / ((1+dr)**i) # remaining truck lifetime value discounted
    tot_cap = capex + op + dc - res
    
    return tot_cap


def npc(capex, opex, income, disc_cost, disc_years, lt, dr):
    """
    Calculates the net present cost

    Parameters
    ----------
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
    npc : float
        Net present cost [€]

    """
    op = 0 # OPEX
    dc = 0 # Discrete costs
    for i in range(1,lt+1):
        op += (opex - income) / ((1+dr)**i)
        if i in disc_years:
            dc += disc_cost / ((1+dr)**i)
    npc = (capex + op + dc)
    
    return npc


def pw_eff(bg_in, g_ot, c_el, c_ht, d_el, d_fl, u_el, service, use):
    """
    Calculates total pathway energy efficiency from conversion to end-use fuel supply.
    
    Returns
    -------
    None.

    """
    tot_eff = 100 * g_ot / (bg_in + c_el + c_ht + d_el + d_fl + u_el)
    conv_eff = 100 * g_ot / (bg_in + c_el + c_ht)
    dist_eff = 100 * g_ot / (bg_in + c_el + c_ht + d_el + d_fl)
    
    # Change use unit
    if use == 'nh3' or use == 'nh3_ccs' or use == 'meoh' or use == 'meoh_ccs':
        service = service * 1000 # From tons to kgs
    
    # Energy per service
    e_pw = (bg_in + c_el + c_ht + d_el + d_fl + u_el) / service
    # Exergy per service?
    # ex_el = 1 # Exergy factor for electricity
    # ex_bg = 1.05 # Exergy factor for biogas
    # ex_dl = 1.05 # Exergy factor for diesel
    # ex_ht = 1.05 # Exergy factor for upgrading heat (assumed from wood chips with boiler efficiency of 90 % [not implemented yet])
    
    # Energy breakdown
    e_bd = [bg_in, c_el, c_ht, d_el, d_fl, u_el, service]
    
    return e_pw, e_bd, tot_eff, conv_eff, dist_eff
    
    
    
def flex_comp(scenarios, plot):
    """
    Determines the economic competitiveness of flexible compared to baseload operation.
    """
    
    # Determine flexible technologies and corresponding baseload
    flex_techs = list(filter(lambda pw: 'flex' in pw, scenarios['S1'].conversion))
    base_techs = []
    for pw in flex_techs:
        tech = pw[:-4] # Remove 'flex' from flexible technologies
        base_techs.append(tech + 'base')
        
    flex_comp = {} # Create dictionary for storing data
    max_lcoe_meth_flex = None
    max_lcoe_meth_base = None
    min_lcoe_meth_flex = None
    min_lcoe_meth_base = None
    max_lcoe_smr_flex = None
    max_lcoe_smr_base = None
    min_lcoe_smr_flex = None
    min_lcoe_smr_base = None
    max_lcoe_mp_flex = None
    max_lcoe_mp_base = None
    min_lcoe_mp_flex = None
    min_lcoe_mp_base = None
    # Compare LCOE for each pathway and scenario
    for name, scen in scenarios.items():
        flex_comp[scen.describe()] = {} # Add scenario to dictionary
        
        # Extract all flexible technologies in scenario
        flex_keys = [pw for pw in scen.pathways if 'flex' in pw]
        for fk in flex_keys: # Extract all corresponding baseload technologies
            tech, dist, use = fk.split('__')
            flex_comp[scen.describe()].setdefault(use, {}) # Add end-use to dictionary (if it doesnät already exist)
            # flex_comp[scen.describe()][use] = {} # Add end-use to dictionary (if it doesnät already exist)
            bk = tech.replace('flex','base') + '__' + dist + '__' + use # Base key
            if bk in scen.pathways:
                lcoe_flex = scen.pathways[fk]['LCOE']
                lcoe_base = scen.pathways[bk]['LCOE']
                flex_diff = 100 * (lcoe_flex-lcoe_base) / lcoe_base
                # Investigate maximum and minimum LCOE for current pathway (for plot)
                if 'meth' in tech:
                    if max_lcoe_meth_flex is None or lcoe_flex > max_lcoe_meth_flex:
                        max_lcoe_meth_flex = lcoe_flex
                    if min_lcoe_meth_flex is None or lcoe_flex < min_lcoe_meth_flex:
                        min_lcoe_meth_flex = lcoe_flex
                    if max_lcoe_meth_base is None or lcoe_base > max_lcoe_meth_base:
                        max_lcoe_meth_base = lcoe_base
                    if min_lcoe_meth_base is None or lcoe_base < min_lcoe_meth_base:
                        min_lcoe_meth_base = lcoe_base
                elif 'smr' in tech:
                    if max_lcoe_smr_flex is None or lcoe_flex > max_lcoe_smr_flex:
                        max_lcoe_smr_flex = lcoe_flex
                    if min_lcoe_smr_flex is None or lcoe_flex < min_lcoe_smr_flex:
                        min_lcoe_smr_flex = lcoe_flex
                    if max_lcoe_smr_base is None or lcoe_base > max_lcoe_smr_base:
                        max_lcoe_smr_base = lcoe_base
                    if min_lcoe_smr_base is None or lcoe_base < min_lcoe_smr_base:
                        min_lcoe_smr_base = lcoe_base
                elif 'mp' in tech:
                    if max_lcoe_mp_flex is None or lcoe_flex > max_lcoe_mp_flex:
                        max_lcoe_mp_flex = lcoe_flex
                    if min_lcoe_mp_flex is None or lcoe_flex < min_lcoe_mp_flex:
                        min_lcoe_mp_flex = lcoe_flex
                    if max_lcoe_mp_base is None or lcoe_base > max_lcoe_mp_base:
                        max_lcoe_mp_base = lcoe_base
                    if min_lcoe_mp_base is None or lcoe_base < min_lcoe_mp_base:
                        min_lcoe_mp_base = lcoe_base
                        
            flex_comp[scen.describe()][use][tech.split('_')[0]] = flex_diff
        
    if plot == ('yes' or 'Yes'):
        fig, ax = plt.subplots()
        plt.grid(True, axis='y', zorder=0)
        bottom = [min_lcoe_meth_base, min_lcoe_meth_flex, min_lcoe_smr_base, min_lcoe_smr_flex, min_lcoe_mp_base, min_lcoe_mp_flex]
        top = [max_lcoe_meth_base, max_lcoe_meth_flex, max_lcoe_smr_base, max_lcoe_smr_flex, max_lcoe_mp_base, max_lcoe_mp_flex]
        height = list(np.array(top) - np.array(bottom))
        x = [0, 0.3, 1, 1.3, 2, 2.3]
        ax.bar(x, height, bottom=bottom, width=0.25, color=['forestgreen','forestgreen','steelblue','steelblue','steelblue','steelblue'], hatch=['','//','','//','','//'], zorder=2)
        plt.xticks([0.15, 1.15, 2.15], ['MET', 'e-SMR', 'PMP'])
        plt.ylabel('LCOE [€/MWh]')
        plt.ylim(0,500)
        # Legend
        baseload_patch = mpatches.Patch(facecolor='grey', edgecolor='black', label='Baseload', hatch='')
        flex_patch = mpatches.Patch(facecolor='grey', edgecolor='black', label='Flexible', hatch='///')
        plt.legend(handles=[baseload_patch, flex_patch], loc='upper left')
        plt.tight_layout()
        plt.show()
    
    return flex_comp
            
    
def prep_ep_cv_data(scenario_data, use):
    """Return arrays for EP, CV, and preferred pathway at each grid point"""
    ep_values = []
    cv_values = []
    prefs = []
    all_data = []
    
    for key, path_dict in scenario_data.items():
        ep = int(key.split(',')[0].split(':')[1])
        cv = int(key.split(',')[1].split(':')[1])

        # Check only pathways with the chosen end-use
        kpis = {}
        for p, v in path_dict.items():
            if p.endswith(use) and v is not None:
                conv_tech = p.split('__')[0].split('_')[0]
                if conv_tech == 'smr' and p.split('__')[0].split('_')[1] == 'el':
                    conv_tech = 'e-smr'
                # print(conv_tech)
                kpis[conv_tech] = v

        # if not kpis:
        #     continue

        # Pick the conversion technology with lowest KPI
        pref = min(kpis, key=kpis.get)
        # print(pref)
        # print(min(kpis))

        ep_values.append(ep)
        cv_values.append(cv)
        prefs.append(pref)
        all_data.append(kpis)
        

    return ep_values, cv_values, prefs, all_data
    
    
    
def supplychain(conv, dist, use):
    """
    

    Parameters
    ----------
    conv : TYPE
        DESCRIPTION.
    dist : TYPE
        DESCRIPTION.
    use : TYPE
        DESCRIPTION.

    Returns
    -------
    None.

    """
    sc_data = pd.DataFrame(columns=['Parameter','Value'])
    # Conversion data
    sc_data.loc[len(sc_data)] = ['Conv el.',conv.el_cons_yr/8000]
    sc_data.loc[len(sc_data)] = ['Conv heat.',conv.ht_cons_yr/8000]
    sc_data.loc[len(sc_data)] = ['Conv gas',conv.gas_yr/8000]
    sc_data.loc[len(sc_data)] = ['Conv CO2 cap',conv.co2_cap_yr/8000]
    sc_data.loc[len(sc_data)] = ['Conv CO2 lost',conv.co2_ems_bio_yr/8000]
    sc_data.loc[len(sc_data)] = ['Conv eff',conv.out_eff*100]
    sc_data.loc[len(sc_data)] = ['Conv ems',conv.prod_ems_tot/8000]
    # Distribution data
    sc_data.loc[len(sc_data)] = ['Dist el.',dist.el_cons_yr/8000]
    sc_data.loc[len(sc_data)] = ['Dist fuel',dist.fuel_cons_yr/8000]
    sc_data.loc[len(sc_data)] = ['Dist ems',dist.dist_ems_tot/8000]
    # End-use data
    sc_data.loc[len(sc_data)] = ['Use el',use.el_cons_yr/8000]
    sc_data.loc[len(sc_data)] = ['Service',use.service/8000*1000]
    sc_data.loc[len(sc_data)] = ['Avoided CO2',use.ref_annual_co2_emissions/8000*1000]
    sc_data.loc[len(sc_data)] = ['Captured CO2',use.annual_co2_cap/8000*1000]
    sc_data.loc[len(sc_data)] = ['External CO2',use.annual_co2_demand/8000*1000]
    sc_data.loc[len(sc_data)] = ['Use ems',(use.annual_el_emissions+use.annual_cdr_emissions)/8000*1000]
    
    return sc_data
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    