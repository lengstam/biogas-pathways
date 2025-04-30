# -*- coding: utf-8 -*-
"""
Created on Fri Apr 25 13:02:30 2025

@author: enls0001
"""

"""
Script defining technological pathways and background system scenarios for analysis.
Version: 0.1
"""

"""
Comments:
    -
"""

from itertools import product
from scenario_simulation import Scenario

""" Defining technological pathways """
# Methane conversion technologies (all not implemented)
    # Upgrading: amine scrubbing (upgr_as), membrane (upgr_me)
    # Methanation: (meth) + biological (bio) or catalytic (cat) + biogas (bg) or direct air capture (dac) + electrolyzer type (pem) or (alk)
# Hydrogen conversion technologies (all not implemented)
    # Steam methane reforming: biogas (smr_gf_bg), biomethane (smr_gf_bm), biogas electrified (smr_el_bg), biomethane electrified (smr_el_bm)
    # Methane pyrolysis: plasma (mp_pla)
    # Electrolysis: proton-exchange membrane (elz_pem), alkaline (elz_alk)

conversion = ['upgr_as','meth_bio_bg_pem','smr_gf_bg','smr_el_bm','mp_pla']

# Distribution technologies (all not implemented)
    # Road: compressed gas (cmp_road), liquefied gas (liq_road)
    # Grid: existing grid (ext_grid), new grid (new_grid) [should pressure vary?]
    
distribution = []

# End-uses (all not implemented)
    # Transport: heavy-duty road (hdr), maritime shipping (shp; H2 > methanol?)
    # Industry: heat (heat_ind), steel (st_ind), ammonia (nh3_ind), methanol (meoh_ind)
    # Electricity: balancing/peak demand (bal_el), combined heat and power (chp)
    
end_use = []

""" Defining background system scenarios """
# Biogas: small-scale (sml), large-scale (lrg)
biogas = ['sml','lrg']
# Gas: methane-based (ch4), hydrogen-based (h2), no gas infrastructure (no) [is the last one needed?]
gas = ['ch4','h2']
# Electricity: low intermittency (li), high intermittency (hi)
el = ['li','hi']
# Carbon: less developed low value (low), more developed high value (high)
carbon = ['low','hgh']
# Location/distance: on-site (ons), short (srt), long (lng) [for on-site, is some transport there needed? either gas or substrate?]
distance = ['ons','srt','lng']
# Time: short-term (st), mid-term (mt), long-term (lt)
time = ['lt']

# Create a dictionary of scenario classes based on combinations of all included background system alternatives
options = [biogas, gas, el, carbon, distance, time]
all_scenarios = [list(i) for i in product(*options)]
scenarios = {f"S{i}": Scenario(f"Scenario {i}", *scen, conversion, distribution, end_use) for i, scen in enumerate(all_scenarios, start=1)}

# Analyze pathway performance in each scenario
for name, scen in scenarios.items():
    scen.analysis()



# Plot...























