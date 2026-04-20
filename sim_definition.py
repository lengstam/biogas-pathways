# -*- coding: utf-8 -*-
"""
Created on Fri Apr 25 13:02:30 2025

@author: enls0001
"""

"""
Script defining technological pathways and background system scenarios for analysis.
Version: 0.2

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
    - Methanation only reducing emissions a little in methanol production, error with CCU?
        - I don't think emissions from fossil methanol use is considered? (STILL NOT SURE ABOUT THIS FULLY)
        - Fixed above for cost, but need to calculate emission difference using same method as cost I think!
    - Efficiency should be defined per unit service somehow
        - Define fuel consumption for heating and use that for energy/exergy calculations (and costs/emissions)
        - Determine road distribution fuel consumption for efficiency calculations!
    
Comments:
    - Heat integration possible for on-site gas production (at demand)?
        - Also for upgrading before SMR/MP! (i.e. remove certain amount of heat cost/emissions)
    - Hydrogen/methane storage after conversion may be needed for flexible operation?
        - If implemented, it should impact distribution, which is now based on higher hourly rates for flex systems
        - Currently only biogas/biomethane storage before is assumed
        - Also need to sort out BG storage for technologies where upgrading is not used before conversion (currently assuming a simple factor increase)
    - Post-conversion storage only necessary for road distribution? Or is it at all?
    - Could use specific emission for methanol production, now based on CH4 consumption, but some carbon stays in MeOH!
        - Have done, but emissions will still come then the methanol is used, so going with old method for now
    - Should there be CCS also in reference system when including for end-use?
    - For methanol, is CO2 double counted through CAPEX/OPEX and separate DAC cost?
    - Does the H2flex methanation system even need H2 storage?
        - Probably, if it's going to match the biogas flow
        - But, then we should also include H2 compression?
        
    UPGRADING DISTRIBUTION COSTS GO DOWN WITH ROAD COMPARED TO GRID???
    
        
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
    # Methanation: (meth) + biological (bio) or catalytic (cat) + biogas (bg) or direct air capture (dac) + electrolyzer type (pem) or (alk) + baseload (base), fully flexible operation (flex) or flexible electrolysis (h2flex)
# Hydrogen conversion technologies
    # Steam methane reforming: (smr) + gas-fired (gf) or electrified (el) + biogas (bg) or biomethane (bm) + baseload (base) or flexible operation (flex)
    # Methane pyrolysis: (mp) + plasma (pla) + baseload (base) or flexible operation (flex)
    # Electrolysis: proton-exchange membrane (elz_pem), alkaline (elz_alk) + baseload (base) or flexible operation (flex)

# Consider creating a separate list, and overall run, for the reference technologies?
# Consider including operational flexibility as part of the conversion technologies instead of backgroud system!
conversion = ['upgr_as_base','meth_bio_bg_pem_base','smr_gf_bg_base','smr_el_bg_base','mp_pla_base']

# Distribution technologies (to be implemented as part of gas infrastructure scenarios)
    # Road: compressed gas (road_cmp), liquefied gas (road_liq)
    # Grid: existing grid (grid_ext), new grid (grid_new), refurbished grid (grid_ref) [should pressure vary?]
    
distribution = ['road_liq','road_cmp','grid_ext']

# End-uses
    # Transport: heavy-duty road (hdr), maritime shipping (shp), aviation? (avi)
    # Industry: heat (iht, not implemented!), steel (stl), ammonia/fertilizer (nh3 or nh3_ccs), methanol (meoh or meoh_ccs)
    # Electricity: balancing/peak demand (pow), combined heat and power (chp)
    
end_uses = ['hdr','nh3_ccs','meoh_ccs']

""" Defining background system scenarios """
# Biogas: small-scale (sml), large-scale (lrg)
biogas = ['lrg']
# Gas: methane-based (ch4), hydrogen-based (h2), no grid (nan) methane as hydrogen carrier (ch4-h2; not implemented)
gas = ['ch4','h2']
# Electricity: low intermittency (li), high intermittency (hi) (currently only low/high prices)
el = ['li']
# Carbon: less developed low value (low), more developed high value (high)
carbon = ['hgh']
# Location/distance: on-site (ons), short (srt), long (lng) [for on-site, is some transport there needed? either gas or substrate?]
distance = ['srt']
# Time: short-term (st), mid-term (mt), long-term (lt)
time = ['st','lt']

# Create a dictionary of scenario classes based on combinations of all included background system alternatives
options = [biogas, gas, el, carbon, distance, time]
all_scenarios = [list(i) for i in product(*options)]
scenarios = {f"S{i}": Scenario(f"Scenario {i}", *scen, conversion, distribution, end_uses) for i, scen in enumerate(all_scenarios, start=1)}
# Create dataframes for optimal pathway storage {scenario: {end-use: (pathway, KPI)}}
opt_pw_cac = {} # Optimum based on CAC
opt_pw_lcca = {} # Optimum based on NCI
opt_pw_bcmp = {} # Optimum based on BCMP
opt_pw_lcox = {} # Optimum based on LCOX
opt_pw_dcac_el = {} # Optimum based on a-CAC
opt_pw_dcac_elz = {} # Optimum based on a-CAC
opt_pw_dcac_meth = {} # Optimum based on a-CAC

""" Analysis """
# Define analysis methodology
cac_mode = 'opex' # capex/opex
sens_on = 'yes' # Run sensitivity analysis
# Run simulation
print('Analyzing scenarios')
for name, scen in scenarios.items():
    # Analyze pathway performance in each scenario
    scen.analysis(cac_mode=cac_mode)
    # Save scenario descriptions
    opt_pw_cac[scen.describe()] = {}
    opt_pw_lcca[scen.describe()] = {}
    opt_pw_bcmp[scen.describe()] = {}
    opt_pw_lcox[scen.describe()] = {}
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
        # LCOX analysis
        lcox = kpis.get('LCOX') # Store LCOX
        min_lcox = opt_pw_lcox[scen.describe()].get(end_use) # Current minimum LCOX
        if lcox is not None and (min_lcox is None or lcox < min_lcox[1]):
            opt_pw_lcox[scen.describe()][end_use] = (path, lcox)
        # a-CAC analysis
        # dcac_el = kpis.get('CAC diff (EL)') # Store a-CAC
        # dcac_elz = kpis.get('CAC diff (e-H2)') # Store a-CAC
        # dcac_meth = kpis.get('CAC diff (e-CH4)') # Store a-CAC
        # min_dcac_el = opt_pw_dcac_el[scen.describe()].get(end_use) # Current minimum CAC
        # if dcac_el is not None and (min_dcac_el is None or dcac_el < min_dcac_el[1]):
        #     opt_pw_dcac_el[scen.describe()][end_use] = (path, dcac_el)
        # min_dcac_elz = opt_pw_dcac_elz[scen.describe()].get(end_use) # Current minimum CAC
        # if min_dcac_elz is None or dcac_elz < min_dcac_elz[1]:
        #     opt_pw_dcac_elz[scen.describe()][end_use] = (path, dcac_elz)
        # min_dcac_meth = opt_pw_dcac_meth[scen.describe()].get(end_use) # Current minimum CAC
        # if min_dcac_meth is None or dcac_meth < min_dcac_meth[1]:
        #     opt_pw_dcac_meth[scen.describe()][end_use] = (path, dcac_meth)
            
# Create dataframes per end-use
results_cac = other.dict_to_df(opt_pw_cac, 'CAC')
results_lcca = other.dict_to_df(opt_pw_lcca, 'LCCA')
results_bcmp = other.dict_to_df(opt_pw_bcmp, 'BCMP')
results_lcox = other.dict_to_df(opt_pw_lcox, 'LCOX')
# results_dcac_el = other.dict_to_df(opt_pw_dcac_el, 'CAC diff (EL)')
# results_dcac_elz = other.dict_to_df(opt_pw_dcac_elz, 'CAC diff (e-H2)')
# results_dcac_meth = other.dict_to_df(opt_pw_dcac_meth, 'CAC diff (e-CH4)')

""" Plotting """
scen_plot = ['Scenario 1','Scenario 2','Scenario 3','Scenario 4'] # Define specific scenario parameters to highlight
# Plot NPC vs. BCMP (nominator and demoninator for LAC)
# pw_plot = ['meoh'] # Define specific pathways to highlight
# plot.npc_ems(scenarios, scen_plot, pw_plot, excl=[])

# Plot NPC vs. BCMP with subplots per end-use (nominator and demoninator for LAC)
# scen_plot = [] # Define specific scenario parameters to highlight
# pw_plot = [] # Define specific pathways to highlight
# plot.npc_ems_split(scenarios, scen_plot, pw_plot, excl=[])

# Plot NPC vs. BCMP with subplots per end-use (nominator and demoninator for LAC)
# scen_plot = [] # Define specific scenario parameters to highlight
# pw_plot = [] # Define specific pathways to highlight
# plot.lcox_ems_split(scenarios, scen_plot, pw_plot, excl=[])

# Carbon abatement cost comparison (include CAC substitution/difference as another marker?)
# scen_plot = ['lrg','ch4','li','low','srt','st'] # Define specific scenario
# eu_plot = ['hdr'] # Define specific end-use
# plot.cac_comp(scenarios, scen_plot, eu_plot)

# Low-carbon alternative cost comparison (normalized y axis) (emission difference not considered, but negative emission income is)
# scen_plot = ['lrg','h2','li','low','srt','lt'] # Define specific scenario
# eu_plot = ['hdr'] # Define specific end-use
# plot.alt_comp(scenarios, scen_plot, eu_plot)

# # Plot cost breakdown for selected scenario [biogas+conversion+distribution+carbon]
# scen_plot = ['lrg','ch4','li','low','srt','st'] # Define scenario
# plot.lcoe_breakdown(scenarios, scen_plot, 'hdr') # Can set end-use but doesn't matter (yet)
# scen_plot = ['lrg','h2','li','low','srt','lt'] # Define scenario
# plot.lcoe_breakdown(scenarios, scen_plot, 'hdr') # Can set end-use but doesn't matter (yet)

# # Plot emissions breakdown for selected scenario [biogas+conversion+distribution+carbon]
# scen_plot = ['lrg','ch4','li','low','srt','st'] # Define scenario
# plot.nci_breakdown(scenarios, scen_plot, 'hdr') # Can set end-use but doesn't matter 
# plot.bcmp_prod_breakdown(scenarios, scen_plot, 'hdr') # Can set end-use but doesn't matter 
# scen_plot = ['lrg','h2','li','hgh','lng','lt'] # Define scenario (no difference as of now)
# plot.nci_breakdown(scenarios, scen_plot, 'hdr') # Can set end-use but doesn't matter (yet)

# Plot cost breakdown for selected scenario and pathway [biogas+conversion+distribution]
# scen_plot = ['lrg','h2','hi','hgh','lng','lt'] # Define scenario
# pw_plot = ['mp_pla_base','grid_ext','hdr'] # Define pathway [conversion, distribution, end-use]
# plot.lcoe_breakdown_single(scenarios, scen_plot, pw_plot)

# Breakdown plots
for scen in scen_plot: # Bar chart for NPC breakdown. Separated based on scenarios and end-use. Included reference as a line
    name = 'S'+scen.split(' ')[1]
    # plot.npc_breakdown(data=scenarios[name], uses=end_uses)
for scen in scen_plot: # Bar chart for energy breakdown. Separated based on scenarios and end-use
    name = 'S'+scen.split(' ')[1]
    # plot.energy_breakdown(data=scenarios[name], uses=end_uses) 
for scen in scen_plot: # Bar chart for emissions breakdown. Separated based on scenarios and end-use. Included reference as a line
    name = 'S'+scen.split(' ')[1]
    # plot.ems_breakdown(data=scenarios[name], uses=end_uses) 
     

# Plot scenario matrix for selected end-use
# plot.scenario_matrix_techs(results_lcca, 'hdr', '')
# plot.scenario_matrix_techs(results_lcox, 'hdr', '')
# plot.scenario_matrix_techs(results_bcmp, 'hdr', '')

# Plot scenario matrix for all end-uses
# plot.scenario_matrix_techs_tot(results_lcca, end_uses, '')
# plot.scenario_matrix_techs_tot(results_lcox, end_uses, '')
# plot.scenario_matrix_techs_tot(results_bcmp, end_uses, '')

# Determine flexibility benefits (percentages) and plot (floating bar chart)
# flex_comp = kpi.flex_comp(scenarios, plot='yes')

# Sensitivity analysis/break-even values
sens_kpi = 'LCCA'
sens_use = end_uses
sens_scens = ['Scenario 1','Scenario 2','Scenario 3','Scenario 4']
ep_breakeven = pd.DataFrame()
cv_breakeven = pd.DataFrame()
bg_sens = pd.DataFrame()
el_ems = pd.DataFrame()
alt_cacs = pd.DataFrame()
alt_lcoe = pd.DataFrame()
alt_lcoe_npc = pd.DataFrame()
alt_lcoe_co2 = pd.DataFrame()
alt_ems = pd.DataFrame()
ep_cv_breakeven = {}
ep_cv_breakeven_npc = {}
ep_cv_breakeven_co2 = {}
scen_count = 1
for scen in scenarios: # Run sensitivity analysis for all scenarios
    if sens_on == 'no' or sens_on == 'No':
        continue
    if scenarios[scen].name in sens_scens:
        use_count = 1
        for uses in sens_use:
            print(f"Conducting sensitivity analysis on scenario {scen_count}/{len(sens_scens)}, end use {use_count}/{len(sens_use)}", end="\r", flush=True)
            scenarios[scen].sensitivity_ep_cv(uses=[uses], kpi=sens_kpi, ep_min=0, ep_max=200, cv_min=0, cv_max=500, bg_min=0, bg_max=100, cac_mode=cac_mode) 
            ep_cv_breakeven[scenarios[scen].name] = scenarios[scen].total_sens   
            # ep_breakeven = pd.concat([ep_breakeven, scenarios[scen].be_ep_value])
            # cv_breakeven = pd.concat([cv_breakeven, scenarios[scen].be_cv_value])
            scenarios[scen].sensitivity_bg(uses=[uses], kpi=sens_kpi, ep_min=0, ep_max=200, cv_min=0, cv_max=500, bg_min=0, bg_max=100, cac_mode=cac_mode) 
            bg_sens = pd.concat([bg_sens, scenarios[scen].bg_sens])
            # alt_path = next((p for p in scenarios[scen].pathways if p.split("__")[-1] == uses), None)
            # alt_cacs = pd.concat([alt_cacs, pd.DataFrame(data={'Scenario': [scenarios[scen].name], 'EL': [scenarios[scen].pathways[alt_path]['End-use'].alt_cac_el], 'e-H2': [scenarios[scen].pathways[alt_path]['End-use'].alt_cac_elz], 'e-CH4': [scenarios[scen].pathways[alt_path]['End-use'].alt_cac_meth]})])
            alt_lcoe = pd.concat([alt_lcoe, pd.DataFrame(data={'Scenario': [scenarios[scen].name], 'EL': [scenarios[scen].electricity.price_base], 'e-H2': [scenarios[scen].alternatives['elz_h2'].prod_lcoe], 'e-CH4': [scenarios[scen].alternatives['e-ch4'].prod_lcoe]})])
            use_count += 1
            # NPC sensitivity
            scenarios[scen].sensitivity_ep_cv(uses=[uses], kpi='NPC diff', ep_min=0, ep_max=200, cv_min=0, cv_max=500, bg_min=0, bg_max=100, cac_mode=cac_mode) 
            # bg_sens_npc = pd.concat([bg_sens, scenarios[scen].bg_sens])
            # alt_path_npc = next((p for p in scenarios[scen].pathways if p.split("__")[-1] == uses), None)
            # alt_cacs = pd.concat([alt_cacs, pd.DataFrame(data={'Scenario': [scenarios[scen].name], 'EL': [scenarios[scen].pathways[alt_path]['End-use'].alt_cac_el], 'e-H2': [scenarios[scen].pathways[alt_path]['End-use'].alt_cac_elz], 'e-CH4': [scenarios[scen].pathways[alt_path]['End-use'].alt_cac_meth]})])
            # alt_lcoe_npc = pd.concat([alt_lcoe_npc, pd.DataFrame(data={'Scenario': [scenarios[scen].name], 'EL': [scenarios[scen].electricity.price_base], 'e-H2': [scenarios[scen].alternatives['elz_h2'].prod_lcoe], 'e-CH4': [scenarios[scen].alternatives['e-ch4'].prod_lcoe]})])
            ep_cv_breakeven_npc[scenarios[scen].name] = scenarios[scen].total_sens   
            # Avoided CO2 sensitivity (shouldn't be needed since no variation)
            scenarios[scen].sensitivity_ep_cv(uses=[uses], kpi='Avoided CO2', ep_min=0, ep_max=200, cv_min=0, cv_max=500, bg_min=0, bg_max=100, cac_mode=cac_mode) 
            # bg_sens_co2 = pd.concat([bg_sens, scenarios[scen].bg_sens])
            # alt_path_co2 = next((p for p in scenarios[scen].pathways if p.split("__")[-1] == uses), None)
            # alt_cacs = pd.concat([alt_cacs, pd.DataFrame(data={'Scenario': [scenarios[scen].name], 'EL': [scenarios[scen].pathways[alt_path]['End-use'].alt_cac_el], 'e-H2': [scenarios[scen].pathways[alt_path]['End-use'].alt_cac_elz], 'e-CH4': [scenarios[scen].pathways[alt_path]['End-use'].alt_cac_meth]})])
            # alt_lcoe_co2 = pd.concat([alt_lcoe_co2, pd.DataFrame(data={'Scenario': [scenarios[scen].name], 'EL': [scenarios[scen].electricity.price_base], 'e-H2': [scenarios[scen].alternatives['elz_h2'].prod_lcoe], 'e-CH4': [scenarios[scen].alternatives['e-ch4'].prod_lcoe]})])
            ep_cv_breakeven_co2[scenarios[scen].name] = scenarios[scen].total_sens  
            # Emission sensitivity
            scenarios[scen].ems_sens(kpi='Avoided CO2', ems_min=0, ems_max=1000, cac_mode=cac_mode)
            el_ems = pd.concat([el_ems, scenarios[scen].em_sens])
            # alt_ems = pd.concat([alt_ems, scenarios[scen].em_sens_alt])

        scen_count += 1
# Electricity price conversion switches
# plot.gas_switches(ep_breakeven, sens_scens[0])
# Carbon value conversion switches
# plot.gas_switches(cv_breakeven, sens_scens[0])
# Electricity vs. carbon heatmaps
# for uses in sens_use:
#     plot.ep_cv_breakeven_grid(scenario_data=ep_cv_breakeven[sens_scens[0]], use=uses, kpi_label=sens_kpi)
for scen in sens_scens:
    if sens_on == 'no' or sens_on == 'No':
        continue
    plot.ep_cv_breakeven_grid_tot(scenario_data=ep_cv_breakeven_npc[scen], uses=sens_use, kpi_label='NPC diff')
    # plot.ep_cv_breakeven_grid_tot_pareto(scenario_data=ep_cv_breakeven[scen], cost_data=ep_cv_breakeven_npc[scen], ems_data=ep_cv_breakeven_co2[scen], uses=sens_use, kpi_label=sens_kpi)
# Pareto plots with EP-CV scenarios
ep_cv_cases = [(50,100),(100, 100),(50, 200),(100, 200)] # [Low E, Low C], [High E, Low C], [Low E, High C], [High E, High C]
for scen in sens_scens:
    if sens_on == 'no' or sens_on == 'No':
        continue
    plot.pareto_plot_hybrid(scenario_data=ep_cv_breakeven[scen], cost_data=ep_cv_breakeven_npc[scen], ems_data=ep_cv_breakeven_co2[scen], uses=sens_use, ep_cv_cases=ep_cv_cases, bg_energy_factor=scenarios['S1'].pathways['upgr_as_base__grid_ext__hdr']['Conversion'].bg_energy_factor)
# Biogas cost (line chart showing CAC for different conversions and fix line for alternative CAC?)
# plot.bg_sensitivity_cca(data=bg_sens, scenario=sens_scens[0], use=sens_use, alts=alt_cacs)
for scen in sens_scens:
    if sens_scens and sens_on != 'no' and sens_on != 'No':
        plot.bg_sensitivity_lcoe(data=bg_sens, scenario=sens_scens[0], use=sens_use[0], alts=alt_lcoe, split='yes')
# Technology CAPEX (line chart showing CAC for different conversions and fix line for alternative CAC?)
# MAKE THIS A COPY OF BIOGAS COST SENSTIVITY BUT FOR CAPEX.
# MAY NEED TO IMPLEMENT A CAPEX MULTIPLICATION FACTOR THROUGHOUT THE PATHWAY __INIT__ FUNCTIONS!

# Emissions sensitivity
i = 0
for scen in sens_scens:
    if sens_scens and sens_on != 'no' and sens_on != 'No':
        plot.ems_sensitivity_avoided_sub(data=el_ems, scenario=sens_scens[i], uses=sens_use)
        i += 1







