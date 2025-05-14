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
    - MP achieves clearly highest emission reduction, why?
"""

from itertools import product
from scenario_simulation import Scenario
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

conversion = ['upgr_as','meth_bio_bg_pem','smr_gf_bg','smr_el_bm','mp_pla']

# Distribution technologies (all not implemented)
    # Road: compressed gas (road_cmp), liquefied gas (road_liq)
    # Grid: existing grid (grid_ext), new grid (grid_new) [should pressure vary?]
    
distribution = ['road_liq', 'road_cmp']

# End-uses (all not implemented)
    # Transport: heavy-duty road (hdr), maritime shipping (shp; H2 > methanol?)
    # Industry: heat (heat_ind), steel (st_ind), ammonia (nh3_ind), methanol (meoh_ind)
    # Electricity: balancing/peak demand (bal_el), combined heat and power (chp)
    
end_use = ['hdr']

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

# Plot cost vs. emissions difference
scen_plot = ['lng'] # Define specific scenario parameters to highlight
pw_plot = ['smr', 'cmp'] # Define specific pathways to highlight
fig = plt.subplots()
plt.axhline(0, color='gray')
for scen in scenarios:
    for pw in scenarios[scen].pathways:
        if all(x in scenarios[scen].full_scenario for x in scen_plot):
            if all(x in pw for x in pw_plot):
                plt.plot(-scenarios[scen].pathways[pw]['End-use'].d_ems, scenarios[scen].pathways[pw]['End-use'].d_cost, marker='o', color='red', markersize=7)
                # plt.plot(-scenarios[scen].pathways[pw]['CI reduction'], scenarios[scen].pathways[pw]['Cost change'], marker='o', color='red', markersize=7)
        # Define gas
        if 'upgr' in pw or 'meth' in pw:
            color = 'forestgreen'
        elif 'smr' in pw or 'mp' in pw:
            color = 'steelblue'
        # Plot
        plt.plot(-scenarios[scen].pathways[pw]['End-use'].d_ems, scenarios[scen].pathways[pw]['End-use'].d_cost, marker='o', color=color, markersize=5)
        # plt.plot(-scenarios[scen].pathways[pw]['CI reduction'], scenarios[scen].pathways[pw]['Cost change'], marker='o', color='red', markersize=7)
plt.xlim(-1,0)
plt.ylim(-150,750)
plt.xlabel('Emission reduction [kgCO2eq/MWh]')
plt.ylabel('Cost difference [€/MWh]')
plt.show()

# Plot cost breakdown for selected scenario-pathway
scen_plot = ['lrg','ch4','hi','hgh','lng','lt'] # Define scenario
pw_plot = ['mp_pla','road_cmp','hdr'] # Define pathway [conversion, distribution, end-use]
fig, ax = plt.subplots()
plt.axhline(0, color='gray')
pos_colors = ['seagreen','mediumseagreen','springgreen','gray','teal','lightseagreen','mediumturquoise']
neg_colors = ['lightgrey']
for scen in scenarios:
    for pw in scenarios[scen].pathways:
        if all(x in scenarios[scen].full_scenario for x in scen_plot):
            if all(x in pw for x in pw_plot):
                save_data = [scen, pw]
                label = [pw]
                width = 0.4
                lcoh_data = {
                    'Biogas': np.array([scenarios[scen].pathways[pw]['Conversion'].lcoe_bg]),
                    'Conversion technology': np.array([scenarios[scen].pathways[pw]['Conversion'].lcoe_tech]),
                    'Conversion electricity': np.array([scenarios[scen].pathways[pw]['Conversion'].lcoe_el]),
                    'Carbon handling': np.array([scenarios[scen].pathways[pw]['Conversion'].lcoe_cdr]),
                    'Processing technology': np.array([scenarios[scen].pathways[pw]['Distribution'].lcoe_tech]),
                    'Processing electricity': np.array([scenarios[scen].pathways[pw]['Distribution'].lcoe_el]),
                    'Distribution': np.array([scenarios[scen].pathways[pw]['Distribution'].lcoe_dist])
                    }
                bottom_pos = np.zeros(1)
                
                i = 0 # counter
                for boolean, lcoh_dat in lcoh_data.items():
                    p = ax.bar(label, lcoh_dat, width, label=boolean, bottom=bottom_pos, color=pos_colors[i])
                    bottom_pos += lcoh_dat
                    i += 1
                    
                negative_data = {'Carbon income': np.array([scenarios[scen].pathways[pw]['Conversion'].lcoe_cdr_neg])}
                
                i = 0 # counter
                bottom_neg = np.zeros(1)
                for boolean, data in negative_data.items():
                    p = ax.bar(label, data, width, label=boolean, bottom=bottom_neg, color=neg_colors[i])
                    bottom_neg += data
                    i += 1

                # Plot total values as markers
                total_values = np.array([scenarios[scen].pathways[pw]['LCOE']])
                ax.plot(label, total_values, ls='', marker='o', color='k')
                ax.set_ylim(-200,1000)
                ax.set_ylabel('LCOE [€/MWh]')
                ax.set_xlabel(scen)
                ax.legend()



















