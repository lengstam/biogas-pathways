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
import re
import kpis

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
            end_use = pw.split('__')[2] # Pick utilisation part of pathway
            marker = markers.get(end_use, 'x') # Default 'x' if not found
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
            end_use = pw.split('__')[2] # Pick utilisation part of pathway
            marker = markers.get(end_use, 'x') # Default 'x' if not found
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
    
    
def npc_ems(scenarios, scen_plot, pw_plot, excl):
    """
    """
    fig, ax = plt.subplots()
    plt.axhline(0, color='gray')
    markers = {'hdr': 'o', 'shp': 'p', 'meoh': '^', 'nh3': 'd',
        'stl': 's', 'iht': 'X', 'pow': '*', 'chp': 'P'}
    conv_colors = {
        'upgr': 'seagreen',
        'meth': 'springgreen',
        'smr': 'teal',
        'e-smr': 'lightseagreen',
        'mp': 'skyblue'
        }
    for scen in scenarios:
        if excl and any(x in scenarios[scen].full_scenario for x in excl):
            continue
        for pw in scenarios[scen].pathways:
            # Different markers per end-use
            end_use = pw.split('__')[2] # Pick utilisation part of pathway
            marker = markers.get(end_use, 'x') # Default 'x' if not found
            if all(x in scenarios[scen].full_scenario for x in scen_plot) and (scen_plot or pw_plot):
                if all(x in pw for x in pw_plot) and (scen_plot or pw_plot):
                    ax.plot(scenarios[scen].pathways[pw]['Avoided CO2']/1000000, scenarios[scen].pathways[pw]['NPC']/1000000, marker=marker, color='red', markersize=7)
            # Define technology
            conv_tech = pw.split('__')[0].split('_')[0]  # first part = conversion technology
            if conv_tech == 'smr':
                smr_type = pw.split('__')[0].split('_')[1]
                if smr_type == 'el':
                    conv_tech = 'e-smr'
            color = conv_colors.get(conv_tech, 'gray')  # fallback = gray
            # Plot
            ax.plot(scenarios[scen].pathways[pw]['Avoided CO2']/1000000, scenarios[scen].pathways[pw]['NPC']/1000000, marker=marker, color=color, markersize=5)
    plt.xlim(0,1.5)
    plt.ylim(0,200)
    plt.xlabel('Total climate mitigation potential [MtCO2eq]')
    plt.ylabel('Lifetie abatement cost [M€]')
    plt.grid(True)
    # Legend
    gas_patches = [Patch(facecolor="seagreen", edgecolor="black", label="CH$_4$"),
        Patch(facecolor="lightseagreen", edgecolor="black", label="H$_2$")]
    marker_handles = [mlines.Line2D([], [], color="black", marker=m, linestyle="None", markersize=7, label=k.upper())
        for k, m in markers.items()]
    legend1 = ax.legend(handles=gas_patches, title="Gas type", loc="upper right")
    ax.add_artist(legend1)  # keep this when adding a second legend
    legend2 = ax.legend(handles=marker_handles, title="End-use sector", loc="upper left")
    plt.tight_layout()
    plt.show()


def npc_ems_split(scenarios, scen_plot, pw_plot, excl):
    """
    Create subplots per end-use showing NPC vs Avoided CO2.
    """
    conv_colors = {
        'upgr': 'seagreen',
        'meth': 'springgreen',
        'smr': 'teal',
        'e-smr': 'lightseagreen',
        'mp': 'aquamarine'
        }

    # Get end-uses
    end_uses = sorted({pw.split('__')[2] for scen in scenarios for pw in scenarios[scen].pathways})
    n = len(end_uses)
    ncols = 3
    nrows = (n + ncols - 1) // ncols  # round up

    fig, axes = plt.subplots(nrows=nrows, ncols=ncols, figsize=(15, 10), sharex=True, sharey=True)
    axes = axes.flatten()

    # Get global min/max for axis limits
    all_x, all_y = [], []

    for i, end_use in enumerate(end_uses):
        ax = axes[i]
        ax.axhline(0, color='gray', linewidth=0.8)

        for scen in scenarios:
            if excl and any(x in scenarios[scen].full_scenario for x in excl):
                continue
            for pw in scenarios[scen].pathways:
                if pw.split('__')[2] != end_use:
                    continue  # only plot current end-use

                # marker = markers.get(end_use, 'x')
                conv_tech = pw.split('__')[0].split('_')[0]  # first part = conversion technology
                if conv_tech == 'smr':
                    smr_type = pw.split('__')[0].split('_')[1]
                    if smr_type == 'el':
                        conv_tech = 'e-smr'
                color = conv_colors.get(conv_tech, 'gray')  # fallback = gray

                if scen_plot and not all(x in scenarios[scen].full_scenario for x in scen_plot):
                    continue
                if pw_plot and not all(x in pw for x in pw_plot):
                    continue

                x = scenarios[scen].pathways[pw]['Avoided CO2'] / 1000000
                y = scenarios[scen].pathways[pw]['NPC'] / 1000000

                # Store for global axis limits
                all_x.append(x)
                all_y.append(y)

                # Highlight selected scenarios
                if scen_plot and all(x in scenarios[scen].full_scenario for x in scen_plot) \
                    and pw_plot and all(x in pw for x in pw_plot):
                        ax.plot(x, y, marker='o', color='red', markersize=5)
                else:
                    ax.plot(x, y, marker='o', color=color, markersize=5)


        ax.set_title(end_use.upper())
        ax.grid(True)

    # Remove unused axes
    for j in range(i+1, len(axes)):
        fig.delaxes(axes[j])

    # Apply axis limits
    if all_x and all_y:
        x_min, x_max = min(all_x), max(all_x)
        y_min, y_max = min(all_y), max(all_y)
        for ax in axes[:n]:
            ax.set_xlim(0, max(1.5, x_max * 1.05))
            ax.set_ylim(0, max(200, y_max * 1.05))

    # Shared labels
    fig.text(0.5, 0.01, 'Total climate mitigation potential [MtCO2eq]', ha='center')
    fig.text(0.01, 0.5, 'Net present cost [M€]', va='center', rotation='vertical')

    # # Legend
    # gas_patches = [
    #     Patch(facecolor="seagreen", edgecolor="black", label="CH$_4$"),
    #     Patch(facecolor="lightseagreen", edgecolor="black", label="H$_2$")
    # ]
    # marker_handles = [
    #     mlines.Line2D([], [], color="black", marker=m, linestyle="None", markersize=7, label=k.upper())
    #     for k, m in markers.items()
    # ]
    # fig.legend(handles=gas_patches, loc="upper center", ncol=6, frameon=False)
    
    conv_patches = [Patch(facecolor=color, edgecolor="black", label=tech.upper()) for tech, color in conv_colors.items()]
    legend1 = fig.legend(handles=conv_patches, title="Conversion technology", loc="upper center", ncol=5, frameon=False)
    fig.add_artist(legend1)

    plt.tight_layout(rect=[0, 0, 1, 0.95])
    plt.show()


