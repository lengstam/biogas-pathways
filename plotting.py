# -*- coding: utf-8 -*-
"""
Created on Thu Jun 19 09:52:56 2025

@author: enls0001
"""

import matplotlib.pyplot as plt
import numpy as np
import math
import matplotlib.lines as mlines
from matplotlib.patches import Patch

""" Plotting simulation results """

def cost_ems(scenarios, scen_plot, pw_plot, excl):
    """
    """
    fig, ax = plt.subplots()
    plt.axhline(0, color='gray')
    markers = {'hdr': 'o', 'shp': 'p', 'meoh': '^', 'nh3': 'd',
        'stl': 's', 'iht': 'X', 'pow': '*', 'chp': 'P'}
    for scen in scenarios:
        if excl and any(x in scenarios[scen].full_scenario for x in excl):
            continue
        for pw in scenarios[scen].pathways:
            # Different markers per end-use
            end_use = pw.split('__')[2]              # Pick utilisation part of pathway
            marker = markers.get(end_use, 'x')       # Default 'x' if not found
            if all(x in scenarios[scen].full_scenario for x in scen_plot) and (scen_plot or pw_plot):
                if all(x in pw for x in pw_plot) and (scen_plot or pw_plot):
                    ax.plot(-scenarios[scen].pathways[pw]['End-use'].pw_d_ems_bg, scenarios[scen].pathways[pw]['End-use'].pw_d_cost_bg, marker=marker, color='red', markersize=7)
            # Define gas
            if 'upgr' in pw or 'meth' in pw:
                color = 'forestgreen'
            elif 'smr' in pw or 'mp' in pw:
                color = 'steelblue'
            # Plot
            ax.plot(-scenarios[scen].pathways[pw]['End-use'].pw_d_ems_bg, scenarios[scen].pathways[pw]['End-use'].pw_d_cost_bg, marker=marker, color=color, markersize=5)
    plt.xlim(-1,0)
    plt.ylim(-250,500)
    plt.xlabel('Carbon abatement [tCO2eq/MWh biogas]')
    plt.ylabel('Cost difference [€/MWh biogas]')
    plt.grid(True)
    # Legend
    gas_patches = [Patch(facecolor="forestgreen", edgecolor="black", label="CH$_4$"),
        Patch(facecolor="steelblue", edgecolor="black", label="H$_2$")]
    marker_handles = [mlines.Line2D([], [], color="black", marker=m, linestyle="None", markersize=7, label=k.upper())
        for k, m in markers.items()]
    legend1 = ax.legend(handles=gas_patches, title="Gas type", loc="upper right")
    ax.add_artist(legend1)  # keep this when adding a second legend
    legend2 = ax.legend(handles=marker_handles, title="End-use sector", loc="upper left")
    plt.tight_layout()
    plt.show()
    

def cac_ems(scenarios, scen_plot, pw_plot, excl):
    """
    """
    fig, ax = plt.subplots()
    plt.axhline(0, color='gray')
    markers = {'hdr': 'o', 'shp': 'p', 'meoh': '^', 'nh3': 'd',
        'stl': 's', 'iht': 'X', 'pow': '*', 'chp': 'P'}
    for scen in scenarios:
        if excl and any(x in scenarios[scen].full_scenario for x in excl):
            continue
        for pw in scenarios[scen].pathways:
            # Different markers per end-use
            end_use = pw.split('__')[2]              # Pick utilisation part of pathway
            marker = markers.get(end_use, 'x')       # Default 'x' if not found
            if all(x in scenarios[scen].full_scenario for x in scen_plot) and (scen_plot or pw_plot):
                if all(x in pw for x in pw_plot) and (scen_plot or pw_plot):
                    ax.plot(-scenarios[scen].pathways[pw]['End-use'].pw_d_ems_bg, scenarios[scen].pathways[pw]['CAC'], marker=marker, color='red', markersize=7)
            # Define gas
            if 'upgr' in pw or 'meth' in pw:
                color = 'forestgreen'
            elif 'smr' in pw or 'mp' in pw:
                color = 'steelblue'
            # Plot
            ax.plot(-scenarios[scen].pathways[pw]['End-use'].pw_d_ems_bg, scenarios[scen].pathways[pw]['CAC'], marker=marker, color=color, markersize=5)
    plt.xlim(-1,0)
    plt.ylim(-200,1000)
    plt.xlabel('Biogas climate mitigation potential [tCO2eq/MWh biogas]')
    plt.ylabel('Carbon abatement cost [€/tCO2eq]')
    plt.grid(True)
    # Legend
    gas_patches = [Patch(facecolor="forestgreen", edgecolor="black", label="CH$_4$"),
        Patch(facecolor="steelblue", edgecolor="black", label="H$_2$")]
    marker_handles = [mlines.Line2D([], [], color="black", marker=m, linestyle="None", markersize=7, label=k.upper())
        for k, m in markers.items()]
    legend1 = ax.legend(handles=gas_patches, title="Gas type", loc="upper right")
    ax.add_artist(legend1)  # keep this when adding a second legend
    legend2 = ax.legend(handles=marker_handles, title="End-use sector", loc="upper left")
    plt.tight_layout()
    plt.show()
    
    
