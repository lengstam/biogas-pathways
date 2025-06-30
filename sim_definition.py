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
    
    The optimal pathway for each scenario, end-use and KPI are found in "KPI_end_use"
        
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
            - But maye automatically inplied in some sectors, as mentioned?
    - Is size of demand (plant/infrastructure) relevant? (used in Shafiee and Schrag, 2024)
        - Also varaibility of demand, at least for balancing electricity generation
        - How to deal with relatively small amount of biogas compared to most demands?
    - If we also vary in time, maybe we should not use scaling factors, but rather fixed costs at small
      and large scale production etc? Means we don't need learning rates either, but could assume for future
      based on literature estimates
    - CCS possible for large-scale methane use?
        - E.g. ammonia and methanol production
    - Heat integration possible for on-site gas production (at demand)?
    - Should diesel price be w/ or w/o taxes? Make sure it is the same in all pathway classes!
        - Fossil fuel prices key sensitivity parameter!
    - Should connect all discount rates to simplify senstivity analysis
    - Greenfield or brownfield costs, especially for reference cases?
        - Also size of plants? Does it make sense to assume that biogas fulfills only a fraction of the gas demand?
        - Could assume newly constructed plants w/ CCS in 2050? But existing plants in 2025? Unfair?
        - See e.g. Skribbe et al., 2024: decommissioning/retrofit current plants in near future
        - Could have it as a sort of sensitivity analysis, showing both w/ and w/o new infrastructure costs when relevant?
    - What about comparing with other low-carbon options?
        - Could have CACfossil and CAC-LC?
    - Could be interesting to keep end-uses separate and investigate H2 vs. CH4 for each of them individually?
        - But probably makes them the main focus. Do we want that?
    - Should the cost of DAC also be linked to the carbon scenario? e-methanol should be cheaper e.g?
    - Maybe operational flexibility should be part of the conversion pathway rather than a background scenario?
        - Would be a way of implementing it only for the relevant (electricity consuming) technologies
    - Should CAC also be related to amount of biogas somehow? Does it impact the actual value?
"""

from itertools import product
from scenario_simulation import Scenario
import plotting as plot
import other
import pandas as pd

""" Defining technological pathways """
# Methane conversion technologies
    # Upgrading: amine scrubbing (upgr_as), membrane (upgr_me)
    # Methanation: (meth) + biological (bio) or catalytic (cat) + biogas (bg) or direct air capture (dac) + electrolyzer type (pem) or (alk)
# Hydrogen conversion technologies
    # Steam methane reforming: biogas (smr_gf_bg), biomethane (smr_gf_bm), biogas electrified (smr_el_bg), biomethane electrified (smr_el_bm)
    # Methane pyrolysis: plasma (mp_pla)
    # Electrolysis: proton-exchange membrane (elz_pem), alkaline (elz_alk)

# Consider creating a separate list, and overall run, for the reference technologies?
# Consider including operational flexibility as part of the conversion technologies instead of backgroud system!
conversion = ['upgr_as','meth_bio_bg_pem','smr_gf_bg','smr_el_bm','mp_pla']

# Distribution technologies (to be implemented as part of gas infrastructure scenarios)
    # Road: compressed gas (road_cmp), liquefied gas (road_liq)
    # Grid: existing grid (grid_ext), new grid (grid_new), refurbished grid (grid_ref) [should pressure vary?]
    
distribution = ['road_liq','road_cmp','grid_new','grid_ref','grid_ext']

# End-uses (all not implemented)
    # Transport: heavy-duty road (hdr), maritime shipping (shp), maritime shipping methanol-based (meoh_shp)
    # Industry: heat (ht), steel (stl), ammonia/fertilizer (nh3), methanol (meoh)
    # Electricity: balancing/peak demand (pow), combined heat and power (chp)
    
end_use = ['hdr','stl','nh3','meoh','pow']

""" Defining background system scenarios """
# Biogas: small-scale (sml), large-scale (lrg)
biogas = ['sml','lrg']
# Gas: methane-based (ch4), hydrogen-based (h2), no grid (nan) methane as hydrogen carrier (ch4-h2; not implemented)
gas = ['ch4','h2']
# Electricity: low intermittency (li), high intermittency (hi) (consider simply having higher and lower prices, if flexibility is put in pathways)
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
# Create dataframes for optimal pathway storage {scenario: {end-use: (pathway, KPI)}}
opt_pw_cac = {} # Optimum based on CAC
opt_pw_nci = {} # Optimum based on NCI

""" Analysis """
# Run simulation
for name, scen in scenarios.items():
    # Analyze pathway performance in each scenario
    scen.analysis()
    # Save scenario descriptions
    opt_pw_cac[scen.describe()] = {}
    opt_pw_nci[scen.describe()] = {}
    # Extract best pathway for each end-use and scenario
    for path, kpis in scen.pathways.items():
        end_use = path.split('__')[2] # Define end-use
        # CAC analysis 
        cac = kpis.get('CAC') # Store CAC
        min_cac = opt_pw_cac[scen.describe()].get(end_use) # Current minimum CAC
        if min_cac is None or cac < min_cac[1]:
            opt_pw_cac[scen.describe()][end_use] = (path, cac)
        # NCI analysis 
        nci = kpis.get('NCI') # Store NCI
        min_nci = opt_pw_nci[scen.describe()].get(end_use) # Current minimum NCI
        if min_nci is None or nci < min_nci[1]:
            opt_pw_nci[scen.describe()][end_use] = (path, nci)
            
# Create dataframes per end-use
results_cac = other.dict_to_df(opt_pw_cac, 'CAC')
results_nci = other.dict_to_df(opt_pw_nci, 'NCI')    

""" Plotting """
# Plot cost vs. emissions difference
scen_plot = ['hgh'] # Define specific scenario parameters to highlight
pw_plot = [] # Define specific pathways to highlight
plot.cost_ems(scenarios, scen_plot, pw_plot)

# Plot cost breakdown for selected scenario/pathway
scen_plot = ['lrg','ch4','li','hgh','lng','lt'] # Define scenario
pw_plot = ['mp_pla','road_cmp','hdr'] # Define pathway [conversion, distribution, end-use]
plot.breakdown(scenarios, scen_plot, pw_plot)