def lcox_ems_split(scenarios, scen_plot, pw_plot, excl):
    """
    Create subplots per end-use showing LCOX vs Avoided CO2.
    """
    conv_colors = {
        'upgr': 'seagreen',
        'meth': 'springgreen',
        'smr': 'teal',
        'e-smr': 'lightseagreen',
        'mp': 'aquamarine'
        }

    # Get end-uses
    end_uses = sorted({pw.split('__')[2] for scen in scenarios for pw in scenarios[scen].pathways})
    n = len(end_uses)
    if n > 4:
        ncols = 3
    else:
        ncols = 2
    nrows = (n + ncols - 1) // ncols  # round up

    fig, axes = plt.subplots(nrows=nrows, ncols=ncols, figsize=(15, 10), sharex=True, sharey=False)
    axes = axes.flatten()

    # Get global min/max for axis limits
    all_x, all_y = [], []

    for i, end_use in enumerate(end_uses):
        ax = axes[i]
        ax.axhline(0, color='gray', linewidth=0.8)
        use_y = []

        for scen in scenarios:
            if excl and any(x in scenarios[scen].full_scenario for x in excl):
                continue
            for pw in scenarios[scen].pathways:
                if pw.split('__')[2] != end_use:
                    continue  # only plot current end-use

                # marker = markers.get(end_use, 'x')
                conv_tech = pw.split('__')[0].split('_')[0]  # first part = conversion technology
                if conv_tech == 'smr':
                    smr_type = pw.split('__')[0].split('_')[1]
                    if smr_type == 'el':
                        conv_tech = 'e-smr'
                color = conv_colors.get(conv_tech, 'gray')  # fallback = gray

                if scen_plot and not all(x in scenarios[scen].full_scenario for x in scen_plot):
                    continue
                if pw_plot and not all(x in pw for x in pw_plot):
                    continue

                x = scenarios[scen].pathways[pw]['BCMP']
                y = scenarios[scen].pathways[pw]['LCOX']

                # Store for global axis limits
                all_x.append(x)
                all_y.append(y)
                use_y.append(y)

                # Highlight selected scenarios
                if scen_plot and all(x in scenarios[scen].full_scenario for x in scen_plot) \
                    and pw_plot and all(x in pw for x in pw_plot):
                        ax.plot(x, y, marker='o', color='red', markersize=5)
                else:
                    ax.plot(x, y, marker='o', color=color, markersize=5)


        ax.set_title(end_use.upper())
        ax.set_ylabel('LCOX [€/X]')
        if max(use_y) < 10:
            y_max = math.ceil(max(use_y)/1)*1
        elif max(use_y) < 100:
            y_max = math.ceil(max(use_y)/10)*10
        elif max(use_y) < 1000:
            y_max = math.ceil(max(use_y)/100)*100
        elif max(use_y) < 10000:
            y_max = math.ceil(max(use_y)/1000)*1000
        ax.set_ylim(0,y_max)
        ax.grid(True)

    # Remove unused axes
    for j in range(i+1, len(axes)):
        fig.delaxes(axes[j])

    # Apply axis limits
    if all_x:# and all_y:
        x_min, x_max = min(all_x), max(all_x)
        # y_min, y_max = min(all_y), max(all_y)
        for ax in axes[:n]:
            ax.set_xlim(0, max(1.0, x_max * 1.05))
            # ax.set_ylim(0, max(200, y_max * 1.05))

    # Shared labels
    fig.text(0.5, 0.01, 'Biogas climate mitigation potential [tCO2eq/MWh]', ha='center')
    # fig.text(0.01, 0.5, 'LCOX [€/X]', va='center', rotation='vertical')

    # # Legend
    # gas_patches = [
    #     Patch(facecolor="seagreen", edgecolor="black", label="CH$_4$"),
    #     Patch(facecolor="lightseagreen", edgecolor="black", label="H$_2$")
    # ]
    # marker_handles = [
    #     mlines.Line2D([], [], color="black", marker=m, linestyle="None", markersize=7, label=k.upper())
    #     for k, m in markers.items()
    # ]
    # fig.legend(handles=gas_patches, loc="upper center", ncol=6, frameon=False)
    
    conv_patches = [Patch(facecolor=color, edgecolor="black", label=tech.upper()) for tech, color in conv_colors.items()]
    legend1 = fig.legend(handles=conv_patches, title="Conversion technology", loc="upper center", ncol=5, frameon=False)
    fig.add_artist(legend1)

    plt.tight_layout(rect=[0, 0, 1, 0.95])
    plt.show()
    
    