def cac_comp(scenarios, scen_plot, eu_plot):
    """
    """
    cac_data = []
    cac_bg_data = []
    label = []
    colors = []
    width = 0.6
    fig, ax = plt.subplots()
    plt.axhline(0, color='gray')
    for scen in scenarios:
        for pw in scenarios[scen].pathways:
            if all(x in scenarios[scen].full_scenario for x in scen_plot):
                if all(x in pw for x in eu_plot):
                    label_name = pw.split('__')[0].split('_')[0] + '_' + pw.split('__')[0].split('_')[1] + '_' + pw.split('__')[0].split('_')[-1]
                    label.append(label_name)
                    if 'meth' in label_name or 'upgr' in label_name:
                        colors.append('forestgreen')
                    else:
                        colors.append('steelblue')
                    cac_data.append(scenarios[scen].pathways[pw]['CAC'])
                    cac_bg_data.append(scenarios[scen].pathways[pw]['CAC per BG'])
    ax.bar(label, cac_data, width=width, color=colors)
    ax.plot(label, cac_bg_data, color='k', ls='', marker='o')
    ax.set_ylim(-200,500)
    ax.set_ylabel('Carbon abatement cost [€/tCO2eq]')
    plt.show()


def alt_comp(scenarios, scen_plot, eu_plot):
    """
    """
    pw_data = []
    ref_data = []
    elz_data = []
    meth_data = []
    el_data = []
    label = []
    colors = []
    width = 0.6
    counter = 0
    fig, ax = plt.subplots()
    # plt.axhline(0, color='gray')
    for scen in scenarios:
        for pw in scenarios[scen].pathways:
            if all(x in scenarios[scen].full_scenario for x in scen_plot):
                if all(x in pw for x in eu_plot):
                    label_name = pw.split('__')[0].split('_')[0] + '_' + pw.split('__')[0].split('_')[1] + '_' + pw.split('__')[0].split('_')[-1]
                    label.append(label_name)
                    if 'meth' in label_name or 'upgr' in label_name:
                        colors.append('forestgreen')
                    else:
                        colors.append('steelblue')
                    # Normalize values
                    if counter == 0:
                        norm = scenarios[scen].pathways[pw]['End-use'].pw_cost * 3
                    counter += 1
                    # Save end-use cost data for main pathway and alternatives
                    pw_data.append(scenarios[scen].pathways[pw]['End-use'].pw_cost/norm)
                    ref_data.append(scenarios[scen].pathways[pw]['End-use'].ref_cost/norm)
                    if hasattr(scenarios[scen].pathways[pw]['End-use'], 'alt_cost_elz'):
                        elz_data.append(scenarios[scen].pathways[pw]['End-use'].alt_cost_elz/norm)
                    else:
                        elz_data.append(None)
                    if hasattr(scenarios[scen].pathways[pw]['End-use'], 'alt_cost_meth'):
                        meth_data.append(scenarios[scen].pathways[pw]['End-use'].alt_cost_meth/norm)
                    else:
                        elz_data.append(None)
                    if hasattr(scenarios[scen].pathways[pw]['End-use'], 'alt_cost_el'):
                        el_data.append(scenarios[scen].pathways[pw]['End-use'].alt_cost_el/norm)
                    else:
                        elz_data.append(None)
    ax.bar(label, pw_data, width=width, color=colors)
    plt.axhline(ref_data[0], ls='-', color='k', label='Fossil reference')
    if el_data:
        plt.axhline(el_data[0], ls=':', color='gold', label='Electrification')
    if elz_data:
        plt.axhline(elz_data[0], ls='-', color='lightseagreen', label='Electrolytic H2')
    if meth_data:
        plt.axhline(meth_data[0], ls='--', color='orange', label='e-methane')
    # ax.plot(label, elz_data, color='k', ls='-', color='', label='Electrolytic H2')
    # ax.plot(label, meth_data, color='k', ls='--', color='', label='e-methane')
    # ax.plot(label, el_data, color='k', ls=':', color='gold', label='Electrification')
    plt.legend()
    ax.set_ylim(0,1)
    ax.set_ylabel('End-use cost [normalized]')
    plt.show()
    
    
