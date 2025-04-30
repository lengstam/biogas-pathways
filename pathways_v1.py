# -*- coding: utf-8 -*-
"""
Created on Thu Apr 24 09:35:32 2025

@author: enls0001
"""

"""
Initial analysis of biogas conversion, distribution and use.
Version: 0.1
"""

"""
Comments:
    - Note that a less negative CAC is not necessarily worse than a more negative one!
        - Could e.g. use a 2D plot to handle this
    - Should perhaps put e.g. distribution in a separate script, so that it can more easily be applied to different technologies
    - Right now, biogas upgrading is also operated flexibly, but perhaps it should be "before" that
        - Especially if it is included in all other conversions!
    - If there are to be distribution losses, these should be included in all LCOE calculations! (i.e. moving them to last)
    - Probably better to include post-production storage, than oversizing liquefaction/compression etc
"""

"""
Ideas:
    - What if this is made into a class or similar, and we create different ones for different scenarios?
    - What if we also do something similar for the pathways?
    - What do define in intial script?
        - Background system scenarios, and included pathways?
"""

import kpis as kpi


""" Scenario definition """
el_scen = "base" # base/flex
dist_scen = "short" # onsite/short/long [0km/50km/300km]
carbon_scen = "storage" # storage/use/no

""" General parameters """
# Biogas
bg_flh = 8000 # [hrs/yr]
bg_size = 1500 # [Nm3/h]
bg_co2_frac = 0.37
bg_ch4_hr = bg_size * (1-bg_co2_frac) / 0.0224 # [mol/h]
bg_co2_hr = bg_size * bg_co2_frac / 0.0224 # [mol/h]
bg_ch4_yr = bg_ch4_hr * bg_flh * 16 / 1000 # [kg/yr]
bg_co2_yr = bg_co2_hr * bg_flh * 44 / 1000 # [kg/yr]


# Emissions
bg_ems = 50 # [kgCO2eq/MWh]
diesel_ems = 2.7 # [kgCO2eq/l]

# TEA
lifetime = 20 # [years]
discount = 8 # [%]


""" Scenario parameters """
bg_price = 50 # [€/MWh]

if el_scen == "base": # Electricity scenario parameters
    el_price = 60 # [€/MWh]
    el_ems = 30 # [kgCO2eq/MWh]
    flh = bg_flh # [hrs/yr]
    bg_st_days = 0 # [days]
elif el_scen == "flex":
    el_price = 30 # [€/MWh]
    el_ems = 30 # [kgCO2eq/MWh]
    flh = 4000 # [hrs/yr]
    bg_st_days = 5 # [days]

if dist_scen == "short":
    distr_dist = 50 # [km]
elif dist_scen == "long":
    distr_dist = 300 # [km]
elif dist_scen == "onsite":
    distr_dist = 0 # [km]

if carbon_scen == "storage":    
    co2_value = 100 # [€/tCO2eq]
    mpc_value = co2_value * 44/12 # [€/tMPC]
elif carbon_scen == "use":
    co2_value = 100 # [€/tCO2]
    mpc_value = 500 # [€/tMPC]
elif carbon_scen == "no":
    co2_value = 0 # [€/tCO2]
    mpc_value = 0 # [€/tMPC]


""" Conversion technology parameters """

# Upgrading (which technology?)
upgr_co2_cap_rate = 0.99
upgr_el_dem = 0.3 # [kWh/Nm3]
upgr_heat_dem = 0 # [kWh/Nm3]
upgr_capex_cost = 2500 # [€/(Nm3/h)]
upgr_capex_ref = 1500 # [Nm3/h]
upgr_sf = 0.5
upgr_opex_fix = 5 # [% of CAPEX]

# Electrolysis (not conversion though?)
elz_eff = 0.65 # [LHV]
elz_capex_cost = 1200 # [€/kWel]
elz_capex_ref = 5000 # [kW]
elz_sf = 0.8
elz_opex_fix = 3 # [% of CAPEX]

# Methanation
meth_eff = 0.99 # [CO2 conversion]
meth_capex_cost = 800 # [€/kWth]
meth_capex_ref = 5000 # [kWth]
meth_sf = 0.7
meth_opex_fix = 3 # [% of CAPEX]
meth_el_dem = 0.5 # [kWh/Nm3CH4]

# Direct air capture (not conversion)


# Steam methane reforming (gas-fired)
smr_h2_yield = 0.3 # [kgH2/kgCH4]
smr_capex_cost = 60000 # [€/(kgH2/h)]
smr_capex_ref = 1000 # [kgH2/h]
smr_sf = 0.7
smr_opex_fix = 5 # [% of CAPEX]
smr_el_dem = 1 # [kWh/kgH2]
smr_co2_cap_rate = 0.9