def cac_comp(scenarios, scen_plot, eu_plot):
    """
    """
    cac_data = []
    lcca_data = []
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
                    lcca_data.append(scenarios[scen].pathways[pw]['LCCA'])
    ax.bar(label, cac_data, width=width, color=colors)
    ax.plot(label, lcca_data, color='k', ls='', marker='o')
    ax.set_ylim(-200,1000)
    ax.set_ylabel('Abatement cost [€/tCO2eq]')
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
    neg_colors = ['lightgrey','mediumpurple']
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
                    'Biogas': scenarios[scen].pathways[pw]['Conversion'].lcoe_bg,
                    'Conversion technology': scenarios[scen].pathways[pw]['Conversion'].lcoe_tech,
                    'Conversion electricity': scenarios[scen].pathways[pw]['Conversion'].lcoe_el,
                    # 'Processing technology': np.array([scenarios[scen].pathways[pw]['Distribution'].lcoe_tech]),
                    # 'Processing electricity': np.array([scenarios[scen].pathways[pw]['Distribution'].lcoe_el]),
                    'Distribution': scenarios[scen].pathways[pw]['Distribution'].lcoe_dist+scenarios[scen].pathways[pw]['Distribution'].lcoe_tech+scenarios[scen].pathways[pw]['Distribution'].lcoe_el,
                    'Carbon handling': scenarios[scen].pathways[pw]['Conversion'].lcoe_cdr
                    }
                bottom_pos = np.zeros(1)
                    
                i = 0 # counter
                for boolean, lcoh_dat in lcoh_data.items():
                    p = ax.bar(y, lcoh_dat, width, label=boolean if y == 0 else None, bottom=bottom_pos, color=pos_colors[i], zorder=2)
                    bottom_pos += lcoh_dat
                    i += 1
                if sum(lcoh_data.values()) > max_lim:
                    max_lim = math.ceil(sum(lcoh_data.values())/100) * 100
                    
                negative_data = {
                    'Carbon income': scenarios[scen].pathways[pw]['Conversion'].lcoe_cdr_neg,
                    'Oxygen': scenarios[scen].pathways[pw]['Conversion'].lcoe_o2
                    }
                    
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
    ax.set_ylim(-200,400)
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
                    'Biogas': scenarios[scen].pathways[pw]['Conversion'].nci_biogas,
                    'Conversion': scenarios[scen].pathways[pw]['Conversion'].nci_el+scenarios[scen].pathways[pw]['Conversion'].nci_heat,
                    'Distribution': scenarios[scen].pathways[pw]['Distribution'].nci_dist_el+scenarios[scen].pathways[pw]['Distribution'].nci_dist_fuel,
                    'Carbon handling': scenarios[scen].pathways[pw]['Conversion'].nci_cdr
                    }
                bottom_pos = np.zeros(1)
                    
                i = 0 # counter
                for boolean, lcoh_dat in lcoh_data.items():
                    p = ax.bar(y, lcoh_dat, width, label=boolean if y == 0 else None, bottom=bottom_pos, color=pos_colors[i], zorder=2)
                    bottom_pos += lcoh_dat
                    i += 1
                if sum(lcoh_data.values()) > max_lim:
                    max_lim = math.ceil(sum(lcoh_data.values())/100) * 100
                    
                negative_data = {'Carbon storage': -scenarios[scen].pathways[pw]['Conversion'].nci_cdr_neg}
                    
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
    
    
def bcmp_prod_breakdown(scenarios, scen_plot, use):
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
                    'Biogas': scenarios[scen].pathways[pw]['Conversion'].bcmp_biogas,
                    'Conversion': scenarios[scen].pathways[pw]['Conversion'].bcmp_el+scenarios[scen].pathways[pw]['Conversion'].bcmp_heat,
                    'Distribution': scenarios[scen].pathways[pw]['Distribution'].bcmp_el+scenarios[scen].pathways[pw]['Distribution'].bcmp_fuel,
                    'Carbon handling': scenarios[scen].pathways[pw]['Conversion'].bcmp_cdr
                    }
                bottom_pos = np.zeros(1)
                    
                i = 0 # counter
                for boolean, lcoh_dat in lcoh_data.items():
                    p = ax.bar(y, lcoh_dat, width, label=boolean if y == 0 else None, bottom=bottom_pos, color=pos_colors[i], zorder=2)
                    bottom_pos += lcoh_dat
                    i += 1
                if sum(lcoh_data.values()) > max_lim:
                    max_lim = math.ceil(sum(lcoh_data.values())/100) * 100
                    
                negative_data = {'Carbon storage': -scenarios[scen].pathways[pw]['Conversion'].bcmp_cdr_neg}
                    
                i = 0 # counter
                bottom_neg = np.zeros(1)
                for boolean, data in negative_data.items():
                    p = ax.bar(y, data, width, label=boolean if y == 0 else None, bottom=bottom_neg, color=neg_colors[i],zorder=2)
                    bottom_neg += data
                    i += 1
                if sum(negative_data.values()) < min_lim:
                    min_lim = math.floor(sum(negative_data.values())/100) * 100

                # Plot total values as markers
                total_values = np.array([scenarios[scen].pathways[pw]['BCMP prod']])
                ax.plot(y, total_values, ls='', marker='o', color='k', zorder=2)
                    
                y += 1
                    
    ax.set_xticks(x_positions)
    ax.set_xticklabels(x_labels, rotation=45, ha='right')
    # ax.set_ylim(min_lim,max_lim)
    ax.set_ylim(-400,200)
    ax.set_ylabel('BCMP prod [kgCO2eq/MWh biogas]')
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
    x_scenarios = ["ch4 st", "ch4 lt", "h2 st", "h2 lt"]
    y_scenarios = ["li low", "li hgh", "hi low", "hi hgh"]

    # x_scenarios = ["CH4 grid - Small biogas", "CH4 grid - Large biogas", "H2 grid - Small biogas", "H2 grid - Large biogas"]
    # y_scenarios = ["Low electricity - Low carbon", "Low electricity - High carbon", "High electricity - Low carbon", "High electricity - High carbon"]

    # Need to find the data that should go below through analysis of "scenarios"!
    
    # Get values for chosen utilisation sector
    cacs = results_cac[use]
    if time == ('st' or 'lt'): # Then plot should be based on gas, size, carbon, electricity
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
    else:
        i1 = next((i for i, k in enumerate(cacs['Scenario']) if all(s in k for s in [x_scenarios[0].split(' ')[0],x_scenarios[0].split(' ')[1],y_scenarios[0].split(' ')[0],y_scenarios[0].split(' ')[1]])), None)
        i2 = next((i for i, k in enumerate(cacs['Scenario']) if all(s in k for s in [x_scenarios[1].split(' ')[0],x_scenarios[1].split(' ')[1],y_scenarios[0].split(' ')[0],y_scenarios[0].split(' ')[1]])), None)
        i3 = next((i for i, k in enumerate(cacs['Scenario']) if all(s in k for s in [x_scenarios[2].split(' ')[0],x_scenarios[2].split(' ')[1],y_scenarios[0].split(' ')[0],y_scenarios[0].split(' ')[1]])), None)
        i4 = next((i for i, k in enumerate(cacs['Scenario']) if all(s in k for s in [x_scenarios[3].split(' ')[0],x_scenarios[3].split(' ')[1],y_scenarios[0].split(' ')[0],y_scenarios[0].split(' ')[1]])), None)
        i5 = next((i for i, k in enumerate(cacs['Scenario']) if all(s in k for s in [x_scenarios[0].split(' ')[0],x_scenarios[0].split(' ')[1],y_scenarios[1].split(' ')[0],y_scenarios[1].split(' ')[1]])), None)
        i6 = next((i for i, k in enumerate(cacs['Scenario']) if all(s in k for s in [x_scenarios[1].split(' ')[0],x_scenarios[1].split(' ')[1],y_scenarios[1].split(' ')[0],y_scenarios[1].split(' ')[1]])), None)
        i7 = next((i for i, k in enumerate(cacs['Scenario']) if all(s in k for s in [x_scenarios[2].split(' ')[0],x_scenarios[2].split(' ')[1],y_scenarios[1].split(' ')[0],y_scenarios[1].split(' ')[1]])), None)
        i8 = next((i for i, k in enumerate(cacs['Scenario']) if all(s in k for s in [x_scenarios[3].split(' ')[0],x_scenarios[3].split(' ')[1],y_scenarios[1].split(' ')[0],y_scenarios[1].split(' ')[1]])), None)
        i9 = next((i for i, k in enumerate(cacs['Scenario']) if all(s in k for s in [x_scenarios[0].split(' ')[0],x_scenarios[0].split(' ')[1],y_scenarios[2].split(' ')[0],y_scenarios[2].split(' ')[1]])), None)
        i10 = next((i for i, k in enumerate(cacs['Scenario']) if all(s in k for s in [x_scenarios[1].split(' ')[0],x_scenarios[1].split(' ')[1],y_scenarios[2].split(' ')[0],y_scenarios[2].split(' ')[1]])), None)
        i11 = next((i for i, k in enumerate(cacs['Scenario']) if all(s in k for s in [x_scenarios[2].split(' ')[0],x_scenarios[2].split(' ')[1],y_scenarios[2].split(' ')[0],y_scenarios[2].split(' ')[1]])), None)
        i12 = next((i for i, k in enumerate(cacs['Scenario']) if all(s in k for s in [x_scenarios[3].split(' ')[0],x_scenarios[3].split(' ')[1],y_scenarios[2].split(' ')[0],y_scenarios[2].split(' ')[1]])), None)
        i13 = next((i for i, k in enumerate(cacs['Scenario']) if all(s in k for s in [x_scenarios[0].split(' ')[0],x_scenarios[0].split(' ')[1],y_scenarios[3].split(' ')[0],y_scenarios[3].split(' ')[1]])), None)
        i14 = next((i for i, k in enumerate(cacs['Scenario']) if all(s in k for s in [x_scenarios[1].split(' ')[0],x_scenarios[1].split(' ')[1],y_scenarios[3].split(' ')[0],y_scenarios[3].split(' ')[1]])), None)
        i15 = next((i for i, k in enumerate(cacs['Scenario']) if all(s in k for s in [x_scenarios[2].split(' ')[0],x_scenarios[2].split(' ')[1],y_scenarios[3].split(' ')[0],y_scenarios[3].split(' ')[1]])), None)
        i16 = next((i for i, k in enumerate(cacs['Scenario']) if all(s in k for s in [x_scenarios[3].split(' ')[0],x_scenarios[3].split(' ')[1],y_scenarios[3].split(' ')[0],y_scenarios[3].split(' ')[1]])), None)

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
    
    
def scenario_matrix_techs(results_cac, use, time):
    """
    Shows the preferred conversion technology in each background system scenario for a specific end-use.
    """
        
    # Define scenario alternatives (can text be on two rows?)
    x_scenarios = ["ch4 st", "ch4 lt", "h2 st", "h2 lt"]
    y_scenarios = ["li low", "li hgh", "hi low", "hi hgh"]

    # x_scenarios = ["CH4 grid - Small biogas", "CH4 grid - Large biogas", "H2 grid - Small biogas", "H2 grid - Large biogas"]
    # y_scenarios = ["Low electricity - Low carbon", "Low electricity - High carbon", "High electricity - Low carbon", "High electricity - High carbon"]

    # Need to find the data that should go below through analysis of "scenarios"!
    
    # Get values for chosen utilisation sector
    cacs = results_cac[use]
    if time == ('st' or 'lt'): # Then plot should be based on gas, size, carbon, electricity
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
    else:
        i1 = next((i for i, k in enumerate(cacs['Scenario']) if all(s in k for s in [x_scenarios[0].split(' ')[0],x_scenarios[0].split(' ')[1],y_scenarios[0].split(' ')[0],y_scenarios[0].split(' ')[1]])), None)
        i2 = next((i for i, k in enumerate(cacs['Scenario']) if all(s in k for s in [x_scenarios[1].split(' ')[0],x_scenarios[1].split(' ')[1],y_scenarios[0].split(' ')[0],y_scenarios[0].split(' ')[1]])), None)
        i3 = next((i for i, k in enumerate(cacs['Scenario']) if all(s in k for s in [x_scenarios[2].split(' ')[0],x_scenarios[2].split(' ')[1],y_scenarios[0].split(' ')[0],y_scenarios[0].split(' ')[1]])), None)
        i4 = next((i for i, k in enumerate(cacs['Scenario']) if all(s in k for s in [x_scenarios[3].split(' ')[0],x_scenarios[3].split(' ')[1],y_scenarios[0].split(' ')[0],y_scenarios[0].split(' ')[1]])), None)
        i5 = next((i for i, k in enumerate(cacs['Scenario']) if all(s in k for s in [x_scenarios[0].split(' ')[0],x_scenarios[0].split(' ')[1],y_scenarios[1].split(' ')[0],y_scenarios[1].split(' ')[1]])), None)
        i6 = next((i for i, k in enumerate(cacs['Scenario']) if all(s in k for s in [x_scenarios[1].split(' ')[0],x_scenarios[1].split(' ')[1],y_scenarios[1].split(' ')[0],y_scenarios[1].split(' ')[1]])), None)
        i7 = next((i for i, k in enumerate(cacs['Scenario']) if all(s in k for s in [x_scenarios[2].split(' ')[0],x_scenarios[2].split(' ')[1],y_scenarios[1].split(' ')[0],y_scenarios[1].split(' ')[1]])), None)
        i8 = next((i for i, k in enumerate(cacs['Scenario']) if all(s in k for s in [x_scenarios[3].split(' ')[0],x_scenarios[3].split(' ')[1],y_scenarios[1].split(' ')[0],y_scenarios[1].split(' ')[1]])), None)
        i9 = next((i for i, k in enumerate(cacs['Scenario']) if all(s in k for s in [x_scenarios[0].split(' ')[0],x_scenarios[0].split(' ')[1],y_scenarios[2].split(' ')[0],y_scenarios[2].split(' ')[1]])), None)
        i10 = next((i for i, k in enumerate(cacs['Scenario']) if all(s in k for s in [x_scenarios[1].split(' ')[0],x_scenarios[1].split(' ')[1],y_scenarios[2].split(' ')[0],y_scenarios[2].split(' ')[1]])), None)
        i11 = next((i for i, k in enumerate(cacs['Scenario']) if all(s in k for s in [x_scenarios[2].split(' ')[0],x_scenarios[2].split(' ')[1],y_scenarios[2].split(' ')[0],y_scenarios[2].split(' ')[1]])), None)
        i12 = next((i for i, k in enumerate(cacs['Scenario']) if all(s in k for s in [x_scenarios[3].split(' ')[0],x_scenarios[3].split(' ')[1],y_scenarios[2].split(' ')[0],y_scenarios[2].split(' ')[1]])), None)
        i13 = next((i for i, k in enumerate(cacs['Scenario']) if all(s in k for s in [x_scenarios[0].split(' ')[0],x_scenarios[0].split(' ')[1],y_scenarios[3].split(' ')[0],y_scenarios[3].split(' ')[1]])), None)
        i14 = next((i for i, k in enumerate(cacs['Scenario']) if all(s in k for s in [x_scenarios[1].split(' ')[0],x_scenarios[1].split(' ')[1],y_scenarios[3].split(' ')[0],y_scenarios[3].split(' ')[1]])), None)
        i15 = next((i for i, k in enumerate(cacs['Scenario']) if all(s in k for s in [x_scenarios[2].split(' ')[0],x_scenarios[2].split(' ')[1],y_scenarios[3].split(' ')[0],y_scenarios[3].split(' ')[1]])), None)
        i16 = next((i for i, k in enumerate(cacs['Scenario']) if all(s in k for s in [x_scenarios[3].split(' ')[0],x_scenarios[3].split(' ')[1],y_scenarios[3].split(' ')[0],y_scenarios[3].split(' ')[1]])), None)

    # Matrix of conversion techs
    preferred_techs = [
        [cacs['Best pathway'][i1].split('__')[0], cacs['Best pathway'][i2].split('__')[0], cacs['Best pathway'][i3].split('__')[0], cacs['Best pathway'][i4].split('__')[0]],
        [cacs['Best pathway'][i5].split('__')[0], cacs['Best pathway'][i6].split('__')[0], cacs['Best pathway'][i7].split('__')[0], cacs['Best pathway'][i8].split('__')[0]],
        [cacs['Best pathway'][i9].split('__')[0], cacs['Best pathway'][i10].split('__')[0], cacs['Best pathway'][i11].split('__')[0], cacs['Best pathway'][i12].split('__')[0]],
        [cacs['Best pathway'][i13].split('__')[0], cacs['Best pathway'][i14].split('__')[0], cacs['Best pathway'][i15].split('__')[0], cacs['Best pathway'][i16].split('__')[0]],
    ]
    
    # gas_type = preferred_techs.copy() # To get the same shape (changes previous!!!)
    tech_type = [[0,0,0,0],
                [0,0,0,0],
                [0,0,0,0],
                [0,0,0,0]
                ]
    
    # Conversion tech
    for r in range(len(preferred_techs)):
        for c in range(len(preferred_techs[r])):
            tech_type[r][c] = preferred_techs[r][c].split('_')[0]
            if preferred_techs[r][c].split('_')[0] == 'smr' and preferred_techs[r][c].split('_')[1] == 'el':
                tech_type[r][c] = 'e-smr'

    # Gas type to colors
    # color_map = {"H2": "steelblue", "CH4": "forestgreen"}
    color_map = {
        'upgr': 'seagreen',
        'meth': 'springgreen',
        'smr': 'teal',
        'e-smr': 'lightseagreen',
        'mp': 'aquamarine'
        }

    fig, ax = plt.subplots(figsize=(6, 6))

    # Draw background colors
    for i in range(len(y_scenarios)):
        for j in range(len(x_scenarios)):
            ax.add_patch(
                plt.Rectangle((j, i), 1, 1,
                          facecolor=color_map[tech_type[i][j]],
                          edgecolor="black")
            )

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
    #                 Patch(facecolor="lightgreen", edgecolor="black", label="CH4")]
    # ax.legend(handles=legend_elements, title="Gas type", loc="upper right")
    conv_patches = [Patch(facecolor=color, edgecolor="black", label=tech.upper()) for tech, color in color_map.items()]
    legend1 = fig.legend(handles=conv_patches, title="Conversion technology", loc="upper center", ncol=5, frameon=False)
    fig.add_artist(legend1)

    # plt.tight_layout()
    plt.show()
    
    