def lcoe_breakdown(scenarios, scen_plot, use):
    """
    """
    fig, ax = plt.subplots()
    plt.grid(True,zorder=1, axis='y')
    # plt.axhline(0, color='gray')
    pos_colors = ['seagreen','mediumseagreen','springgreen','teal','gray']#,'lightseagreen','mediumturquoise']
    neg_colors = ['lightgrey']
    y = 0 # PW counter
    x_labels = []
    x_positions = []
    min_lim = 0
    max_lim = 0
    for scen in scenarios:
        for pw in scenarios[scen].pathways:
            if all(x in scenarios[scen].full_scenario for x in scen_plot):
                # Only keep pathways with the chosen utilisation sector
                if pw.split('__')[2] != use:
                    continue
                x_labels.append(pw.split('__')[0])
                x_positions.append(y)
                width = 0.5
                lcoh_data = {
                    'Biogas': np.array([scenarios[scen].pathways[pw]['Conversion'].lcoe_bg]),
                    'Conversion technology': np.array([scenarios[scen].pathways[pw]['Conversion'].lcoe_tech]),
                    'Conversion electricity': np.array([scenarios[scen].pathways[pw]['Conversion'].lcoe_el]),
                    # 'Processing technology': np.array([scenarios[scen].pathways[pw]['Distribution'].lcoe_tech]),
                    # 'Processing electricity': np.array([scenarios[scen].pathways[pw]['Distribution'].lcoe_el]),
                    'Distribution': np.array([scenarios[scen].pathways[pw]['Distribution'].lcoe_dist+scenarios[scen].pathways[pw]['Distribution'].lcoe_tech+scenarios[scen].pathways[pw]['Distribution'].lcoe_el]),
                    'Carbon handling': np.array([scenarios[scen].pathways[pw]['Conversion'].lcoe_cdr])
                    }
                bottom_pos = np.zeros(1)
                    
                i = 0 # counter
                for boolean, lcoh_dat in lcoh_data.items():
                    p = ax.bar(y, lcoh_dat, width, label=boolean if y == 0 else None, bottom=bottom_pos, color=pos_colors[i], zorder=2)
                    bottom_pos += lcoh_dat
                    i += 1
                if sum(lcoh_data.values()) > max_lim:
                    max_lim = math.ceil(sum(lcoh_data.values())/100) * 100
                    
                negative_data = {'Carbon income': np.array([scenarios[scen].pathways[pw]['Conversion'].lcoe_cdr_neg])}
                    
                i = 0 # counter
                bottom_neg = np.zeros(1)
                for boolean, data in negative_data.items():
                    p = ax.bar(y, data, width, label=boolean if y == 0 else None, bottom=bottom_neg, color=neg_colors[i],zorder=2)
                    bottom_neg += data
                    i += 1
                if sum(negative_data.values()) < min_lim:
                    min_lim = math.floor(sum(negative_data.values())/100) * 100

                # Plot total values as markers
                total_values = np.array([scenarios[scen].pathways[pw]['LCOE']])
                ax.plot(y, total_values, ls='', marker='o', color='k', zorder=2)
                    
                y += 1
                    
    ax.set_xticks(x_positions)
    ax.set_xticklabels(x_labels, rotation=45, ha='right')
    # ax.set_ylim(min_lim,max_lim)
    ax.set_ylim(-200,500)
    ax.set_ylabel('LCOE [€/MWh]')
    # ax.set_xlabel(scen)
    ax.legend(loc='upper left')
    plt.tight_layout()
    plt.show()
    
    
