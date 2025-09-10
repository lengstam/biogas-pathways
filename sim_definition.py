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
To do:
    - A method for determining the electricity and/or carbon price that makes biogas competitive compared to low-carbon alternatives?

Comments:
    - WHY THE INTERNAL RANKING WITHIN THE SAME GAS DIFFER FOR DIFFERENT END-USES?
        - Some of the OPEX is electricity? (and CAPEX, if included)
    - Should fossil-free transport fuels be assumed in the future?
    - Is CCS cost a possible reference cost?
        - Also for large-scale methane use?
        - E.g. ammonia and methanol production
        - Reference low-carbon alternative perhaps?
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
    - Heat integration possible for on-site gas production (at demand)?
        - Also for upgrading before SMR/MP! (i.e. remove certain amount of heat cost/emissions)
    - Should diesel price be w/ or w/o taxes? Make sure it is the same in all pathway classes!
        - Fossil fuel prices key sensitivity parameter!
    - Should connect all discount rates to simplify senstivity analysis
    - Greenfield or brownfield costs, especially for reference cases?
        - Also size of plants? Does it make sense to assume that biogas fulfills only a fraction of the gas demand?
        - Could assume newly constructed plants w/ CCS in 2050? But existing plants in 2025? Unfair?
        - See e.g. Skribbe et al., 2024: decommissioning/retrofit current plants in near future
        - Could have it as a sort of sensitivity analysis, showing both w/ and w/o new infrastructure costs when relevant?
    - Could be interesting to keep end-uses separate and investigate H2 vs. CH4 for each of them individually?
        - But probably makes them the main focus. Do we want that?
    - Should the cost of DAC also be linked to the carbon scenario? e-methanol should be cheaper e.g?
    - Should CAC also be related to amount of biogas somehow? Does it impact the actual value?
    - Biogas storage could be double counted when included in economics funciton in reforming and pyrolysis, and for electrolysis in methanation!!!
    - Hydrogen/methane storage after conversion may be needed for flexible operation?
        - If implemented, it should impact distribution, which is now based on higher hourly rates for flex systems
        - Currently only biogas/biomethane storage before is assumed
        - Also need to sort out BG storage for technologies where upgrading is not used before conversion (currently assuming a simple factor increase)
    - Methanation flexibility: only electrolyzer or also methanation reactor (currently the latter)?
    - Should emissions be discounted?
    - Should there be a cost for CO2 emissions?
    - How should the alternative CH4/H2 production be defined from a cost/size perspective?
        - Should it be assumed to be on-site? If not, what distribution to consider?
        - Should it operate flexibly or not?
        - An option is to simply set a given LCOH in short and long term? But more complicated for e-CH4
        - Maybe the more interesting point would be to find LCOE/H above which we are competitive?
            - But that's obvious from conv+dist costs?
    - Consider making DAC more detailed if it's going to play a role in alternative systems
        - With it's own electricity consumption for example, since methanation w/ DAC is now not as affected by high prices as electrolysis
    - Post-conversion storage only necessary for road distribution? Or is it at all?
    - Problem with a-CAC: methanation often has higher emissions than alternatives, leading to large negative values.
        - Solution: manually chack whether emissions are larger and assign a very high positive value instead!
        - There is still the case when it is cheaper but has only slightly higher emissions, typical negative CAC issue.
            - Have to simply see which have negative CAC and determine manually!
    - BCI: methanation can be cheapest, but not lowest emissions and thus higher CAC
        - Solution: base emission reduction on biogas input???
        - Or something about system excpansion/credits for extra production?
    - Why is BCMP lower for MP than for SMR? (should be highest?)
    - Why is BCMP lower for MET than for UP except for shipping?
    - Should the low-carbon alternative only consider electrification and the same gas+
        - I.e. only compare H2 pathways to e-H2?
    - Could simply compare CACs with low-carbon alternatives?
        - Would then need to do so for all pathways, not only check the minimum!
        - Could make bar/line charts as I already have!
    - Consider separating SMR and e-SMR more clearly to be able to seaparate them also in plots!
        - Could do it without changing the model by making a temporary pathway string in the scenario and then changing it back?
    - Implement LCCA
        - NPC/lifetime emission reduction
        - IS d_ems_mwh CORRECTLY CALCULATED??!!
            - Do the achieved values make sense?