def scenario_matrix_techs_tot(results_cac, uses, time):
    """
    Create one matrix subplot per end-use showing the preferred conversion tech
    for different background system scenarios.
    """

    # --- Color scheme for conversion techs ---
    color_map = {
        'upgr': 'seagreen',
        'meth': 'springgreen',
        'smr': 'teal',
        'e-smr': 'lightseagreen',
        'mp': 'aquamarine'
    }

    # --- Determine subplot layout ---
    n_uses = len(uses)
    if n_uses < 5:
        ncols = 2
        nrows = int(np.ceil(n_uses / ncols))
    elif n_uses > 4:
        ncols = 3
        nrows = int(np.ceil(n_uses / ncols))
        
    # ncols = min(n_uses, 2)
    # nrows = int(np.ceil(n_uses / ncols))

    fig, axes = plt.subplots(
        nrows, ncols, figsize=(5*ncols, 5*nrows),
        sharex=True, sharey=True
    )
    axes = np.array(axes).reshape(-1)

    # --- Define scenario labels (for all subplots) ---
    x_scenarios = ["ch4 st", "ch4 lt", "h2 st", "h2 lt"]
    y_scenarios = ["li low", "li hgh", "hi low", "hi hgh"]

    # --- Loop over uses and fill subplots ---
    for ax, use in zip(axes, uses):
        cacs = results_cac[use]

        # Your internal logic for preferred_techs etc. stays the same, but moved inside loop:
        # (Here you’d include the part that finds i1–i16 and builds preferred_techs)
        # To keep this example functional, I’ll mock that matrix:
        if time == ('st' or 'lt'): # Then plot should be based on gas, size, carbon, electricity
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
        else:
            i1 = next((i for i, k in enumerate(cacs['Scenario']) if all(s in k for s in [x_scenarios[0].split(' ')[0],x_scenarios[0].split(' ')[1],y_scenarios[0].split(' ')[0],y_scenarios[0].split(' ')[1]])), None)
            i2 = next((i for i, k in enumerate(cacs['Scenario']) if all(s in k for s in [x_scenarios[1].split(' ')[0],x_scenarios[1].split(' ')[1],y_scenarios[0].split(' ')[0],y_scenarios[0].split(' ')[1]])), None)
            i3 = next((i for i, k in enumerate(cacs['Scenario']) if all(s in k for s in [x_scenarios[2].split(' ')[0],x_scenarios[2].split(' ')[1],y_scenarios[0].split(' ')[0],y_scenarios[0].split(' ')[1]])), None)
            i4 = next((i for i, k in enumerate(cacs['Scenario']) if all(s in k for s in [x_scenarios[3].split(' ')[0],x_scenarios[3].split(' ')[1],y_scenarios[0].split(' ')[0],y_scenarios[0].split(' ')[1]])), None)
            i5 = next((i for i, k in enumerate(cacs['Scenario']) if all(s in k for s in [x_scenarios[0].split(' ')[0],x_scenarios[0].split(' ')[1],y_scenarios[1].split(' ')[0],y_scenarios[1].split(' ')[1]])), None)
            i6 = next((i for i, k in enumerate(cacs['Scenario']) if all(s in k for s in [x_scenarios[1].split(' ')[0],x_scenarios[1].split(' ')[1],y_scenarios[1].split(' ')[0],y_scenarios[1].split(' ')[1]])), None)
            i7 = next((i for i, k in enumerate(cacs['Scenario']) if all(s in k for s in [x_scenarios[2].split(' ')[0],x_scenarios[2].split(' ')[1],y_scenarios[1].split(' ')[0],y_scenarios[1].split(' ')[1]])), None)
            i8 = next((i for i, k in enumerate(cacs['Scenario']) if all(s in k for s in [x_scenarios[3].split(' ')[0],x_scenarios[3].split(' ')[1],y_scenarios[1].split(' ')[0],y_scenarios[1].split(' ')[1]])), None)
            i9 = next((i for i, k in enumerate(cacs['Scenario']) if all(s in k for s in [x_scenarios[0].split(' ')[0],x_scenarios[0].split(' ')[1],y_scenarios[2].split(' ')[0],y_scenarios[2].split(' ')[1]])), None)
            i10 = next((i for i, k in enumerate(cacs['Scenario']) if all(s in k for s in [x_scenarios[1].split(' ')[0],x_scenarios[1].split(' ')[1],y_scenarios[2].split(' ')[0],y_scenarios[2].split(' ')[1]])), None)
            i11 = next((i for i, k in enumerate(cacs['Scenario']) if all(s in k for s in [x_scenarios[2].split(' ')[0],x_scenarios[2].split(' ')[1],y_scenarios[2].split(' ')[0],y_scenarios[2].split(' ')[1]])), None)
            i12 = next((i for i, k in enumerate(cacs['Scenario']) if all(s in k for s in [x_scenarios[3].split(' ')[0],x_scenarios[3].split(' ')[1],y_scenarios[2].split(' ')[0],y_scenarios[2].split(' ')[1]])), None)
            i13 = next((i for i, k in enumerate(cacs['Scenario']) if all(s in k for s in [x_scenarios[0].split(' ')[0],x_scenarios[0].split(' ')[1],y_scenarios[3].split(' ')[0],y_scenarios[3].split(' ')[1]])), None)
            i14 = next((i for i, k in enumerate(cacs['Scenario']) if all(s in k for s in [x_scenarios[1].split(' ')[0],x_scenarios[1].split(' ')[1],y_scenarios[3].split(' ')[0],y_scenarios[3].split(' ')[1]])), None)
            i15 = next((i for i, k in enumerate(cacs['Scenario']) if all(s in k for s in [x_scenarios[2].split(' ')[0],x_scenarios[2].split(' ')[1],y_scenarios[3].split(' ')[0],y_scenarios[3].split(' ')[1]])), None)
            i16 = next((i for i, k in enumerate(cacs['Scenario']) if all(s in k for s in [x_scenarios[3].split(' ')[0],x_scenarios[3].split(' ')[1],y_scenarios[3].split(' ')[0],y_scenarios[3].split(' ')[1]])), None)

        # Matrix of conversion techs
        preferred_techs = [
            [cacs['Best pathway'][i1].split('__')[0], cacs['Best pathway'][i2].split('__')[0], cacs['Best pathway'][i3].split('__')[0], cacs['Best pathway'][i4].split('__')[0]],
            [cacs['Best pathway'][i5].split('__')[0], cacs['Best pathway'][i6].split('__')[0], cacs['Best pathway'][i7].split('__')[0], cacs['Best pathway'][i8].split('__')[0]],
            [cacs['Best pathway'][i9].split('__')[0], cacs['Best pathway'][i10].split('__')[0], cacs['Best pathway'][i11].split('__')[0], cacs['Best pathway'][i12].split('__')[0]],
            [cacs['Best pathway'][i13].split('__')[0], cacs['Best pathway'][i14].split('__')[0], cacs['Best pathway'][i15].split('__')[0], cacs['Best pathway'][i16].split('__')[0]],
        ]

        # Convert to colors
        tech_type = [[0,0,0,0],
                    [0,0,0,0],
                    [0,0,0,0],
                    [0,0,0,0]
                    ]
        
        # Conversion tech
        for r in range(len(preferred_techs)):
            for c in range(len(preferred_techs[r])):
                tech_type[r][c] = preferred_techs[r][c].split('_')[0]
                if preferred_techs[r][c].split('_')[0] == 'smr' and preferred_techs[r][c].split('_')[1] == 'el':
                    tech_type[r][c] = 'e-smr'

        # Draw cells
        for i in range(len(y_scenarios)):
            for j in range(len(x_scenarios)):
                ax.add_patch(
                    plt.Rectangle(
                        (j, i), 1, 1,
                        facecolor=color_map[tech_type[i][j]],
                        edgecolor="black"
                    )
                )

        # Configure axes
        ax.set_xticks(np.arange(len(x_scenarios)) + 0.5)
        ax.set_xticklabels(x_scenarios, rotation=45, ha="right", fontsize=9)
        ax.set_yticks(np.arange(len(y_scenarios)) + 0.5)
        ax.set_yticklabels(y_scenarios, fontsize=9)
        ax.set_xlim(0, len(x_scenarios))
        ax.set_ylim(0, len(y_scenarios))
        ax.invert_yaxis()
        ax.set_title(f"{use}", fontsize=11)
        ax.set_aspect('equal')

    # Remove unused axes (if fewer uses than grid slots)
    for ax in axes[len(uses):]:
        fig.delaxes(ax)

    # --- Common legend ---
    conv_patches = [
        Patch(facecolor=color, edgecolor="black", label=tech.upper())
        for tech, color in color_map.items()
    ]
    fig.legend(
        handles=conv_patches,
        title="Conversion technology",
        loc="upper center",
        ncol=len(color_map),
        frameon=False,
        bbox_to_anchor=(0.5, 1.03)
    )

    # --- Common axis labels ---
    # fig.supxlabel("Scenario axis X (gas type × size)", fontsize=16, y=0.02)
    # fig.supylabel("Scenario axis Y (electricity × carbon)", fontsize=16, x=0)

    plt.tight_layout()
    plt.show()
    
    