def nci_breakdown(scenarios, scen_plot, use):
    """
    """
    fig, ax = plt.subplots()
    plt.grid(True,zorder=1, axis='y')
    # plt.axhline(0, color='gray')
    pos_colors = ['seagreen','mediumseagreen','teal','gray']#,'lightseagreen','mediumturquoise']
    neg_colors = ['lightgrey']
    y = 0 # PW counter
    x_labels = []
    x_positions = []
    min_lim = 0
    max_lim = 0
    for scen in scenarios:
        for pw in scenarios[scen].pathways:
            if all(x in scenarios[scen].full_scenario for x in scen_plot):
                # Only keep pathways with the chosen utilisation sector
                if pw.split('__')[2] != use:
                    continue
                x_labels.append(pw.split('__')[0])
                x_positions.append(y)
                width = 0.5
                lcoh_data = {
                    'Biogas': np.array([scenarios[scen].pathways[pw]['Conversion'].nci_biogas]),
                    'Conversion': np.array([scenarios[scen].pathways[pw]['Conversion'].nci_el+scenarios[scen].pathways[pw]['Conversion'].nci_heat]),
                    'Distribution': np.array([scenarios[scen].pathways[pw]['Distribution'].nci_dist_el+scenarios[scen].pathways[pw]['Distribution'].nci_dist_fuel]),
                    'Carbon handling': np.array([scenarios[scen].pathways[pw]['Conversion'].nci_cdr])
                    }
                bottom_pos = np.zeros(1)
                    
                i = 0 # counter
                for boolean, lcoh_dat in lcoh_data.items():
                    p = ax.bar(y, lcoh_dat, width, label=boolean if y == 0 else None, bottom=bottom_pos, color=pos_colors[i], zorder=2)
                    bottom_pos += lcoh_dat
                    i += 1
                if sum(lcoh_data.values()) > max_lim:
                    max_lim = math.ceil(sum(lcoh_data.values())/100) * 100
                    
                negative_data = {'Carbon utilisation': np.array([-scenarios[scen].pathways[pw]['Conversion'].nci_cdr_neg])}
                    
                i = 0 # counter
                bottom_neg = np.zeros(1)
                for boolean, data in negative_data.items():
                    p = ax.bar(y, data, width, label=boolean if y == 0 else None, bottom=bottom_neg, color=neg_colors[i],zorder=2)
                    bottom_neg += data
                    i += 1
                if sum(negative_data.values()) < min_lim:
                    min_lim = math.floor(sum(negative_data.values())/100) * 100

                # Plot total values as markers
                total_values = np.array([scenarios[scen].pathways[pw]['NCI']])
                ax.plot(y, total_values, ls='', marker='o', color='k', zorder=2)
                    
                y += 1
                    
    ax.set_xticks(x_positions)
    ax.set_xticklabels(x_labels, rotation=45, ha='right')
    # ax.set_ylim(min_lim,max_lim)
    ax.set_ylim(-500,200)
    ax.set_ylabel('NCI [€/MWh]')
    # ax.set_xlabel(scen)
    ax.legend(loc='lower left')
    plt.tight_layout()
    plt.show()
    
    
def lcoe_breakdown_single(scenarios, scen_plot, pw_plot):
    """
    """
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
                    plt.show()
    
    