# Electrified steam methane reforming
esmr_h2_yield = 0.4 # [kgH2/kgCH4]
esmr_capex_cost = 50000 # [€/(kgH2/h)]
esmr_capex_ref = 1000 # [kgH2/h]
esmr_sf = 0.7
esmr_opex_fix = 5 # [% of CAPEX]
esmr_el_dem = 10 # [kWh/kgH2]
esmr_co2_cap_rate = 1

# Plasma methane pyrolysis


""" Storage technology parameters """
bg_st_capex_cost = 7500 # [€/t] (biogas or biomethane?)
bg_st_opex_fix = 2 # [% of CAPEX]


# Storage questions:
#    - Biogas or biomethane storage before conversion?
#    - Storage after conversion to make up demand mismatch?
#    - Storage before liquefaction/compression due to load range/flexibility?
#    - How should methanation work? CO2 storage? 


""" CDR technology parameters """

co2_chain_leakage = 0.01



""" Distribution technology parameters """ # (should cost include CAPEX/OPEX, or fixed cost per km?)

# LCH4 road
ch4_liq_capex_cost = 7500 # [€/(kgCH4/h)]
ch4_liq_capex_ref = 1000 # [kgCH4/h]
ch4_liq_sf = 0.8
ch4_liq_opex_fix = 3 # [% of CAPEX]
# ch4_truck_cap = 30 # [tLCH4]
# ch4_truck_capex_cost = 350000 # [€]
if dist_scen == "short":
    lch4_road_cost = 10 # [€/tLCH4]
    ch4_liq_el_dem = 0.8 # [kWh/kgCH4]
elif dist_scen == "long":
    lch4_road_cost = 40 # [€/tLCH4]
    ch4_liq_el_dem = 0.8 # [kWh/kgCH4]
elif dist_scen == "onsite":
    ch4_liq_capex_cost = 0 # [€/(kgCH4/h)]
    lch4_road_cost = 0 # [€/tLCH4]
    ch4_liq_el_dem = 0 # [kWh/kgCH4]
    
# LH2 road (FIND VALUES!)
h2_liq_capex_cost = 7500 # [€/(kgH2/h)]
h2_liq_capex_ref = 1000 # [kgH2/h]
h2_liq_sf = 0.8
h2_liq_opex_fix = 3 # [% of CAPEX]
# h2_truck_cap = 30 # [tLCH4]
# h2_truck_capex_cost = 350000 # [€]
if dist_scen == "short":
    lh2_road_cost = 60 # [€/tLCH4]
    h2_liq_el_dem = 0.8 # [kWh/kgH2]
elif dist_scen == "long":
    lh2_road_cost = 230 # [€/tLCH4]
    h2_liq_el_dem = 0.8 # [kWh/kgH2]
elif dist_scen == "onsite":
    h2_liq_capex_cost = 0 # [€/(kgCH4/h)]
    lh2_road_cost = 0 # [€/tLCH4]
    h2_liq_el_dem = 0 # [kWh/kgH2]
    
    
""" End-use parameters """

# Heavy-duty road transport
hdr_diesel_cons = 25 # [l/100km]
hdr_diesel_price = 1.5 # [€/l]
hdr_ch4_cons = 22 * 13.9 / 1000 # [MWh/100km]
hdr_h2_cons = 7 * 33.3 / 1000 # [MWh/100km]


""" Conversion operation """
# Upgrading
upgr_ch4_hr = (bg_flh/flh) * bg_ch4_hr * 16 / 1000 # [kg/h]
upgr_ch4_yr = bg_ch4_hr * flh * 16 / 1000 # [kg/yr]
upgr_co2_cap_hr = (bg_flh/flh) * bg_co2_hr * upgr_co2_cap_rate * 44 / 1000 # [kg/h]
upgr_co2_ems_bio_hr = ((bg_flh/flh) * bg_co2_hr * 44 / 1000) - upgr_co2_cap_hr # [kg/h]
upgr_co2_cap_yr = bg_co2_hr * flh * 44 * upgr_co2_cap_rate / 1000 # [kg/yr]
upgr_co2_ems_bio_yr = (bg_co2_hr * flh * 44 / 1000) - upgr_co2_cap_yr # [kg/yr]
upgr_el_hr = bg_size * (bg_flh/flh) * upgr_el_dem # [kW]
upgr_el_yr = upgr_el_hr * flh # [kWh/yr]