def gas_switches(data, scenario):
    """
    Generates a horizontal bar chart showing CH4/H2 preference depending on electricity price in a given scenario
    """
    # Plot gas switches (horizontal bar chart)
    # Extract data from dataframes
    plot_data = data.loc[data['Scenario'].isin([scenario])]

    tech_colors = {
        'upgr': 'seagreen',
        'meth': 'springgreen',
        'smr': 'teal',
        'e-smr': 'lightseagreen',
        'mp': 'aquamarine'
        }

    # Set max value for x-axis
    x_max = math.ceil((max(plot_data['Break-even'].max())+1)/50) * 50  # adjust as needed

    fig, ax = plt.subplots()

    for i, row in plot_data.iterrows():
        end_use = row['End use']
        switches = row['Switches']
        breakevens = row['Break-even']
        gas_dom = row['Gas dominance']

        left = 0  # start at x=0

        if switches == 0 or len(gas_dom[0].split(' ')) <= 1: # If no switch, assume a single technology dominates
            tech = gas_dom[0]
            ax.barh(end_use, x_max, left=left, color=tech_colors[tech], zorder=2)
        else:
            for j in range(switches):
                switch = gas_dom[j]
                from_tech, to_tech = switch.split(' to ')
                
                # Bar for technology before the switch
                ax.barh(end_use, breakevens[j]-left, left=left, color=tech_colors.get(from_tech, 'gray'), zorder=2)
                left = breakevens[j]  # move left to the breakeven point

            # After the last switch, extend bar to x_max with last technology
            last_tech = gas_dom[-1].split(" to ")[-1]
            ax.barh(end_use, x_max-left, left=left, color=tech_colors.get(last_tech, 'gray'), zorder=2)

    # Legend
    legend_handles = [
    Patch(color="steelblue", label="Hydrogen"),
    Patch(color="forestgreen", label="Methane")]
    ax.legend(handles=legend_handles)

    ax.set_xlim(0, x_max)
    ax.set_xlabel('Break-even point [€/??]')
    ax.set_ylabel('Utilisation sector')
    ax.invert_yaxis()
    plt.grid(True, axis='x', zorder=0)
    plt.tight_layout()
    plt.show()
    
    