def scenario_matrix(results_cac, use, time):
    """
    Shows the preferred conversion technology in each background system scenario for a specific end-use.
    """
        
    # Define scenario alternatives (can text be on two rows?)
    x_scenarios = ["ch4 sml", "ch4 lrg", "h2 sml", "h2 lrg"]
    y_scenarios = ["li low", "li hgh", "hi low", "hi hgh"]

    # x_scenarios = ["CH4 grid - Small biogas", "CH4 grid - Large biogas", "H2 grid - Small biogas", "H2 grid - Large biogas"]
    # y_scenarios = ["Low electricity - Low carbon", "Low electricity - High carbon", "High electricity - Low carbon", "High electricity - High carbon"]

    # Need to find the data that should go below through analysis of "scenarios"!
    
    # Get values for chosen utilisation sector
    cacs = results_cac[use]
    i1 = next((i for i, k in enumerate(cacs['Scenario']) if all(s in k for s in [x_scenarios[0].split(' ')[0],x_scenarios[0].split(' ')[1],y_scenarios[0].split(' ')[0],y_scenarios[0].split(' ')[1],' '+time])), None)
    i2 = next((i for i, k in enumerate(cacs['Scenario']) if all(s in k for s in [x_scenarios[1].split(' ')[0],x_scenarios[1].split(' ')[1],y_scenarios[0].split(' ')[0],y_scenarios[0].split(' ')[1],' '+time])), None)
    i3 = next((i for i, k in enumerate(cacs['Scenario']) if all(s in k for s in [x_scenarios[2].split(' ')[0],x_scenarios[2].split(' ')[1],y_scenarios[0].split(' ')[0],y_scenarios[0].split(' ')[1],' '+time])), None)
    i4 = next((i for i, k in enumerate(cacs['Scenario']) if all(s in k for s in [x_scenarios[3].split(' ')[0],x_scenarios[3].split(' ')[1],y_scenarios[0].split(' ')[0],y_scenarios[0].split(' ')[1],' '+time])), None)
    i5 = next((i for i, k in enumerate(cacs['Scenario']) if all(s in k for s in [x_scenarios[0].split(' ')[0],x_scenarios[0].split(' ')[1],y_scenarios[1].split(' ')[0],y_scenarios[1].split(' ')[1],' '+time])), None)
    i6 = next((i for i, k in enumerate(cacs['Scenario']) if all(s in k for s in [x_scenarios[1].split(' ')[0],x_scenarios[1].split(' ')[1],y_scenarios[1].split(' ')[0],y_scenarios[1].split(' ')[1],' '+time])), None)
    i7 = next((i for i, k in enumerate(cacs['Scenario']) if all(s in k for s in [x_scenarios[2].split(' ')[0],x_scenarios[2].split(' ')[1],y_scenarios[1].split(' ')[0],y_scenarios[1].split(' ')[1],' '+time])), None)
    i8 = next((i for i, k in enumerate(cacs['Scenario']) if all(s in k for s in [x_scenarios[3].split(' ')[0],x_scenarios[3].split(' ')[1],y_scenarios[1].split(' ')[0],y_scenarios[1].split(' ')[1],' '+time])), None)
    i9 = next((i for i, k in enumerate(cacs['Scenario']) if all(s in k for s in [x_scenarios[0].split(' ')[0],x_scenarios[0].split(' ')[1],y_scenarios[2].split(' ')[0],y_scenarios[2].split(' ')[1],' '+time])), None)
    i10 = next((i for i, k in enumerate(cacs['Scenario']) if all(s in k for s in [x_scenarios[1].split(' ')[0],x_scenarios[1].split(' ')[1],y_scenarios[2].split(' ')[0],y_scenarios[2].split(' ')[1],' '+time])), None)
    i11 = next((i for i, k in enumerate(cacs['Scenario']) if all(s in k for s in [x_scenarios[2].split(' ')[0],x_scenarios[2].split(' ')[1],y_scenarios[2].split(' ')[0],y_scenarios[2].split(' ')[1],' '+time])), None)
    i12 = next((i for i, k in enumerate(cacs['Scenario']) if all(s in k for s in [x_scenarios[3].split(' ')[0],x_scenarios[3].split(' ')[1],y_scenarios[2].split(' ')[0],y_scenarios[2].split(' ')[1],' '+time])), None)
    i13 = next((i for i, k in enumerate(cacs['Scenario']) if all(s in k for s in [x_scenarios[0].split(' ')[0],x_scenarios[0].split(' ')[1],y_scenarios[3].split(' ')[0],y_scenarios[3].split(' ')[1],' '+time])), None)
    i14 = next((i for i, k in enumerate(cacs['Scenario']) if all(s in k for s in [x_scenarios[1].split(' ')[0],x_scenarios[1].split(' ')[1],y_scenarios[3].split(' ')[0],y_scenarios[3].split(' ')[1],' '+time])), None)
    i15 = next((i for i, k in enumerate(cacs['Scenario']) if all(s in k for s in [x_scenarios[2].split(' ')[0],x_scenarios[2].split(' ')[1],y_scenarios[3].split(' ')[0],y_scenarios[3].split(' ')[1],' '+time])), None)
    i16 = next((i for i, k in enumerate(cacs['Scenario']) if all(s in k for s in [x_scenarios[3].split(' ')[0],x_scenarios[3].split(' ')[1],y_scenarios[3].split(' ')[0],y_scenarios[3].split(' ')[1],' '+time])), None)

    # Matrix of conversion techs
    preferred_techs = [
        [cacs['Best pathway'][i1].split('__')[0], cacs['Best pathway'][i2].split('__')[0], cacs['Best pathway'][i3].split('__')[0], cacs['Best pathway'][i4].split('__')[0]],
        [cacs['Best pathway'][i5].split('__')[0], cacs['Best pathway'][i6].split('__')[0], cacs['Best pathway'][i7].split('__')[0], cacs['Best pathway'][i8].split('__')[0]],
        [cacs['Best pathway'][i9].split('__')[0], cacs['Best pathway'][i10].split('__')[0], cacs['Best pathway'][i11].split('__')[0], cacs['Best pathway'][i12].split('__')[0]],
        [cacs['Best pathway'][i13].split('__')[0], cacs['Best pathway'][i14].split('__')[0], cacs['Best pathway'][i15].split('__')[0], cacs['Best pathway'][i16].split('__')[0]],
    ]
    
    # gas_type = preferred_techs.copy() # To get the same shape (changes previous!!!)
    gas_type = [[0,0,0,0],
                [0,0,0,0],
                [0,0,0,0],
                [0,0,0,0]
                ]
    for r in range(len(preferred_techs)):
        for c in range(len(preferred_techs[r])):
            if preferred_techs[r][c].split('_')[0] == ('upgr' or 'meth'):
                gas_type[r][c] = 'CH4'
            elif preferred_techs[r][c].split('_')[0] == ('smr' or 'mp' or 'elz'):
                gas_type[r][c] = 'H2'

    # Gas type to colors
    color_map = {"H2": "steelblue", "CH4": "forestgreen"}

    fig, ax = plt.subplots(figsize=(6, 6))

    # Draw background colors
    for i in range(len(y_scenarios)):
        for j in range(len(x_scenarios)):
            ax.add_patch(
                plt.Rectangle((j, i), 1, 1,
                          facecolor=color_map[gas_type[i][j]],
                          edgecolor="black")
            )
            # Add text (preferred tech)
            ax.text(j+0.5, i+0.5, preferred_techs[i][j],
                ha="center", va="center", fontsize=9)

    # Set ticks
    ax.set_xticks(np.arange(len(x_scenarios)) + 0.5)
    ax.set_xticklabels(x_scenarios, rotation=45, ha="right")
    ax.set_yticks(np.arange(len(y_scenarios)) + 0.5)
    ax.set_yticklabels(y_scenarios)

    # Adjust limits
    ax.set_xlim(0, len(x_scenarios))
    ax.set_ylim(0, len(y_scenarios))

    ax.invert_yaxis()  # Optional: make first row at the top
    # ax.set_xlabel("Scenario parameter X")
    # ax.set_ylabel("Scenario parameter Y")

    # Legend for colors
    # from matplotlib.patches import Patch
    # legend_elements = [Patch(facecolor="skyblue", edgecolor="black", label="H2"),
    #                Patch(facecolor="lightgreen", edgecolor="black", label="CH4")]
    # ax.legend(handles=legend_elements, title="Gas type", loc="upper right")

    plt.tight_layout()
    plt.show()
    
    
    
    
    
    
    
    
    
    
    
    