# Methanation (direct or not?) (catalytic or biological?)
meth_ch4_hr = (bg_flh/flh) * bg_co2_hr * meth_eff * 16 / 1000 # [kg/h]
meth_ch4_yr = meth_ch4_hr * flh # [kg/yr]
meth_ch4_tot_hr = meth_ch4_hr + ((bg_flh/flh)* bg_ch4_hr * 16 / 1000) # [kg/h]
meth_ch4_tot_yr = meth_ch4_yr + bg_ch4_yr # [kg/yr]
meth_h2_hr = (bg_flh/flh) * bg_co2_hr * meth_eff * 4 * 2 / 1000 # [kg/h]
meth_h2_yr = meth_h2_hr * flh # [kg/yr]
meth_elz_el_hr = meth_h2_hr * 33.3 / elz_eff # [kW]
meth_elz_el_yr = meth_elz_el_hr * flh # [kWh/yr]
meth_reac_el_hr = meth_el_dem * meth_ch4_hr * 1000 / 16 * 0.0224 # [kW]
meth_reac_el_yr = meth_reac_el_hr * flh # [kWh/yr]
meth_el_hr = meth_elz_el_hr + meth_reac_el_hr # [kW]
meth_el_yr = meth_elz_el_yr + meth_reac_el_yr # [kW]

# SMR
smr_h2_hr = (bg_flh/flh) * bg_ch4_hr * 16 * smr_h2_yield / 1000 # [kgH2/h]
smr_h2_yr = smr_h2_hr * flh # [kgH2/yr]
smr_co2_cap_hr = (bg_flh/flh) * smr_co2_cap_rate * (bg_co2_hr + bg_ch4_hr) * 44 / 1000 # [kgCO2/hr]
smr_co2_ems_bio_hr = ((bg_flh/flh) * bg_co2_hr * 44 / 1000) - smr_co2_cap_hr # [kgCO2/h]
smr_co2_cap_yr = smr_co2_cap_hr * flh # [kgCO2/yr]
smr_co2_ems_bio_yr = smr_co2_ems_bio_hr * flh # [kgCO2/yr]
smr_el_hr = smr_h2_hr * smr_el_dem # [kW]
smr_el_yr = smr_el_hr * flh # [kWh/yr]

# e-SMR
esmr_h2_hr = (bg_flh/flh) * bg_ch4_hr * 16 * esmr_h2_yield / 1000 # [kgH2/h]
esmr_h2_yr = esmr_h2_hr * flh # [kgH2/yr]
esmr_co2_cap_hr = (bg_flh/flh) * esmr_co2_cap_rate * (bg_co2_hr + bg_ch4_hr) * 44 / 1000 # [kgCO2/hr]
esmr_co2_ems_bio_hr = ((bg_flh/flh) * bg_co2_hr * 44 / 1000) - esmr_co2_cap_hr # [kgCO2/h]
esmr_co2_cap_yr = esmr_co2_cap_hr * flh # [kgCO2/yr]
esmr_co2_ems_bio_yr = esmr_co2_ems_bio_hr * flh # [kgCO2/yr]
esmr_el_hr = esmr_h2_hr * esmr_el_dem # [kW]
esmr_el_yr = esmr_el_hr * flh # [kWh/yr]


""" Conversion economics """

# Upgrading
upgr_capex = (bg_flh/flh) * upgr_capex_ref * upgr_capex_cost * ((bg_size/upgr_capex_ref)**upgr_sf) # [€]
upgr_opex = upgr_capex * upgr_opex_fix / 100 # [€/yr]
upgr_el_cost = upgr_el_yr * el_price / 1000 # [€/yr]
upgr_opex_tot = upgr_opex + upgr_el_cost # [€/yr]
upgr_bg_cost = bg_ch4_yr * 13.9 * bg_price / 1000 # [€/yr]
upgr_bg_st_capex = bg_st_capex_cost * bg_st_days * 24 * bg_ch4_hr * 16 / 1000000 # [€] Biogas storage CAPEX
upgr_bg_st_opex = upgr_bg_st_capex * bg_st_opex_fix / 100 # [€/yr]