def ep_cv_heatmap(scenario_data, pathways, kpi="CAC", ncols=2, cmap="viridis", 
                  shared_cbar=False, vmin=None, vmax=None):
    """
    Plot heatmaps for multiple pathways showing influence of EP and CV on a KPI.

    Parameters
    ----------
    total_sens : dict
        Dictionary structured as { "EP: x, CV: y": {pathway: kpi_value} }
    pathways : list of str
        List of pathway keys to plot
    kpi_label : str, optional
        Label for colorbar (e.g., 'CAC')
    ncols : int, optional
        Number of columns in subplot grid
    cmap : str, optional
        Colormap for heatmaps
    shared_cbar : bool, optional
        If True, use one shared colorbar across all plots
    vmin, vmax : float, optional
        Manual color scale limits. If None, values are determined automatically.
    """
    # --- Extract EP and CV ranges ---
    ep_vals, cv_vals, data = [], [], {}
    key_pattern = re.compile(r"EP:\s*(-?\d+),\s*CV:\s*(-?\d+)")

    for key, subdict in scenario_data.items():
        match = key_pattern.match(key)
        if not match:
            continue
        ep = int(match.group(1))
        cv = int(match.group(2))
        ep_vals.append(ep)
        cv_vals.append(cv)
        for p in pathways:
            if p in subdict:
                data[(p, ep, cv)] = subdict[p]

    ep_vals = sorted(set(ep_vals))
    cv_vals = sorted(set(cv_vals))

    # --- Setup subplot grid ---
    nrows = math.ceil(len(pathways) / ncols)
    fig, axes = plt.subplots(nrows=nrows, ncols=ncols, figsize=(6*ncols, 5*nrows), squeeze=False)

    # Determine color limits if shared scale is requested
    if shared_cbar and (vmin is None or vmax is None):
        values = [v for (_, _, _), v in data.items() if not np.isnan(v)]
        if values:
            if vmin is None:
                vmin = np.nanmin(values)
            if vmax is None:
                vmax = np.nanmax(values)

    images = []
    for idx, pathway in enumerate(pathways):
        row, col = divmod(idx, ncols)
        ax = axes[row, col]

        # Build 2D grid for pathway
        Z = np.full((len(cv_vals), len(ep_vals)), np.nan)
        for i, cv in enumerate(cv_vals):
            for j, ep in enumerate(ep_vals):
                Z[i, j] = data.get((pathway, ep, cv), np.nan)

        # Plot heatmap
        im = ax.imshow(
            Z, origin="lower",
            extent=[min(ep_vals), max(ep_vals), min(cv_vals), max(cv_vals)],
            aspect="auto", cmap=cmap,
            vmin=vmin, vmax=vmax
        )
        images.append(im)

        ax.set_title(pathway)
        ax.set_xlabel("Electricity Price [€/MWh]")
        ax.set_ylabel("Carbon Value [€/tCO₂eq]")

        # Individual colorbar if not shared
        if not shared_cbar:
            fig.colorbar(im, ax=ax, label=kpi)

    # Hide unused axes
    for idx in range(len(pathways), nrows*ncols):
        row, col = divmod(idx, ncols)
        axes[row, col].axis("off")

    # Shared colorbar
    if shared_cbar and images:
        cbar = fig.colorbar(images[0], ax=axes, orientation="vertical", fraction=0.025, pad=0.02)
        cbar.set_label(kpi)

    # plt.tight_layout()
    plt.show()

    
def ep_cv_breakeven_points(scenario_data, use, kpi_label):
    ep, cv, prefs = kpis.prep_ep_cv_data(scenario_data, use)

    # Extract conversion tech only (first part of string)
    conv_prefs = [p.split("__")[0] for p in prefs]

    # Define colors
    manual_colors = {
        'upgr': 'seagreen',
        'meth': 'springgreen',
        'smr': 'teal',
        'mp': 'lightseagreen'
        }
    unique_convs = list(set(conv_prefs))
    conv_to_color = {conv: manual_colors.get(conv, "gray") for conv in unique_convs}

    plt.figure(figsize=(8,6))
    for conv in unique_convs:
        idx = [i for i, p in enumerate(conv_prefs) if p == conv]
        plt.scatter(
            [ep[i] for i in idx],
            [cv[i] for i in idx],
            c=[conv_to_color[conv]],
            label=conv,
            s=40
        )

    plt.xlabel("Electricity price [€/MWh]")
    plt.ylabel("Carbon value [€/tCO₂]")
    # plt.title(f"Preferred conversion (lowest {kpi_label}) for end-use '{use}'")
    plt.legend(title="Preferred conversion")
    plt.show()