"""

from itertools import product
from scenario_simulation import Scenario
import plotting as plot
import other
import pandas as pd
import kpis as kpi
import matplotlib.pyplot as plt
import math
import os

""" Defining technological pathways """
# Methane conversion technologies
    # Upgrading: (upgr) + amine scrubbing (as) or membrane (me) + baseload (base) or flexible operation (flex)
    # Methanation: (meth) + biological (bio) or catalytic (cat) + biogas (bg) or direct air capture (dac) + electrolyzer type (pem) or (alk) + baseload (base) or flexible operation (flex)
# Hydrogen conversion technologies
    # Steam methane reforming: (smr) + gas-fired (gf) or electrified (el) + biogas (bg) or biomethane (bm) + baseload (base) or flexible operation (flex)
    # Methane pyrolysis: (mp) + plasma (pla) + baseload (base) or flexible operation (flex)
    # Electrolysis: proton-exchange membrane (elz_pem), alkaline (elz_alk) + baseload (base) or flexible operation (flex)

# Consider creating a separate list, and overall run, for the reference technologies?
# Consider including operational flexibility as part of the conversion technologies instead of backgroud system!
conversion = ['upgr_as_base','meth_bio_bg_pem_base', 'meth_bio_bg_pem_flex','smr_gf_bg_base','smr_el_bg_base', 'smr_el_bg_flex','mp_pla_base', 'mp_pla_flex']

# Distribution technologies (to be implemented as part of gas infrastructure scenarios)
    # Road: compressed gas (road_cmp), liquefied gas (road_liq)
    # Grid: existing grid (grid_ext), new grid (grid_new), refurbished grid (grid_ref) [should pressure vary?]
    
distribution = ['road_liq','road_cmp','grid_ext']

# End-uses
    # Transport: heavy-duty road (hdr), maritime shipping (shp), aviation? (avi)
    # Industry: heat (iht, not implemented!), steel (stl), ammonia/fertilizer (nh3), methanol (meoh)
    # Electricity: balancing/peak demand (pow), combined heat and power (chp)
    
end_use = ['hdr','nh3','meoh','pow','shp']#,'chp','stl']

""" Defining background system scenarios """
# Biogas: small-scale (sml), large-scale (lrg)
biogas = ['lrg']
# Gas: methane-based (ch4), hydrogen-based (h2), no grid (nan) methane as hydrogen carrier (ch4-h2; not implemented)
gas = ['ch4','h2']
# Electricity: low intermittency (li), high intermittency (hi) (currently only low/high prices)
el = ['li','hi']
# Carbon: less developed low value (low), more developed high value (high)
carbon = ['low','hgh']
# Location/distance: on-site (ons), short (srt), long (lng) [for on-site, is some transport there needed? either gas or substrate?]
distance = ['lng']
# Time: short-term (st), mid-term (mt), long-term (lt)
time = ['st','lt']

# Create a dictionary of scenario classes based on combinations of all included background system alternatives
options = [biogas, gas, el, carbon, distance, time]
all_scenarios = [list(i) for i in product(*options)]
scenarios = {f"S{i}": Scenario(f"Scenario {i}", *scen, conversion, distribution, end_use) for i, scen in enumerate(all_scenarios, start=1)}
# Create dataframes for optimal pathway storage {scenario: {end-use: (pathway, KPI)}}
opt_pw_cac = {} # Optimum based on CAC
opt_pw_lcca = {} # Optimum based on NCI
opt_pw_bcmp = {} # Optimum based on BCMP
opt_pw_bci_el = {} # Optimum based on BCI
opt_pw_bci_elz = {} # Optimum based on BCI
opt_pw_bci_meth = {} # Optimum based on BCI
opt_pw_dcac_el = {} # Optimum based on a-CAC
opt_pw_dcac_elz = {} # Optimum based on a-CAC
opt_pw_dcac_meth = {} # Optimum based on a-CAC

""" Analysis """
# Run simulation
print('Analyzing scenarios')
for name, scen in scenarios.items():
    # print(f"Analyzing {scen.name}/{len(scenarios)}", end="\r", flush=True)
    # Analyze pathway performance in each scenario
    scen.analysis(cac_mode='opex')
    # Save scenario descriptions
    opt_pw_cac[scen.describe()] = {}
    opt_pw_lcca[scen.describe()] = {}
    opt_pw_bcmp[scen.describe()] = {}
    opt_pw_bci_el[scen.describe()] = {}
    opt_pw_bci_elz[scen.describe()] = {}
    opt_pw_bci_meth[scen.describe()] = {}
    opt_pw_dcac_el[scen.describe()] = {}
    opt_pw_dcac_elz[scen.describe()] = {}
    opt_pw_dcac_meth[scen.describe()] = {}
    # Extract best pathway for each end-use, scenario and KPI (make a function for this in kpis.py?)
    for path, kpis in scen.pathways.items():
        end_use = path.split('__')[2] # Define end-use
        # CAC analysis 
        cac = kpis.get('CAC') # Store CAC
        min_cac = opt_pw_cac[scen.describe()].get(end_use) # Current minimum CAC
        if min_cac is None or cac < min_cac[1]:
            opt_pw_cac[scen.describe()][end_use] = (path, cac)
        # CAC-BG analysis (replace with other KPI?)
        lcca = kpis.get('LCCA') # Store LCCA
        min_lcca = opt_pw_lcca[scen.describe()].get(end_use) # Current minimum LCCA
        if min_lcca is None or lcca < min_lcca[1]:
            opt_pw_lcca[scen.describe()][end_use] = (path, lcca)
        # BCMP analysis
        bcmp = kpis.get('BCMP') # Store NCI
        max_bcmp = opt_pw_bcmp[scen.describe()].get(end_use) # Current maximum BCMP
        if max_bcmp is None or bcmp > max_bcmp[1]:
            opt_pw_bcmp[scen.describe()][end_use] = (path, bcmp)
        # BCI analysis
        bci_el = kpis.get('BCI (EL)') # Store NCI
        bci_elz = kpis.get('BCI (e-H2)') # Store NCI
        bci_meth = kpis.get('BCI (e-CH4)') # Store NCI
        min_bci_el = opt_pw_bci_el[scen.describe()].get(end_use) # Current minimum BCI
        if bci_el is not None and (min_bci_el is None or bci_el < min_bci_el[1]):
            opt_pw_bci_el[scen.describe()][end_use] = (path, bci_el)
        min_bci_elz = opt_pw_bci_elz[scen.describe()].get(end_use) # Current minimum BCI
        if min_bci_elz is None or bci_elz < min_bci_elz[1]:
            opt_pw_bci_elz[scen.describe()][end_use] = (path, bci_elz)
        min_bci_meth = opt_pw_bci_meth[scen.describe()].get(end_use) # Current minimum BCI
        if min_bci_meth is None or bci_meth < min_bci_meth[1]:
            opt_pw_bci_meth[scen.describe()][end_use] = (path, bci_meth)
        # a-CAC analysis
        dcac_el = kpis.get('CAC diff (EL)') # Store a-CAC
        dcac_elz = kpis.get('CAC diff (e-H2)') # Store a-CAC
        dcac_meth = kpis.get('CAC diff (e-CH4)') # Store a-CAC
        min_dcac_el = opt_pw_dcac_el[scen.describe()].get(end_use) # Current minimum CAC
        if dcac_el is not None and (min_dcac_el is None or dcac_el < min_dcac_el[1]):
            opt_pw_dcac_el[scen.describe()][end_use] = (path, dcac_el)
        min_dcac_elz = opt_pw_dcac_elz[scen.describe()].get(end_use) # Current minimum CAC
        if min_dcac_elz is None or dcac_elz < min_dcac_elz[1]:
            opt_pw_dcac_elz[scen.describe()][end_use] = (path, dcac_elz)
        min_dcac_meth = opt_pw_dcac_meth[scen.describe()].get(end_use) # Current minimum CAC
        if min_dcac_meth is None or dcac_meth < min_dcac_meth[1]:
            opt_pw_dcac_meth[scen.describe()][end_use] = (path, dcac_meth)
            
# Create dataframes per end-use
results_cac = other.dict_to_df(opt_pw_cac, 'CAC')
results_lcca = other.dict_to_df(opt_pw_lcca, 'LCCA')
results_bcmp = other.dict_to_df(opt_pw_bcmp, 'BCMP')
results_bci_el = other.dict_to_df(opt_pw_bci_el, 'BCI (EL)')
results_bci_elz = other.dict_to_df(opt_pw_bci_elz, 'BCI (e-H2)')
results_bci_meth = other.dict_to_df(opt_pw_bci_meth, 'BCI (e-CH4)')
results_dcac_el = other.dict_to_df(opt_pw_dcac_el, 'CAC diff (EL)')
results_dcac_elz = other.dict_to_df(opt_pw_dcac_elz, 'CAC diff (e-H2)')
results_dcac_meth = other.dict_to_df(opt_pw_dcac_meth, 'CAC diff (e-CH4)')

""" Plotting """
# Plot cost vs. emissions difference
# scen_plot = ['lrg','h2','li','hgh','lt'] # Define specific scenario parameters to highlight
# pw_plot = [] # Define specific pathways to highlight
# plot.cost_ems(scenarios, scen_plot, pw_plot, excl=[])

# Plot CAC vs. BCMP
# scen_plot = [] # Define specific scenario parameters to highlight
# pw_plot = [] # Define specific pathways to highlight
# plot.cac_ems(scenarios, scen_plot, pw_plot, excl=['lt']) # Short term
# plot.cac_ems(scenarios, scen_plot, pw_plot, excl=['st']) # Long term

# Plot NPC vs. BCMP (nominator and demoninator for LAC)
scen_plot = ['h2','li','hgh','lt'] # Define specific scenario parameters to highlight
pw_plot = [] # Define specific pathways to highlight
plot.npc_ems(scenarios, scen_plot, pw_plot, excl=[])

# Carbon abatement cost comparison (include CAC substitution/difference as another marker?)
scen_plot = ['lrg','ch4','li','low','lng','st'] # Define specific scenario
eu_plot = ['hdr'] # Define specific end-use
plot.cac_comp(scenarios, scen_plot, eu_plot)

# Low-carbon alternative cost comparison (normalized y axis) (emission difference not considered, but negative emission income is)
scen_plot = ['lrg','h2','li','low','lng','lt'] # Define specific scenario
eu_plot = ['hdr'] # Define specific end-use
plot.alt_comp(scenarios, scen_plot, eu_plot)

# Plot cost breakdown for selected scenario [biogas+conversion+distribution+carbon]
scen_plot = ['lrg','ch4','hi','low','lng','st'] # Define scenario
plot.lcoe_breakdown(scenarios, scen_plot, 'hdr') # Can set end-use but doesn't matter (yet)
scen_plot = ['lrg','h2','li','hgh','lng','lt'] # Define scenario
plot.lcoe_breakdown(scenarios, scen_plot, 'hdr') # Can set end-use but doesn't matter (yet)

# Plot emissions breakdown for selected scenario [biogas+conversion+distribution+carbon]
scen_plot = ['lrg','ch4','hi','low','lng','st'] # Define scenario
plot.nci_breakdown(scenarios, scen_plot, 'hdr') # Can set end-use but doesn't matter (yet)
# scen_plot = ['lrg','h2','li','hgh','lng','lt'] # Define scenario (no difference as of now)
# plot.nci_breakdown(scenarios, scen_plot, 'hdr') # Can set end-use but doesn't matter (yet)

# Plot cost breakdown for selected scenario and pathway [biogas+conversion+distribution]
# scen_plot = ['lrg','h2','hi','hgh','lng','lt'] # Define scenario
# pw_plot = ['mp_pla_base','grid_ext','hdr'] # Define pathway [conversion, distribution, end-use]
# plot.lcoe_breakdown_single(scenarios, scen_plot, pw_plot)

# Plot scenario matrix for selected end-use
plot.scenario_matrix(results_lcca, 'hdr', '')

# Determine flexibility benefits (percentages) and plot (floating bar chart)
flex_comp = kpi.flex_comp(scenarios, plot='yes')

# Sensitivity analysis/break-even values
sens_kpi = 'LCCA'
sens_use = 'hdr'
sens_scens = ['Scenario 12']
ep_breakeven = pd.DataFrame()
cv_breakeven = pd.DataFrame()
bg_sens = pd.DataFrame()
alt_cacs = pd.DataFrame()
ep_cv_breakeven = {}
count = 1
for scen in scenarios: # Run sensitivity analysis for all scenarios
    if scenarios[scen].name in sens_scens:    
        print(f"Conducting sensitivity analysis on scenario {count}/{len(sens_scens)}", end="\r", flush=True)
        scenarios[scen].sensitivity(uses=[sens_use], kpi=sens_kpi, ep_min=0, ep_max=500, cv_min=0, cv_max=500, bg_min=0, bg_max=100) 
        ep_breakeven = pd.concat([ep_breakeven, scenarios[scen].be_ep_value])
        cv_breakeven = pd.concat([cv_breakeven, scenarios[scen].be_cv_value])
        bg_sens = pd.concat([bg_sens, scenarios[scen].bg_sens])
        alt_path = next((p for p in scenarios[scen].pathways if p.split("__")[-1] == sens_use), None)
        alt_cacs = pd.concat([alt_cacs, pd.DataFrame(data={'Scenario': [scenarios[scen].name], 'EL': [scenarios[scen].pathways[alt_path]['End-use'].alt_cac_el], 'e-H2': [scenarios[scen].pathways[alt_path]['End-use'].alt_cac_elz], 'e-CH4': [scenarios[scen].pathways[alt_path]['End-use'].alt_cac_meth]})])
        ep_cv_breakeven[scenarios[scen].name] = scenarios[scen].total_sens   
        count += 1
# Electricity price conversion switches
plot.gas_switches(ep_breakeven, sens_scens[0])
# Carbon value conversion switches
plot.gas_switches(cv_breakeven, sens_scens[0])
# Electricity vs. carbon heatmaps
# plot.ep_cv_heatmap(scenario_data=ep_cv_breakeven['Scenario 28'], pathways=['smr_gf_bg_base__grid_ext__hdr','smr_gf_bg_base__grid_ext__shp','smr_gf_bg_base__grid_ext__pow','smr_gf_bg_base__grid_ext__nh3'], kpi=sens_kpi, ncols=2, shared_cbar=True)
plot.ep_cv_breakeven_grid(scenario_data=ep_cv_breakeven[sens_scens[0]], use=sens_use, kpi_label=sens_kpi)
# Biogas cost (line chart showing CAC for different conversions and fix line for alternative CAC?)
plot.bg_sensitivity(data=bg_sens, scenario=sens_scens[0], use=sens_use, alts=alt_cacs)
# Technology CAPEX (line chart showing CAC for different conversions and fix line for alternative CAC?)
# MAKE THIS A COPY OF BIOGAS COST SENSTIVITY BUT FOR CAPEX.
# MAY NEED TO IMPLEMENT A CAPEX MULTIPLICATION FACTOR THROUGHOUT THE PATHWAY __INIT__ FUNCTIONS!