# Methanation (what kind of storage?) SHOULD ONLY BE A H2 STORAGE?
meth_elz_capex = elz_capex_ref * elz_capex_cost * ((meth_elz_el_hr/elz_capex_ref)**elz_sf) # [€]
meth_elz_opex = meth_elz_capex * elz_opex_fix / 100 # [€/yr]
meth_elz_el_cost = meth_elz_el_yr * el_price / 1000 # [€/yr]
meth_elz_opex_tot = meth_elz_opex + meth_elz_el_cost # [€/yr]
meth_reac_capex = meth_capex_ref * meth_capex_cost * (((meth_ch4_hr*13.9)/meth_capex_ref)**meth_sf) # [€]
meth_reac_opex = meth_reac_capex * meth_opex_fix / 100 # [€/yr]
meth_reac_el_cost = meth_reac_el_yr * el_price / 1000 # [€/yr]
meth_reac_opex_tot = meth_reac_opex + meth_reac_el_cost # [€/yr]
meth_capex = meth_elz_capex + meth_reac_capex # [€]
meth_opex = meth_elz_opex + meth_reac_opex # [€/yr]
meth_el_cost = meth_elz_el_cost + meth_reac_el_cost # [€/yr]
meth_opex_tot = meth_elz_opex_tot + meth_reac_opex_tot # [€/yr]
meth_bg_cost = bg_ch4_yr * 13.9 * bg_price / 1000 # [€/yr]
meth_bg_st_capex = bg_st_capex_cost * bg_st_days * 24 * bg_ch4_hr * 16 / 1000000 # [€] Biogas storage CAPEX
meth_bg_st_opex = upgr_bg_st_capex * bg_st_opex_fix / 100 # [€/yr]

# SMR
smr_capex = smr_capex_ref * smr_capex_cost * ((smr_h2_hr/smr_capex_ref)**smr_sf) # [€]
smr_opex = smr_capex * smr_opex_fix / 100 # [€/yr]
smr_el_cost = smr_el_yr * el_price / 1000 # [€/yr]
smr_opex_tot = smr_opex + smr_el_cost # [€/yr]
smr_bg_cost = bg_ch4_yr * 13.9 * bg_price / 1000 # [€/yr]
smr_bg_st_capex = bg_st_capex_cost * bg_st_days * 24 * bg_ch4_hr * 16 / 1000000 # [€] Biogas storage CAPEX
smr_bg_st_opex = smr_bg_st_capex * bg_st_opex_fix / 100 # [€/yr]

# SMR
esmr_capex = esmr_capex_ref * esmr_capex_cost * ((esmr_h2_hr/esmr_capex_ref)**esmr_sf) # [€]
esmr_opex = esmr_capex * esmr_opex_fix / 100 # [€/yr]
esmr_el_cost = esmr_el_yr * el_price / 1000 # [€/yr]
esmr_opex_tot = esmr_opex + esmr_el_cost # [€/yr]
esmr_bg_cost = bg_ch4_yr * 13.9 * bg_price / 1000 # [€/yr]
esmr_bg_st_capex = bg_st_capex_cost * bg_st_days * 24 * bg_ch4_hr * 16 / 1000000 # [€] Biogas storage CAPEX
esmr_bg_st_opex = esmr_bg_st_capex * bg_st_opex_fix / 100 # [€/yr]



""" CDR economics """ # (preliminary based on P3)
if carbon_scen == "storage":
    # Upgrading
    upgr_cdr_cost_tot = 120 * upgr_co2_cap_yr / 1000 # [€/yr]
    # Methanation
    meth_cdr_cost_tot = 0
    # SMR
    smr_cdr_cost_tot = 100 * smr_co2_cap_yr / 1000 # [€/yr]
    # e-SMR
    esmr_cdr_cost_tot = 80 * esmr_co2_cap_yr / 1000 # [€/yr]
    
elif carbon_scen == "use":
    # Upgrading
    upgr_cdr_cost_tot = 90 * upgr_co2_cap_yr / 1000 # [€/yr]
    # Methanation
    meth_cdr_cost_tot = 0
    # SMR
    smr_cdr_cost_tot = 70 * smr_co2_cap_yr / 1000 # [€/yr]
    # e-SMR
    esmr_cdr_cost_tot = 50 * esmr_co2_cap_yr / 1000 # [€/yr]

elif carbon_scen == "no":
    # Upgrading
    upgr_cdr_cost_tot = 0 * upgr_co2_cap_yr / 1000 # [€/yr]
    # Methanation
    meth_cdr_cost_tot = 0
    # SMR
    smr_cdr_cost_tot = 0 * smr_co2_cap_yr / 1000 # [€/yr]
    # e-SMR
    esmr_cdr_cost_tot = 0 * esmr_co2_cap_yr / 1000 # [€/yr]

upgr_cdr_inc = co2_value * upgr_co2_cap_yr / 1000 # [€/yr]
meth_cdr_inc = 0 
smr_cdr_inc = co2_value * smr_co2_cap_yr / 1000 # [€/yr]
esmr_cdr_inc = co2_value * esmr_co2_cap_yr / 1000 # [€/yr]