def ep_cv_breakeven_grid(scenario_data, use, kpi_label):
    ep, cv, prefs, __ = kpis.prep_ep_cv_data(scenario_data, use)

    # Extract conversion tech only (first part of string)
    conv_prefs = [p.split("__")[0] for p in prefs]

    # Build arrays for grid
    ep_vals = sorted(set(ep))
    cv_vals = sorted(set(cv))
    EP, CV = np.meshgrid(ep_vals, cv_vals)

    Z = np.empty_like(EP, dtype=object)  # to store winner strings

    for i, cvv in enumerate(cv_vals):
        for j, epp in enumerate(ep_vals):
            try:
                idx = ep.index(epp)  # find matching index
                # but we need the pair (ep,cv) specifically:
                indices = [k for k, (e, c) in enumerate(zip(ep, cv)) if e == epp and c == cvv]
                if indices:
                    Z[i, j] = conv_prefs[indices[0]]
                else:
                    Z[i, j] = None
            except ValueError:
                Z[i, j] = None

    # Define colors
    manual_colors = {
        'upgr': 'seagreen',
        'meth': 'springgreen',
        'smr': 'teal',
        'e-smr': 'lightseagreen',
        'mp': 'aquamarine'
        }
    unique_convs = list(set(conv_prefs))
    conv_to_color = {conv: manual_colors.get(conv, "gray") for conv in unique_convs}
    
    # # Define manual colors if provided, else use colormap
    # unique_convs = sorted(set([z for row in Z for z in row if z is not None]))
    # if manual_colors:
    #     conv_to_color = {conv: manual_colors.get(conv, "gray") for conv in unique_convs}
    # else:
    #     colors = plt.cm.Set2(np.linspace(0, 1, len(unique_convs)))
    #     conv_to_color = dict(zip(unique_convs, colors))

    # Map Z into integers for pcolormesh
    conv_to_int = {conv: i for i, conv in enumerate(unique_convs)}
    Z_int = np.full_like(EP, -1, dtype=int)
    for i in range(Z.shape[0]):
        for j in range(Z.shape[1]):
            if Z[i, j] is not None:
                Z_int[i, j] = conv_to_int[Z[i, j]]

    cmap = plt.matplotlib.colors.ListedColormap([conv_to_color[c] for c in unique_convs])

    plt.figure(figsize=(8,6))
    plt.pcolormesh(EP, CV, Z_int, cmap=cmap, shading='auto')

    # Add legend with pretty names if provided
    labels = [conv for conv in unique_convs]
    handles = [plt.Line2D([0], [0], marker='s', color='w',
                          label=lab, markerfacecolor=conv_to_color[conv], markersize=12)
               for conv, lab in zip(unique_convs, labels)]
    plt.legend(handles=handles, title="Preferred technology", loc="best")
    plt.xlabel("Electricity price [€/MWh]")
    plt.ylabel("Carbon value [€/tCO₂]")
    # plt.title(f"Preferred pathway (lowest {kpi_label}) for end-use '{end_use}'")
    plt.show()


def ep_cv_breakeven_grid_tot(scenario_data, uses, kpi_label):

    n = len(uses)
    m = 1
    
    if n > 4:
        m = 2
        n = int(n / 2)
    fig, axes = plt.subplots(m, n, sharex=True, sharey=True)
    axes = np.array(axes).flatten()
    # Ensure axes iterable
    if n == 1:
        axes = [axes]

    for ax, use in zip(axes, uses):
        ep_cv_breakeven_grid_ax(ax, scenario_data, use, kpi_label)
        ax.set_aspect('equal', adjustable='box')

    manual_colors = {
    'upgr': 'seagreen', 'meth': 'springgreen',
    'smr': 'teal', 'e-smr': 'lightseagreen', 'mp': 'aquamarine'
    }

    unique_convs = list(manual_colors.keys())
    conv_to_color = manual_colors

    # Create legend handles
    handles = [
        plt.Line2D([0], [0], marker='s', color='w',
               label=tech, markerfacecolor=conv_to_color[tech], markersize=10)
        for tech in unique_convs
        ]

    # Add a common legend above all subplots
    fig.legend(
        handles=handles,
        loc='upper center',
        ncol=len(unique_convs),
        title="Preferred technology",
        fontsize=9,
        frameon=False,
        )    

    fig.supxlabel("Electricity price [€/MWh]", fontsize=11, y=0.15)
    fig.supylabel("Carbon value [€/tCO₂eq]", fontsize=11)
    
    fig.subplots_adjust(
        top=0.88,    # move legend closer
        bottom=0.1,  # move xlabel closer
        left=0.1,    # move ylabel closer
        right=0.97,  # small right margin
        wspace=0.05, # minimal horizontal space
        hspace=0.08  # minimal vertical space
        )

    plt.tight_layout()
    plt.show()
    

def ep_cv_breakeven_grid_ax(ax, scenario_data, use, kpi_label):
    ep, cv, prefs, __ = kpis.prep_ep_cv_data(scenario_data, use)

    conv_prefs = [p.split("__")[0] for p in prefs]

    # Build EP–CV grid
    ep_vals = sorted(set(ep))
    cv_vals = sorted(set(cv))
    EP, CV = np.meshgrid(ep_vals, cv_vals)

    Z = np.empty_like(EP, dtype=object)
    for i, cvv in enumerate(cv_vals):
        for j, epp in enumerate(ep_vals):
            indices = [k for k, (e, c) in enumerate(zip(ep, cv)) if e == epp and c == cvv]
            Z[i, j] = conv_prefs[indices[0]] if indices else None

    # Colors
    manual_colors = {
        'upgr': 'seagreen', 'meth': 'springgreen',
        'smr': 'teal', 'e-smr': 'lightseagreen', 'mp': 'aquamarine'
    }
    unique_convs = list(set(conv_prefs))
    conv_to_color = {c: manual_colors.get(c, 'gray') for c in unique_convs}
    conv_to_int = {c: i for i, c in enumerate(unique_convs)}

    Z_int = np.full_like(EP, -1, dtype=int)
    for i in range(Z.shape[0]):
        for j in range(Z.shape[1]):
            if Z[i, j] is not None:
                Z_int[i, j] = conv_to_int[Z[i, j]]

    cmap = plt.matplotlib.colors.ListedColormap([conv_to_color[c] for c in unique_convs])

    im = ax.pcolormesh(EP, CV, Z_int, cmap=cmap, shading='auto')
    # ax.set_xlabel("Electricity price [€/MWh]")
    # ax.set_ylabel("Carbon value [€/tCO₂eq]")
    ax.set_title(f"End-use: {use}")
    
    ax.set_xticks([0,100,200])
    # ax.set_xlim(0, 200)
    # ax.set_ylim(0, 500)
    
    # Legend
    # handles = [
    #     plt.Line2D([0], [0], marker='s', color='w',
    #                label=tech, markerfacecolor=conv_to_color[tech], markersize=10)
    #     for tech in unique_convs
    # ]
    # ax.legend(handles=handles, title="Preferred tech", fontsize=8)

    
