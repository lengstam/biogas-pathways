# -*- coding: utf-8 -*-
"""
Created on Fri Apr 25 13:02:30 2025

@author: enls0001
"""

"""
Script defining technological pathways and background system scenarios for analysis.
Version: 0.1

How to use:
    Define biogas conversion, distribution, and end-use technologies using their respective abbreviations
    in the "conversion", "distribution", and "end_use" lists. Similarly, define background system scenarios
    for "biogas", "gas" (infrastructure), "el" (electricity), "carbon", "distance", and "time".
    
    Access reults by specifying scenario (by name, see further down) and pathway (specified as follows:
    "conversion__distribution__end_use" ) according to the following line:
        scenarios[scen].pathways[pw]
    
    To see the content of all scenarios, check the variable "scenario_info"
        
"""

"""
Comments:
    - MP achieves clearly highest emission reduction, why?
        - PROBABLY DUE TO MORE NEGATIVE EMISSIONS PER UNIT H2, DUE TO LOWER PRODUCTION
        - GET SAME PROBLEM FOR HDR WHEN CONSUMING LESS FUEL IN FUTURE SCENARIO, AS IT LEADS TO LESS NEGATIVE EMISSIONS
        - BASELINE IS LIKELY WRONG, NEED TO RELATE TO INTIAL AMOUNT OF BIOGAS SOMEHOW?
    - Should fossil-free transport fuels be assumed in the future?
    - Is CCS cost a possible reference cost?
    - Focus on energy carrier, not necessarily use, i.e. CH4 conversion to H2 at use site an option?
        - In some cases (e.g. ammonia, and partly methanol), CH4 essentially means on-site H2 production
        - Would need to combine CH4 distribution with H2 production and use?
            - Preliminary gas scenario based on this added (but not implemented)
            - But maye automatically inplied in some sectors, as mentioned?
    - Is size of demand (plant/infrastructure) relevant? (used in Shafiee and Schrag, 2024)
        - Also varaibility of demand, at least for balancing electricity generation
    - If we also vary in time, maybe we should not use scaling factors, but rather fixed costs at small
      and large scale production etc? Means we don't need learning rates either, but could assume for future
      based on literature estimates
    - CCS possible for large-scale methane use?
    - Heat integration possible for on-site gas production (at demand)?
    - Should diesel price be w/ or w/o taxes? Make sure it is the same in all pathway classes!
    - Should connect all discount rates to simplify senstivity analysis
    - Greenfield or brownfield costs, especially for reference cases?
"""

from itertools import product
from scenario_simulation import Scenario
import plotting as plot
import matplotlib.pyplot as plt
import numpy as np

""" Defining technological pathways """
# Methane conversion technologies (all not implemented)
    # Upgrading: amine scrubbing (upgr_as), membrane (upgr_me)
    # Methanation: (meth) + biological (bio) or catalytic (cat) + biogas (bg) or direct air capture (dac) + electrolyzer type (pem) or (alk)
# Hydrogen conversion technologies (all not implemented)
    # Steam methane reforming: biogas (smr_gf_bg), biomethane (smr_gf_bm), biogas electrified (smr_el_bg), biomethane electrified (smr_el_bm)
    # Methane pyrolysis: plasma (mp_pla)
    # Electrolysis: proton-exchange membrane (elz_pem), alkaline (elz_alk)

conversion = ['upgr_as','meth_bio_bg_pem','smr_gf_bg','smr_el_bm','mp_pla','elz_pem']

# Distribution technologies (all not implemented)
    # Road: compressed gas (road_cmp), liquefied gas (road_liq)
    # Grid: existing grid (grid_ext), new grid (grid_new), refurbished grid (grid_ref) [should pressure vary?]
    
distribution = ['road_liq','road_cmp','grid_new','grid_ref','grid_ext']

# End-uses (all not implemented)
    # Transport: heavy-duty road (hdr), maritime shipping (shp), maritime shipping methanol-based (meoh_shp)
    # Industry: heat (ht), steel (stl), ammonia/fertilizer (nh3), methanol (meoh_ind)
    # Electricity: balancing/peak demand (bal_el), combined heat and power (chp)
    
end_use = ['hdr','stl','nh3']

""" Defining background system scenarios """
# Biogas: small-scale (sml), large-scale (lrg)
biogas = ['sml','lrg']
# Gas: methane-based (ch4), hydrogen-based (h2), methane as hydrogen carrier (ch4-h2; not implemented)
gas = ['ch4','h2']
# Electricity: low intermittency (li), high intermittency (hi)
el = ['li','hi']
# Carbon: less developed low value (low), more developed high value (high)
carbon = ['low','hgh']
# Location/distance: on-site (ons), short (srt), long (lng) [for on-site, is some transport there needed? either gas or substrate?]
distance = ['ons','srt','lng']
# Time: short-term (st), mid-term (mt), long-term (lt)
time = ['st','lt']

# Create a dictionary of scenario classes based on combinations of all included background system alternatives
options = [biogas, gas, el, carbon, distance, time]
all_scenarios = [list(i) for i in product(*options)]
scenarios = {f"S{i}": Scenario(f"Scenario {i}", *scen, conversion, distribution, end_use) for i, scen in enumerate(all_scenarios, start=1)}
scenario_info = {}

""" Analysis """
for name, scen in scenarios.items(): # Analyze pathway performance in each scenario
    scen.analysis()
    scenario_info[name] = scen.describe()

""" Plotting """
# Plot cost vs. emissions difference
scen_plot = [] # Define specific scenario parameters to highlight
pw_plot = ['mp_pla','nh3'] # Define specific pathways to highlight
plot.cost_ems(scenarios, scen_plot, pw_plot)

# Plot cost breakdown for selected scenario/pathway
scen_plot = ['lrg','ch4','li','hgh','lng','lt'] # Define scenario
pw_plot = ['mp_pla','road_cmp','hdr'] # Define pathway [conversion, distribution, end-use]
plot.breakdown(scenarios, scen_plot, pw_plot)