""" CDR climate impact """
if carbon_scen == "storage":
    # Upgrading
    upgr_cdr_str = upgr_co2_cap_yr * (1-co2_chain_leakage) # [kgCO2eq/yr]
    upgr_cdr_ems = 0 # [kgCO2eq/yr] (not implemented!)
    upgr_cdr_avo = 0 # [kgCO2eq/yr]
    upgr_cdr_bio_ems = upgr_co2_cap_yr * co2_chain_leakage # [kgCO2eq/yr]

    # Methanation
    meth_cdr_str = 0 
    meth_cdr_ems = 0
    meth_cdr_avo = 0
    meth_cdr_bio_ems = 0

    # SMR
    smr_cdr_str = smr_co2_cap_yr * (1-co2_chain_leakage) # [kgCO2eq/yr]
    smr_cdr_ems = 0 # [kgCO2eq/yr] (not implemented!)
    smr_cdr_avo = 0 # [kgCO2eq/yr]
    smr_cdr_bio_ems = smr_co2_cap_yr * co2_chain_leakage # [kgCO2eq/yr]

    # e-SMR
    esmr_cdr_str = esmr_co2_cap_yr * (1-co2_chain_leakage) # [kgCO2eq/yr]
    esmr_cdr_ems = 0 # [kgCO2eq/yr] (not implemented!)
    esmr_cdr_avo = 0 # [kgCO2eq/yr]
    esmr_cdr_bio_ems = esmr_co2_cap_yr * co2_chain_leakage # [kgCO2eq/yr]
    
elif carbon_scen == "use": # currently same as storage
    # Upgrading
    upgr_cdr_str = 0 # [kgCO2eq/yr]
    upgr_cdr_ems = 0 # [kgCO2eq/yr] (not implemented!)
    upgr_cdr_avo = upgr_co2_cap_yr * (1-co2_chain_leakage) # [kgCO2eq/yr]
    upgr_cdr_bio_ems = upgr_co2_cap_yr * co2_chain_leakage # [kgCO2eq/yr]

    # Methanation
    meth_cdr_str = 0 
    meth_cdr_ems = 0
    meth_cdr_avo = 0
    meth_cdr_bio_ems = 0

    # SMR
    smr_cdr_str = 0 # [kgCO2eq/yr]
    smr_cdr_ems = 0 # [kgCO2eq/yr] (not implemented!)
    smr_cdr_avo = smr_co2_cap_yr * (1-co2_chain_leakage) # [kgCO2eq/yr]
    smr_cdr_bio_ems = smr_co2_cap_yr * co2_chain_leakage # [kgCO2eq/yr]

    # e-SMR
    esmr_cdr_str = 0 # [kgCO2eq/yr]
    esmr_cdr_ems = 0 # [kgCO2eq/yr] (not implemented!)
    esmr_cdr_avo = esmr_co2_cap_yr * (1-co2_chain_leakage) # [kgCO2eq/yr]
    esmr_cdr_bio_ems = esmr_co2_cap_yr * co2_chain_leakage # [kgCO2eq/yr]

elif carbon_scen == "no":
    # Upgrading
    upgr_cdr_str = 0 # [kgCO2eq/yr]
    upgr_cdr_ems = 0 # [kgCO2eq/yr] (not implemented!)
    upgr_cdr_avo = 0
    upgr_cdr_bio_ems = upgr_co2_cap_yr

    # Methanation
    meth_cdr_str = 0 
    meth_cdr_ems = 0
    meth_cdr_avo = 0
    meth_cdr_bio_ems = 0

    # SMR
    smr_cdr_str = 0 # [kgCO2eq/yr]
    smr_cdr_ems = 0 # [kgCO2eq/yr] (not implemented!)
    smr_cdr_avo = 0
    smr_cdr_bio_ems = smr_co2_cap_yr

    # e-SMR
    esmr_cdr_str = 0 # [kgCO2eq/yr]
    esmr_cdr_ems = 0 # [kgCO2eq/yr] (not implemented!)
    esmr_cdr_avo = 0
    esmr_cdr_bio_ems = esmr_co2_cap_yr