def bg_sensitivity_cca(data, scenario, use, alts):
    """
    Generates a line chart showing KPI variation depending on biogas price for a given scenario and end-use.
    """
    # Find KPI
    kpi_label = data.columns[-2]
    # Set colors
    tech_colors = {
        'upgr': 'seagreen',
        'meth': 'springgreen',
        'smr': 'teal',
        'e-smr': 'lightseagreen',
        'mp': 'aquamarine'
        }
    # Find y axis limits
    # data.loc[data['Scenario'].isin([scenario]) & data['End-use'].isin([use])][kpi_label]
    y_min = math.floor((data.loc[data['Scenario'].isin([scenario]) & data['End-use'].isin([use])][kpi_label].min()+1)/100) * 100  # adjust as needed
    y_max = math.ceil((data.loc[data['Scenario'].isin([scenario]) & data['End-use'].isin([use])][kpi_label].max()+1)/100) * 100  # adjust as needed
    # Get alt CAC values
    alt_data = alts.loc[alts['Scenario'].isin([scenario])]
    # Create plot
    fig, ax = plt.subplots()
    for c in data['Conversion'].unique():
        # Determine conversion type
        conv_tech = c.split('_')[0]
        if conv_tech == 'smr' and c.split('_')[1] == 'el':
            conv_tech = 'e-smr'
        conv_op = c.split('_')[-1]
        if conv_op == 'flex': # Do not plot flexible systems (for now)
            continue
        # Extract data from dataframes
        # if c.split('_')[1] == 'el': HOW TO SPLIT SMR AND E-SMR???
        conv_data = data.loc[data['Scenario'].isin([scenario]) & data['End-use'].isin([use]) & data['Conversion'].isin([c])]
        bg_price = list(conv_data['Biogas price'])
        bg_price = [int(re.findall(r'\d+', s)[-1]) for s in bg_price if re.findall(r'\d+', s)]
        kpi_value = list(conv_data[f'{kpi_label}'])
        # Plot line
        ax.plot(bg_price, kpi_value, color=tech_colors[conv_tech], label=conv_tech)
        
    if alt_data['EL'].iloc[0] != None:
        plt.axhline(alt_data['EL'].iloc[0], color='gold', label='el')
    plt.axhline(alt_data['e-H2'].iloc[0], color='mediumpurple', label='e-H2')
    plt.axhline(alt_data['e-CH4'].iloc[0], color='orange', label='e-CH4')
    ax.set_ylabel(f'{kpi_label}')
    ax.set_xlabel('Biogas price [€/MWh]')
    ax.set_xlim(min(bg_price),max(bg_price))
    ax.set_ylim(y_min,y_max)
    plt.legend()
    plt.grid(True)
    plt.tight_layout()
    plt.show()
    
    
def bg_sensitivity_lcoe(data, scenario, use, alts, split):
    """
    Generates line chart(s) showing LCOE variation depending on biogas price for a given scenario and end-use.
    """
    # Find KPI
    kpi_label = data.columns[-1]
    # Set colors
    tech_colors = {
        'upgr': 'seagreen',
        'meth': 'springgreen',
        'smr': 'teal',
        'e-smr': 'lightseagreen',
        'mp': 'aquamarine'
        }
    if split == 'yes' or split == 'Yes':
        # Separate CH4 and H2 data
        ch4_conv = [c for c in data['Conversion'].unique() if any(x in c for x in ['meth', 'upgr'])]
        h2_conv = [c for c in data['Conversion'].unique() if any(x in c for x in ['smr', 'mp'])]

        # Find y axis limits
        # data.loc[data['Scenario'].isin([scenario]) & data['End-use'].isin([use])][kpi_label]
        y_min = math.floor((data.loc[data['Scenario'].isin([scenario]) & data['End-use'].isin([use])][kpi_label].min()+1)/100) * 100  # adjust as needed
        y_max = math.ceil((data.loc[data['Scenario'].isin([scenario]) & data['End-use'].isin([use])][kpi_label].max()+1)/100) * 100  # adjust as needed
        # Get alt CAC values
        alt_data = alts.loc[alts['Scenario'].isin([scenario])]
        # Create plot
        fig, (ax1, ax2) = plt.subplots(1,2, sharey=True)
        axes = {'Methane': ax1, 'Hydrogen': ax2}
        for label, ax, tech_data in zip(['Methane', 'Hydrogen'], [ax1, ax2], [ch4_conv, h2_conv]):
            for c in tech_data:
                # Determine conversion type
                conv_tech = c.split('_')[0]
                if conv_tech == 'smr' and c.split('_')[1] == 'el':
                    conv_tech = 'e-smr'
                conv_op = c.split('_')[-1]
                if conv_op == 'flex' or conv_op == 'h2flex': # Do not plot flexible systems (for now)
                    continue
                # Extract data from dataframes
                conv_data = data.loc[data['Scenario'].isin([scenario]) & data['End-use'].isin([use]) & data['Conversion'].isin([c])]
                bg_price = list(conv_data['Biogas price'])
                bg_price = [int(re.findall(r'\d+', s)[-1]) for s in bg_price if re.findall(r'\d+', s)]
                kpi_value = list(conv_data[f'{kpi_label}'])
                # Plot line
                ax.plot(bg_price, kpi_value, color=tech_colors[conv_tech], label=conv_tech)
            
            # if alt_data['EL'].iloc[0] != None:
            #     plt.axhline(alt_data['EL'].iloc[0], color='gold', label='el')
            if label == 'Hydrogen':
                ax.axhline(alt_data['e-H2'].iloc[0], color='mediumpurple', label='e-H2')
            elif label == 'Methane':
                ax.axhline(alt_data['e-CH4'].iloc[0], color='orange', label='e-CH4')
            ax.set_ylabel(f'{kpi_label}')
            ax.set_xlabel('Biogas price [€/MWh]')
            ax.set_xlim(min(bg_price),max(bg_price))
            ax.set_ylim(y_min,y_max)
            ax.legend()
            ax.grid(True)
        plt.tight_layout()
        plt.show()
        
    else:
        # Find y axis limits
        # data.loc[data['Scenario'].isin([scenario]) & data['End-use'].isin([use])][kpi_label]
        y_min = math.floor((data.loc[data['Scenario'].isin([scenario]) & data['End-use'].isin([use])][kpi_label].min()+1)/100) * 100  # adjust as needed
        y_max = math.ceil((data.loc[data['Scenario'].isin([scenario]) & data['End-use'].isin([use])][kpi_label].max()+1)/100) * 100  # adjust as needed
        # Get alt CAC values
        alt_data = alts.loc[alts['Scenario'].isin([scenario])]
        # Create plot
        fig, ax = plt.subplots()
        for c in data['Conversion'].unique():
            # Determine conversion type
            conv_tech = c.split('_')[0]
            if conv_tech == 'smr' and c.split('_')[1] == 'el':
                conv_tech = 'e-smr'
            conv_op = c.split('_')[-1]
            if conv_op == 'flex': # Do not plot flexible systems (for now)
                continue
            # Extract data from dataframes
            # if c.split('_')[1] == 'el': HOW TO SPLIT SMR AND E-SMR???
            conv_data = data.loc[data['Scenario'].isin([scenario]) & data['End-use'].isin([use]) & data['Conversion'].isin([c])]
            bg_price = list(conv_data['Biogas price'])
            bg_price = [int(re.findall(r'\d+', s)[-1]) for s in bg_price if re.findall(r'\d+', s)]
            kpi_value = list(conv_data[f'{kpi_label}'])
            # Plot line
            ax.plot(bg_price, kpi_value, color=tech_colors[conv_tech], label=conv_tech)
            
        # if alt_data['EL'].iloc[0] != None:
        #     plt.axhline(alt_data['EL'].iloc[0], color='gold', label='el')
        plt.axhline(alt_data['e-H2'].iloc[0], color='mediumpurple', label='e-H2')
        plt.axhline(alt_data['e-CH4'].iloc[0], color='orange', label='e-CH4')
        ax.set_ylabel(f'{kpi_label}')
        ax.set_xlabel('Biogas price [€/MWh]')
        ax.set_xlim(min(bg_price),max(bg_price))
        ax.set_ylim(y_min,y_max)
        plt.legend()
        plt.grid(True)
        plt.tight_layout()
        plt.show()
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    