""" Production costs """ # levelized cost of energy?
# Upgrading
upgr_prod_lcoe = kpi.lcoe(energy=upgr_ch4_yr*13.9/1000, capex=upgr_capex+upgr_bg_st_capex, opex=upgr_opex_tot+upgr_bg_cost+upgr_bg_st_opex+upgr_cdr_cost_tot, income=upgr_cdr_inc, lt=lifetime, dr=discount/100) # [€/MWh]
upgr_lcom = kpi.lcoe(energy=upgr_ch4_yr, capex=upgr_capex+upgr_bg_st_capex, opex=upgr_opex_tot+upgr_bg_cost+upgr_bg_st_opex+upgr_cdr_cost_tot, income=upgr_cdr_inc, lt=lifetime, dr=discount/100) # [€/kgCH4]
# Methanation
meth_prod_lcoe = kpi.lcoe(energy=meth_ch4_tot_yr*13.9/1000, capex=meth_capex+meth_bg_st_capex, opex=meth_opex_tot+meth_bg_cost+meth_bg_st_opex+meth_cdr_cost_tot, income=upgr_cdr_inc, lt=lifetime, dr=discount/100) # [€/MWh]
meth_lcom = kpi.lcoe(energy=meth_ch4_tot_yr, capex=meth_capex+meth_bg_st_capex, opex=meth_opex_tot+meth_bg_cost+meth_bg_st_opex+meth_cdr_cost_tot, income=meth_cdr_inc, lt=lifetime, dr=discount/100) # [€/kgCH4]
# SMR
smr_prod_lcoe = kpi.lcoe(energy=smr_h2_yr*33.3/1000, capex=smr_capex+smr_bg_st_capex, opex=smr_opex_tot+smr_bg_cost+smr_bg_st_opex+smr_cdr_cost_tot, income=smr_cdr_inc, lt=lifetime, dr=discount/100) # [€/MWh]
smr_lcoh = kpi.lcoe(energy=smr_h2_yr, capex=smr_capex+smr_bg_st_capex, opex=smr_opex_tot+smr_bg_cost+smr_bg_st_opex+smr_cdr_cost_tot, income=smr_cdr_inc, lt=lifetime, dr=discount/100) # [€/kgCH4]
# e-SMR
esmr_prod_lcoe = kpi.lcoe(energy=esmr_h2_yr*33.3/1000, capex=esmr_capex+esmr_bg_st_capex, opex=esmr_opex_tot+esmr_bg_cost+esmr_bg_st_opex+esmr_cdr_cost_tot, income=esmr_cdr_inc, lt=lifetime, dr=discount/100) # [€/MWh]
esmr_lcoh = kpi.lcoe(energy=esmr_h2_yr, capex=esmr_capex+esmr_bg_st_capex, opex=esmr_opex_tot+esmr_bg_cost+esmr_bg_st_opex+esmr_cdr_cost_tot, income=esmr_cdr_inc, lt=lifetime, dr=discount/100) # [€/kgCH4]



""" Production climate impact """
# Upgrading
upgr_prod_ems = (bg_ch4_yr * bg_ems / 1000) + (upgr_el_yr * el_ems / 1000) + upgr_cdr_ems # [kgCO2eq/yr]
upgr_prod_nci = upgr_prod_ems - upgr_cdr_str # [kgCO2eq/yr]
# Methanation
meth_prod_ems = (bg_ch4_yr * bg_ems / 1000) + (meth_el_yr * el_ems / 1000) + meth_cdr_ems # [kgCO2eq/yr]
meth_prod_nci = meth_prod_ems - meth_cdr_str # [kgCO2eq/yr]
# SMR
smr_prod_ems = (bg_ch4_yr * bg_ems / 1000) + (smr_el_yr * el_ems / 1000) + smr_cdr_ems # [kgCO2eq/yr]
smr_prod_nci = smr_prod_ems - smr_cdr_str # [kgCO2eq/yr]
# e-SMR
esmr_prod_ems = (bg_ch4_yr * bg_ems / 1000) + (esmr_el_yr * el_ems / 1000) + esmr_cdr_ems # [kgCO2eq/yr]
esmr_prod_nci = esmr_prod_ems - esmr_cdr_str # [kgCO2eq/yr]


""" Distribution """
# Compressed road distribution


# Liquefied road distribution
# Upgrading
upgr_ch4_liq_el_yr = ch4_liq_el_dem * upgr_ch4_yr # [kWh/yr]
upgr_liq_capex = (bg_flh/flh) * ch4_liq_capex_cost * upgr_ch4_hr * ((ch4_liq_capex_ref/upgr_ch4_hr)**ch4_liq_sf) # [€]
upgr_liq_opex = upgr_liq_capex * ch4_liq_opex_fix / 100 # [€/yr]
upgr_liq_el_cost = upgr_ch4_liq_el_yr * el_price / 1000 # [€/yr]
upgr_liq_opex_tot = upgr_liq_opex + upgr_liq_el_cost # [€/yr]
upgr_liq_dist_cost = lch4_road_cost * upgr_ch4_yr / 1000 # [€/yr]
# Methanation
meth_ch4_liq_el_yr = ch4_liq_el_dem * meth_ch4_yr # [kWh/yr]
meth_liq_capex = (bg_flh/flh) * ch4_liq_capex_cost * meth_ch4_hr * ((ch4_liq_capex_ref/meth_ch4_hr)**ch4_liq_sf) # [€]
meth_liq_opex = meth_liq_capex * ch4_liq_opex_fix / 100 # [€/yr]
meth_liq_el_cost = meth_ch4_liq_el_yr * el_price / 1000 # [€/yr]
meth_liq_opex_tot = meth_liq_opex + upgr_liq_el_cost # [€/yr]
meth_liq_dist_cost = lch4_road_cost * meth_ch4_yr / 1000 # [€/yr]
# SMR
smr_h2_liq_el_yr = h2_liq_el_dem * smr_h2_yr # [kWh/yr]
smr_liq_capex = (bg_flh/flh) * h2_liq_capex_cost * smr_h2_hr * ((h2_liq_capex_ref/smr_h2_hr)**h2_liq_sf) # [€]
smr_liq_opex = smr_liq_capex * h2_liq_opex_fix / 100 # [€/yr]
smr_liq_el_cost = smr_h2_liq_el_yr * el_price / 1000 # [€/yr]
smr_liq_opex_tot = smr_liq_opex + smr_liq_el_cost # [€/yr]
smr_liq_dist_cost = lh2_road_cost * smr_h2_yr / 1000 # [€/yr]
# e-SMR
esmr_h2_liq_el_yr = h2_liq_el_dem * esmr_h2_yr # [kWh/yr]
esmr_liq_capex = (bg_flh/flh) * h2_liq_capex_cost * esmr_h2_hr * ((h2_liq_capex_ref/esmr_h2_hr)**h2_liq_sf) # [€]
esmr_liq_opex = esmr_liq_capex * h2_liq_opex_fix / 100 # [€/yr]
esmr_liq_el_cost = esmr_h2_liq_el_yr * el_price / 1000 # [€/yr]
esmr_liq_opex_tot = esmr_liq_opex + esmr_liq_el_cost # [€/yr]
esmr_liq_dist_cost = lh2_road_cost * esmr_h2_yr / 1000 # [€/yr]



""" Distribution costs """ # levelized cost of energy for dist and prod + dist
# Compressed road distribution


# Liquefied road distribution
# Upgrading
upgr_dist_liq_lcoe = kpi.lcoe(energy=upgr_ch4_yr*13.9/1000, capex=upgr_liq_capex, opex=upgr_liq_opex_tot+upgr_liq_dist_cost, income=0, lt=lifetime, dr=discount/100) # [€/MWh]
upgr_liq_lcoe = upgr_prod_lcoe + upgr_dist_liq_lcoe # [€/MWh]
# Methanation
meth_dist_liq_lcoe = kpi.lcoe(energy=meth_ch4_yr*13.9/1000, capex=meth_liq_capex, opex=meth_liq_opex_tot+meth_liq_dist_cost, income=0, lt=lifetime, dr=discount/100) # [€/MWh]
meth_liq_lcoe = meth_prod_lcoe + meth_dist_liq_lcoe # [€/MWh]
# SMR
smr_dist_liq_lcoe = kpi.lcoe(energy=smr_h2_yr*13.9/1000, capex=smr_liq_capex, opex=smr_liq_opex_tot+smr_liq_dist_cost, income=0, lt=lifetime, dr=discount/100) # [€/MWh]
smr_liq_lcoe = smr_prod_lcoe + smr_dist_liq_lcoe # [€/MWh]
# e-SMR
esmr_dist_liq_lcoe = kpi.lcoe(energy=esmr_h2_yr*13.9/1000, capex=esmr_liq_capex, opex=esmr_liq_opex_tot+esmr_liq_dist_cost, income=0, lt=lifetime, dr=discount/100) # [€/MWh]
esmr_liq_lcoe = esmr_prod_lcoe + esmr_dist_liq_lcoe # [€/MWh]


""" Distribution emissions """ # Not implemented
# Compressed road distribution


# Liquefied road distribution
# Upgrading
upgr_dist_liq_nci = 0
# Methanation
meth_dist_liq_nci = 0
# SMR
smr_dist_liq_nci = 0 
# e-SMR
esmr_dist_liq_nci = 0



""" End-use costs """ # (should define costs by CH4/H2 systems, and reference systems) ()levelized cost of energy for prod + dist + use?)

# Heavy-duty road transport



""" End-use climate impact """

# Heavy-duty road transport



""" Total supply chain cost """ # (should also include end-use, if it has any costs)

# Upgrading
upgr_liq_lcoe_tot = upgr_prod_lcoe + upgr_dist_liq_lcoe # [€/MWh]
# Methanation
meth_liq_lcoe_tot = meth_prod_lcoe + meth_dist_liq_lcoe # [€/MWh]
# SMR
smr_liq_lcoe_tot = smr_prod_lcoe + smr_dist_liq_lcoe # [€/MWh]
# e-SMR
esmr_liq_lcoe_tot = esmr_prod_lcoe + esmr_dist_liq_lcoe # [€/MWh]


""" Total supply chain emissions """ # (should also include end-use, if it has any emissions)

# Upgrading
upgr_liq_nci_tot = upgr_prod_nci + upgr_dist_liq_nci # [kgCO2eq/yr]
upgr_liq_nci = upgr_liq_nci_tot / (upgr_ch4_yr*13.9/1000) # [kgCO2eq/MWh]
# Methanation
meth_liq_nci_tot = meth_prod_nci + meth_dist_liq_nci # [kgCO2eq/yr]
meth_liq_nci = meth_liq_nci_tot / (meth_ch4_yr*13.9/1000) # [kgCO2eq/MWh]
# SMR
smr_liq_nci_tot = smr_prod_nci + smr_dist_liq_nci # [kgCO2eq/yr]
smr_liq_nci = smr_liq_nci_tot / (smr_h2_yr*13.9/1000) # [kgCO2eq/MWh]
# e-SMR
esmr_liq_nci_tot = esmr_prod_nci + esmr_dist_liq_nci # [kgCO2eq/yr]
esmr_liq_nci = esmr_liq_nci_tot / (esmr_h2_yr*13.9/1000) # [kgCO2eq/MWh]



""" End-use operation """ # (storages for e.g. electricity? Also based on price curves?) (how to consider CAPEX differences?)

# Heavy-duty road transport (100 km)
# CH4
# Upgrading
upgr_liq_hdr_ch4_fuel_cost = hdr_ch4_cons * upgr_liq_lcoe_tot # [€/100km]
upgr_liq_hdr_ch4_fuel_nci = hdr_ch4_cons * upgr_liq_nci # [€/100km]
# Methanation
meth_liq_hdr_ch4_fuel_cost = hdr_ch4_cons * meth_liq_lcoe_tot # [€/100km]
meth_liq_hdr_ch4_fuel_nci = hdr_ch4_cons * meth_liq_nci # [€/100km]
# H2
# SMR
smr_liq_hdr_h2_fuel_cost = hdr_h2_cons * smr_liq_lcoe_tot # [€/100km]
smr_liq_hdr_h2_fuel_nci = hdr_h2_cons * smr_liq_nci # [€/100km]
# e-SMR
esmr_liq_hdr_h2_fuel_cost = hdr_h2_cons * esmr_liq_lcoe_tot # [€/100km]
esmr_liq_hdr_h2_fuel_nci = hdr_h2_cons * esmr_liq_nci # [€/100km]

# Reference (diesel)
hdr_diesel_fuel_cost = hdr_diesel_cons * hdr_diesel_price # [€/100km]
hdr_diesel_fuel_nci = hdr_diesel_cons * diesel_ems # [kgCO2eq/100km]


""" Carbon abatement costs """

# Upgrading
# Liquefaction
# Heavy-duty road transport
upgr_liq_hdr_cac = (upgr_liq_hdr_ch4_fuel_cost - hdr_diesel_fuel_cost) / ((hdr_diesel_fuel_nci - upgr_liq_hdr_ch4_fuel_nci)/1000) # [€/tCO2eq]

# Methanation
# Liquefaction
# Heavy-duty road transport
meth_liq_hdr_cac = (meth_liq_hdr_ch4_fuel_cost - hdr_diesel_fuel_cost) / ((hdr_diesel_fuel_nci - meth_liq_hdr_ch4_fuel_nci)/1000) # [€/tCO2eq]

# SMR
# Liquefaction
# Heavy-duty road transport
smr_liq_hdr_cac = (smr_liq_hdr_h2_fuel_cost - hdr_diesel_fuel_cost) / ((hdr_diesel_fuel_nci - smr_liq_hdr_h2_fuel_nci)/1000) # [€/tCO2eq]

# e-SMR
# Liquefaction
# Heavy-duty road transport
esmr_liq_hdr_cac = (esmr_liq_hdr_h2_fuel_cost - hdr_diesel_fuel_cost) / ((hdr_diesel_fuel_nci - esmr_liq_hdr_h2_fuel_nci)/1000) # [€/tCO2eq]

























