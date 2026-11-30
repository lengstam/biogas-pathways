# -*- coding: utf-8 -*-
"""
Created on Thu Jun 19 09:52:56 2025

@author: enls0001
"""

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import math
import matplotlib.lines as mlines
from matplotlib.patches import Patch
from scipy.spatial import ConvexHull
from matplotlib.patches import Polygon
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
    # multi_handle = plt.Rectangle(
    # (0,0),1,1,
    # facecolor='white',
    # edgecolor='black',
    # hatch='///',
    # label='Multiple optimal'
    # )
    # handles.append(multi_handle)
    
    # Add a common legend above all subplots
    fig.legend(
        handles=handles,
        loc='upper center',
        ncol=len(unique_convs),
        title="Preferred technology",
        fontsize=9,
        frameon=False,
        )    

    fig.supxlabel("Electricity price [€/MWh]", fontsize=10, y=0)
    fig.supylabel("Carbon value [€/tCO₂eq]", fontsize=10)
    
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
    ax.set_title(f"{use}", fontsize=10)
    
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


def ep_cv_breakeven_grid_tot_pareto(scenario_data, cost_data, ems_data, uses, kpi_label):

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
        ep_cv_breakeven_grid_ax_pareto_lcca(ax, scenario_data, cost_data, ems_data, use, kpi_label)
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
    multi_handle = plt.Rectangle(
    (0,0),1,1,
    facecolor='white',
    edgecolor='black',
    hatch='///',
    label='Multiple optimal'
    )
    handles.append(multi_handle)
    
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


def ep_cv_breakeven_grid_ax_pareto(ax, scenario_data, cost_data, ems_data, use, kpi_label):

    ep, cv, _, _ = kpis.prep_ep_cv_data(scenario_data, use)

    ep_vals = sorted(set(ep))
    cv_vals = sorted(set(cv))

    # Cell size
    dx = ep_vals[1] - ep_vals[0] if len(ep_vals) > 1 else 1
    dy = cv_vals[1] - cv_vals[0] if len(cv_vals) > 1 else 1

    # Colors
    manual_colors = {
        'upgr': 'seagreen', 'meth': 'springgreen',
        'smr': 'teal', 'e-smr': 'lightseagreen', 'mp': 'aquamarine'
    }

    # Define Pareto function
    def pareto_optimal(costs, emissions):
        n = len(costs)
        is_pareto = np.ones(n, dtype=bool)
        for i in range(n):
            for j in range(n):
                if (costs[j] <= costs[i] and emissions[j] >= emissions[i]) and \
                   (costs[j] < costs[i] or emissions[j] > emissions[i]):
                    is_pareto[i] = False
                    break
        return is_pareto

    EP, CV = np.meshgrid(ep_vals, cv_vals)
    Z_lcca_min = np.full_like(EP, np.nan, dtype=float) # For line where LCCA becomes negative
    Z_pareto_count = np.zeros_like(EP, dtype=int)    

    # Loop over grid 
    for i, cvv in enumerate(cv_vals):
        for j, epp in enumerate(ep_vals):

            # Extract all pathways for this (ep, cv, use)
            key = f"EP: {epp}, CV: {cvv}"
            cost_pw = cost_data[key]
            em_pw = ems_data[key]
            lcca_pw = scenario_data[key]

            costs = []
            emissions = []
            lccas = []
            pathways = []

            for pw in cost_pw:

                # Filter by end-use
                if pw.split("__")[2] != use:
                    continue

                cost = cost_pw[pw]
                emission = em_pw.get(pw, None)
                lcca = lcca_pw.get(pw, None)

                if emission is None:
                    continue

                # Only consider valid (abatement)
                if emission > 0:
                    costs.append(cost)
                    emissions.append(emission)
                    lccas.append(lcca)
                    pathways.append(pw)

            x = epp
            y = cvv

            # --- No valid pathway ---
            if len(costs) == 0:
                ax.add_patch(plt.Rectangle(
                    (x, y), dx, dy,
                    facecolor='lightgrey',
                    hatch='//',
                    edgecolor='black',
                    linewidth=0.2
                ))
                continue

            costs = np.array(costs)
            emissions = np.array(emissions)
            lccas = np.array(lccas)

            pareto_mask = pareto_optimal(costs, emissions)
            
            Z_lcca_min[i, j] = np.min(lccas)
            Z_pareto_count[i, j] = np.sum(pareto_mask)

            pareto_pws = [pathways[k] for k in range(len(pathways)) if pareto_mask[k]]

            # Extract conversion techs
            pareto_convs = sorted(list(set([
                ("e-smr" if pw.split("__")[0].split("_")[0] == "smr" and pw.split("__")[0].split("_")[1] == "el"
                    else "smr" if pw.split("__")[0].split("_")[0] == "smr"
                    else pw.split("__")[0].split("_")[0]
                )
                for pw in pareto_pws
            ])))
            
            plt.rcParams['hatch.linewidth'] = 2
            
            # Single optimal 
            if len(pareto_convs) == 1:
                color = manual_colors.get(pareto_convs[0], 'gray')

                ax.add_patch(plt.Rectangle(
                    (x, y), dx, dy,
                    facecolor=color,
                    edgecolor=None,
                    linewidth=0.2
                ))

            # Double optimal
            elif len(pareto_convs) == 2 and np.min(lccas):
                # Base rectangle
                ax.add_patch(plt.Rectangle(
                    (x, y), dx, dy,
                    facecolor=manual_colors.get(pareto_convs[0], 'gray'),
                    edgecolor=None,
                    linewidth=0.5
                ))

                # Hatch overlay
                ax.add_patch(plt.Rectangle(
                    (x, y), dx, dy,
                    facecolor='none',
                    edgecolor=manual_colors.get(pareto_convs[1], 'gray'),
                    hatch='///',   # diagonal stripes
                    linewidth=0
                ))
                
            # Triple optimal
            elif len(pareto_convs) == 3:
                # Base rectangle
                ax.add_patch(plt.Rectangle(
                    (x, y), dx, dy,
                    facecolor=manual_colors.get(pareto_convs[0], 'gray'),
                    edgecolor=None,
                    linewidth=0.5
                ))

                # Hatch overlay
                ax.add_patch(plt.Rectangle(
                    (x, y), dx, dy,
                    facecolor='none',
                    edgecolor=manual_colors.get(pareto_convs[1], 'gray'),
                    hatch='///',   # diagonal stripes
                    linewidth=0
                ))
                # Second hatch overlay
                ax.add_patch(plt.Rectangle(
                    (x, y), dx, dy,
                    facecolor='none',
                    edgecolor=manual_colors.get(pareto_convs[2], 'gray'),
                    hatch='\\\\\\',   # opposite diagonal
                    linewidth=0
                ))
            
            elif len(pareto_convs) > 3:
                ax.add_patch(plt.Rectangle(
                    (x, y), dx, dy,
                    facecolor='gray',
                    edgecolor=None,
                    hatch=None
                ))  
                
            # Plot minimum LCCA above
            
    # Contour lines
    ax.contour(EP, CV, Z_lcca_min, levels=[0], colors='black', linewidths=2) # LCCA = 0
    ax.contour(EP, CV, (Z_pareto_count > 1).astype(int), levels=[0.5], colors='black', linestyles='dashed', linewidths=1.5) # More than one optimum
    ax.contourf(EP, CV, Z_lcca_min <= 0, levels=[0.5, 1], colors=['lightgrey'], alpha=0.3)

    # Axis formatting (same as before)
    ax.set_xlim(min(ep_vals), max(ep_vals) + dx)
    ax.set_ylim(min(cv_vals), max(cv_vals) + dy)

    ax.set_title(f"End-use: {use}")
    ax.set_xticks([0, 100, 200])
    
    
def ep_cv_breakeven_grid_ax_pareto_lcca(ax, scenario_data, cost_data, ems_data, use, kpi_label):

    ep, cv, _, _ = kpis.prep_ep_cv_data(scenario_data, use)

    ep_vals = sorted(set(ep))
    cv_vals = sorted(set(cv))

    # Cell size
    dx = ep_vals[1] - ep_vals[0] if len(ep_vals) > 1 else 1
    dy = cv_vals[1] - cv_vals[0] if len(cv_vals) > 1 else 1

    # Colors
    manual_colors = {
        'upgr': 'seagreen', 'meth': 'springgreen',
        'smr': 'teal', 'e-smr': 'lightseagreen', 'mp': 'aquamarine'
    }
    # conv_order = ['upgr', 'meth', 'smr', 'e-smr', 'mp']
    
    # Define Pareto function
    def pareto_optimal(costs, emissions):
        n = len(costs)
        is_pareto = np.ones(n, dtype=bool)
        for i in range(n):
            for j in range(n):
                if (costs[j] <= costs[i] and emissions[j] >= emissions[i]) and \
                   (costs[j] < costs[i] or emissions[j] > emissions[i]):
                    is_pareto[i] = False
                    break
        return is_pareto

    EP, CV = np.meshgrid(ep_vals, cv_vals)
    Z_lcca_min = np.full_like(EP, np.nan, dtype=float) # For line where LCCA becomes negative
    Z_pareto_count = np.zeros_like(EP, dtype=int)    

    # Loop over grid 
    for i, cvv in enumerate(cv_vals):
        for j, epp in enumerate(ep_vals):

            # Extract all pathways for this (ep, cv, use)
            key = f"EP: {epp}, CV: {cvv}"
            cost_pw = cost_data[key]
            em_pw = ems_data[key]
            lcca_pw = scenario_data[key]

            costs = []
            emissions = []
            lccas = []
            pathways = []

            for pw in cost_pw:

                # Filter by end-use
                if pw.split("__")[2] != use:
                    continue

                cost = cost_pw[pw]
                emission = em_pw.get(pw, None)
                lcca = lcca_pw.get(pw, None)

                if emission is None:
                    continue

                # Only consider valid (abatement)
                if emission > 0:
                    costs.append(cost)
                    emissions.append(emission)
                    lccas.append(lcca)
                    pathways.append(pw)

            x = epp
            y = cvv

            # --- No valid pathway ---
            if len(costs) == 0:
                ax.add_patch(plt.Rectangle(
                    (x, y), dx, dy,
                    facecolor='lightgrey',
                    hatch='//',
                    edgecolor='black',
                    linewidth=0.2
                ))
                continue

            costs = np.array(costs)
            emissions = np.array(emissions)
            lccas = np.array(lccas)

            pareto_mask = pareto_optimal(costs, emissions)
            
            Z_lcca_min[i, j] = np.min(lccas)
            Z_pareto_count[i, j] = np.sum(pareto_mask)

            pareto_pws = [pathways[k] for k in range(len(pathways)) if pareto_mask[k]]

            # Extract conversion techs
            pareto_convs = sorted(list(set([
                ("e-smr" if pw.split("__")[0].split("_")[0] == "smr" and pw.split("__")[0].split("_")[1] == "el"
                    else "smr" if pw.split("__")[0].split("_")[0] == "smr"
                    else pw.split("__")[0].split("_")[0]
                )
                for pw in pareto_pws
            ])))
            # pareto_convs = list(set([
            #     ("e-smr" if pw.split("__")[0].split("_")[0] == "smr" and pw.split("__")[0].split("_")[1] == "el"
            #         else "smr" if pw.split("__")[0].split("_")[0] == "smr"
            #         else pw.split("__")[0].split("_")[0]
            #     )
            #     for pw in pareto_pws
            # ]))
            # pareto_convs = [c for c in conv_order if c in pareto_convs]
            
            plt.rcParams['hatch.linewidth'] = 2
            
            lcca_min = np.min(lccas)

            # -------------------------------
            # CASE 1: LCCA > 0 → solid color
            # -------------------------------
            if lcca_min > 0:
                best_idx = np.argmin(lccas)
                best_pw = pathways[best_idx]

                # Extract conversion tech
                best_conv = (
                    "e-smr" if best_pw.split("__")[0].split("_")[0] == "smr" and best_pw.split("__")[0].split("_")[1] == "el"
                    else "smr" if best_pw.split("__")[0].split("_")[0] == "smr"
                    else best_pw.split("__")[0].split("_")[0]
                )

                color = manual_colors.get(best_conv, 'gray')
                
                ax.add_patch(plt.Rectangle(
                    (x, y), dx, dy,
                    facecolor=color,
                    edgecolor=None,
                    linewidth=0.2
                ))

            # ----------------------------------------
            # CASE 2: LCCA ≤ 0 → Pareto (striped logic)
            # ----------------------------------------
            else:
                pareto_pws = [pathways[k] for k in range(len(pathways)) if pareto_mask[k]]

                pareto_convs = sorted(list(set([
                    ("e-smr" if pw.split("__")[0].split("_")[0] == "smr" and pw.split("__")[0].split("_")[1] == "el"
                     else "smr" if pw.split("__")[0].split("_")[0] == "smr"
                     else pw.split("__")[0].split("_")[0]
                    )
                    for pw in pareto_pws
                ])))

                plt.rcParams['hatch.linewidth'] = 2

                # --- Same plotting logic as before ---
                if len(pareto_convs) == 1:
                    color = manual_colors.get(pareto_convs[0], 'gray')

                    ax.add_patch(plt.Rectangle(
                        (x, y), dx, dy,
                        facecolor=color,
                        edgecolor=None,
                        linewidth=0.2
                    ))

                elif len(pareto_convs) == 2:
                    ax.add_patch(plt.Rectangle(
                        (x, y), dx, dy,
                        facecolor=manual_colors.get(pareto_convs[0], 'gray'),
                        edgecolor=None,
                        linewidth=0.5
                    ))

                    ax.add_patch(plt.Rectangle(
                        (x, y), dx, dy,
                        facecolor='none',
                        edgecolor=manual_colors.get(pareto_convs[1], 'gray'),
                        hatch='///',
                        linewidth=0
                    ))

                elif len(pareto_convs) == 3:
                    ax.add_patch(plt.Rectangle(
                        (x, y), dx, dy,
                        facecolor=manual_colors.get(pareto_convs[0], 'gray'),
                        edgecolor=None,
                        linewidth=0.5
                    ))

                    ax.add_patch(plt.Rectangle(
                        (x, y), dx, dy,
                        facecolor='none',
                        edgecolor=manual_colors.get(pareto_convs[1], 'gray'),
                        hatch='///',
                        linewidth=0
                    ))

                    ax.add_patch(plt.Rectangle(
                        (x, y), dx, dy,
                        facecolor='none',
                        edgecolor=manual_colors.get(pareto_convs[2], 'gray'),
                        hatch='\\\\',   # ← use this instead of \\\
                        linewidth=0
                        ))
                        
                elif len(pareto_convs) == 4:
                    ax.add_patch(plt.Rectangle(
                        (x, y), dx, dy,
                        facecolor=manual_colors.get(pareto_convs[0], 'gray'),
                        edgecolor=None,
                        linewidth=0.5
                    ))

                    ax.add_patch(plt.Rectangle(
                        (x, y), dx, dy,
                        facecolor='none',
                        edgecolor=manual_colors.get(pareto_convs[1], 'gray'),
                        hatch='///',
                        linewidth=0
                    ))

                    ax.add_patch(plt.Rectangle(
                        (x, y), dx, dy,
                        facecolor='none',
                        edgecolor=manual_colors.get(pareto_convs[2], 'gray'),
                        hatch='\\\\',   # ← use this instead of \\\
                        linewidth=0
                        ))
                        
                    ax.add_patch(plt.Rectangle(
                        (x, y), dx, dy,
                        facecolor='none',
                        edgecolor=manual_colors.get(pareto_convs[2], 'gray'),
                        hatch='.',   # ← use this instead of \\\
                        linewidth=0
                        ))

                else:
                    ax.add_patch(plt.Rectangle(
                        (x, y), dx, dy,
                        facecolor='gray'
                    ))
            
    # Contour lines
    ax.contour(EP, CV, Z_lcca_min, levels=[0], colors='black', linewidths=2) # LCCA = 0
    ax.contour(EP, CV, (Z_pareto_count > 1).astype(int), levels=[0.5], colors='black', linestyles='dashed', linewidths=1.5) # More than one optimum
    ax.contourf(EP, CV, Z_lcca_min <= 0, levels=[0.5, 1], colors=['lightgrey'], alpha=0.3)

    # Axis formatting (same as before)
    ax.set_xlim(min(ep_vals), max(ep_vals) + dx)
    ax.set_ylim(min(cv_vals), max(cv_vals) + dy)

    ax.set_title(f"End-use: {use}")
    ax.set_xticks([0, 100, 200])

    
def bg_sensitivity_npc(data, scenario, use, bg_factor):
    """
    Generates a line chart showing KPI variation depending on biogas price for a given scenario and end-use.
    """
    # Find KPI
    kpi_label = data.columns[-2]
    # Set colors
    tech_colors = {
        'upgr': 'darkorange',
        'meth': 'sandybrown',
        'smr': 'teal',
        'e-smr': 'lightseagreen',
        'mp': 'aquamarine'
        }
    # Find y axis limits
    # data.loc[data['Scenario'].isin([scenario]) & data['End-use'].isin([use])][kpi_label]
    y_min = math.floor((data.loc[data['Scenario'].isin([scenario]) & data['End-use'].isin([use])][kpi_label].min()+1) * bg_factor/100) * 100  # adjust as needed
    y_max = math.ceil((data.loc[data['Scenario'].isin([scenario]) & data['End-use'].isin([use])][kpi_label].max()+1) * bg_factor/100) * 100  # adjust as needed
    # Get alt CAC values
    # alt_data = alts.loc[alts['Scenario'].isin([scenario])]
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
        kpi_value = list(conv_data[f'{kpi_label}'] * bg_factor) 
        # Plot line
        ax.plot(bg_price, kpi_value, color=tech_colors[conv_tech], label=conv_tech)
        
    # if alt_data['EL'].iloc[0] != None:
        # plt.axhline(alt_data['EL'].iloc[0], color='gold', label='el')
    # plt.axhline(alt_data['e-H2'].iloc[0], color='mediumpurple', label='e-H2')
    # plt.axhline(alt_data['e-CH4'].iloc[0], color='orange', label='e-CH4')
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


def ems_sensitivity_avoided(data, scenario, use, alts, split):
    """
    Generates line chart(s) showing Avoided CO2 variation depending on electricity emissions for a given scenario and end-use.
    """
    # Find KPI
    kpi_label = data.columns[-1]
    # Set colors
    tech_colors = {
        'upgr': 'orange',
        'meth': 'navajowhite',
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
        y_min = math.floor((data.loc[data['Scenario'].isin([scenario]) & data['End-use'].isin([use])][kpi_label].min())/1e5) * 1e5  # adjust as needed
        y_max = math.ceil((data.loc[data['Scenario'].isin([scenario]) & data['End-use'].isin([use])][kpi_label].max())/1e5) * 1e5 # adjust as needed
        # Get alt ems values
        # alt_data = alts.loc[alts['Scenario'].isin([scenario])]
        # Create plot
        fig, (ax1, ax2) = plt.subplots(1,2, sharey=True)
        axes = {'Methane': ax1, 'Hydrogen': ax2}
        for label, ax, tech_data in zip(['Methane', 'Hydrogen'], [ax1, ax2], [ch4_conv, h2_conv]):
            # x = 0 # counter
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
                el_ems = list(conv_data['Electricity emissions'])
                el_ems = [int(re.findall(r'\d+', s)[-1]) for s in el_ems if re.findall(r'\d+', s)]
                kpi_value = list(conv_data[f'{kpi_label}'])
                # Plot line
                ax.plot(el_ems, kpi_value, color=tech_colors[conv_tech], label=conv_tech)
                # Alternatives
                # if x == 0:
                #     # Extract data from dataframes
                #     conv_data = alt_data.loc[alt_data['Scenario'].isin([scenario]) & alt_data['End-use'].isin([use]) & alt_data['Conversion'].isin([c])]
                #     el_ems = list(conv_data['Electricity emissions'])
                #     el_ems = [int(re.findall(r'\d+', s)[-1]) for s in el_ems if re.findall(r'\d+', s)]
                #     kpi_value_elz = list(conv_data[f'Elz {kpi_label}'])
                #     kpi_value_meth = list(conv_data[f'Meth {kpi_label}'])
                #     # Plot line
                #     ax.plot(el_ems, kpi_value_elz, color='mediumpurple', label='e-H2')
                #     ax.plot(el_ems, kpi_value_meth, color='orange', label='e-CH4')
                # x += 1
            
            # if alt_data['EL'].iloc[0] != None:
            #     plt.axhline(alt_data['EL'].iloc[0], color='gold', label='el')
            # if label == 'Hydrogen':
            #     ax.axhline(alt_data['e-H2'].iloc[0], color='mediumpurple', label='e-H2')
            # elif label == 'Methane':
            #     ax.axhline(alt_data['e-CH4'].iloc[0], color='orange', label='e-CH4')
            ax.set_ylabel(f'{kpi_label} [tCO2eq/MWh]')
            ax.set_xlabel('Electricity emissions [kgCO2eq/MWh]')
            ax.set_xlim(min(el_ems),max(el_ems))
            y_min = -1e5
            y_max = 1e5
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
        # alt_data = alts.loc[alts['Scenario'].isin([scenario])]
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
            el_ems = list(conv_data['Electricity emissions'])
            el_ems = [int(re.findall(r'\d+', s)[-1]) for s in el_ems if re.findall(r'\d+', s)]
            kpi_value = list(conv_data[f'{kpi_label}'])
            # Plot line
            ax.plot(el_ems, kpi_value, color=tech_colors[conv_tech], label=conv_tech)
            
        # if alt_data['EL'].iloc[0] != None:
        #     plt.axhline(alt_data['EL'].iloc[0], color='gold', label='el')
        # plt.axhline(alt_data['e-H2'].iloc[0], color='mediumpurple', label='e-H2')
        # plt.axhline(alt_data['e-CH4'].iloc[0], color='orange', label='e-CH4')
        ax.set_ylabel(f'{kpi_label} [tCO2eq/MWh]')
        ax.set_xlabel('Electricity emissions [kgCO2eq/MWh]')
        # ax.set_xlim(min(el_ems),max(el_ems))
        ax.set_xlim(0,1000)
        y_min = -1e5
        y_max = 1e5
        ax.set_ylim(y_min,y_max)
        plt.legend()
        plt.grid(True)
        plt.tight_layout()
        plt.show()
        
        
def ems_sensitivity_avoided_sub(data, scenario, uses, bg_factor):

    kpi_label = data.columns[-1]
    
    tech_colors = {
        'upgr': 'orange',
        'meth': 'navajowhite',
        'smr': 'teal',
        'e-smr': 'lightseagreen',
        'mp': 'aquamarine'
    }

    # Create subplots (1 row, N columns)
    fig, axes = plt.subplots(1, len(uses), sharey=True, figsize=(5*len(uses), 4))

    # Ensure axes is iterable
    if len(uses) == 1:
        axes = [axes]

    for ax, use in zip(axes, uses):

        # Filter once per subplot
        subset = data.loc[
            (data['Scenario'] == scenario) &
            (data['End-use'] == use)
        ]

        for c in subset['Conversion'].unique():

            # Determine conversion type
            conv_tech = c.split('_')[0]
            if conv_tech == 'smr' and c.split('_')[1] == 'el':
                conv_tech = 'e-smr'

            conv_op = c.split('_')[-1]
            if conv_op in ['flex', 'h2flex']:
                continue

            conv_data = subset[subset['Conversion'] == c]

            # Extract x and y
            el_ems = [
                int(re.findall(r'\d+', s)[-1])
                for s in conv_data['Electricity emissions']
                if re.findall(r'\d+', s)
            ]

            kpi_value = list(-conv_data[kpi_label] * 1000 / bg_factor)

            # Plot
            ax.axhline(y=0, color='darkgray', lw=0.9, zorder=1)
            ax.plot(el_ems, kpi_value, color=tech_colors[conv_tech], label=conv_tech, zorder=5)

        ax.set_title(use)
        ax.set_xlim(0, 1000)
        ax.set_ylim(-1500, 1000)
        ax.grid(True)

    # Common labels
    fig.supxlabel('Electricity emissions [kgCO2eq/MWh el]')
    fig.supylabel(f'{kpi_label} [kgCO2eq/MWh biogas]')

    # Common legend
    handles, labels = axes[0].get_legend_handles_labels()
    fig.legend(handles, labels, loc='upper center', ncol=5)

    # Adjust layout to fit legend
    plt.tight_layout(rect=[0, 0, 1, 0.9])
    plt.show()
    
    
def ep_sensitivity_avoided_sub(data, scenario, uses, bg_factor):

    kpi_label = data.columns[-1]
    
    tech_colors = {
        'upgr': 'orange',
        'meth': 'navajowhite',
        'smr': 'teal',
        'e-smr': 'lightseagreen',
        'mp': 'aquamarine'
    }

    # Create subplots (1 row, N columns)
    fig, axes = plt.subplots(1, len(uses), sharey=True, figsize=(5*len(uses), 4))

    # Ensure axes is iterable
    if len(uses) == 1:
        axes = [axes]

    for ax, use in zip(axes, uses):

        # Filter once per subplot
        subset = data.loc[
            (data['Scenario'] == scenario) &
            (data['End-use'] == use)
        ]

        for c in subset['Conversion'].unique():

            # Determine conversion type
            conv_tech = c.split('_')[0]
            if conv_tech == 'smr' and c.split('_')[1] == 'el':
                conv_tech = 'e-smr'

            conv_op = c.split('_')[-1]
            if conv_op in ['flex', 'h2flex']:
                continue

            conv_data = subset[subset['Conversion'] == c]

            # Extract x and y
            el_price = [
                int(re.findall(r'\d+', s)[-1])
                for s in conv_data['Electricity price']
                if re.findall(r'\d+', s)
            ]

            kpi_value = list(conv_data[kpi_label] * bg_factor)

            # Plot
            ax.axhline(y=0, color='k', lw=0.9, zorder=1)
            ax.plot(el_price, kpi_value, color=tech_colors[conv_tech], label=conv_tech, zorder=5)

        ax.set_title(use)
        ax.set_xlim(0, 200)
        ax.set_ylim(-200, 400)
        ax.grid(True)

    # Common labels
    fig.supxlabel('Electricity price [€/MWh el]')
    fig.supylabel(f'{kpi_label} [€/MWh biogas]')

    # Common legend
    handles, labels = axes[0].get_legend_handles_labels()
    fig.legend(handles, labels, loc='upper center', ncol=5)

    # Adjust layout to fit legend
    plt.tight_layout(rect=[0, 0, 1, 0.9])
    plt.show()
    
    
def cv_sensitivity_avoided_sub(data, scenario, uses, bg_factor):

    kpi_label = data.columns[-1]
    
    tech_colors = {
        'upgr': 'orange',
        'meth': 'navajowhite',
        'smr': 'teal',
        'e-smr': 'lightseagreen',
        'mp': 'aquamarine'
    }

    # Create subplots (1 row, N columns)
    fig, axes = plt.subplots(1, len(uses), sharey=True, figsize=(5*len(uses), 4))

    # Ensure axes is iterable
    if len(uses) == 1:
        axes = [axes]

    for ax, use in zip(axes, uses):

        # Filter once per subplot
        subset = data.loc[
            (data['Scenario'] == scenario) &
            (data['End-use'] == use)
        ]

        for c in subset['Conversion'].unique():

            # Determine conversion type
            conv_tech = c.split('_')[0]
            if conv_tech == 'smr' and c.split('_')[1] == 'el':
                conv_tech = 'e-smr'

            conv_op = c.split('_')[-1]
            if conv_op in ['flex', 'h2flex']:
                continue

            conv_data = subset[subset['Conversion'] == c]

            # Extract x and y
            el_price = [
                int(re.findall(r'\d+', s)[-1])
                for s in conv_data['Carbon value']
                if re.findall(r'\d+', s)
            ]

            kpi_value = list(conv_data[kpi_label] * bg_factor)

            # Plot
            ax.axhline(y=0, color='k', lw=0.9, zorder=1)
            ax.plot(el_price, kpi_value, color=tech_colors[conv_tech], label=conv_tech, zorder=5)

        ax.set_title(use)
        ax.set_xlim(0, 700)
        ax.set_xticks([0,100,200,300,400,500,600,700])
        ax.set_ylim(-600, 200)
        ax.grid(True)

    # Common labels
    fig.supxlabel('Carbon value [€/kgCO2eq]')
    fig.supylabel(f'{kpi_label} [€/MWh biogas]')

    # Common legend
    handles, labels = axes[0].get_legend_handles_labels()
    fig.legend(handles, labels, loc='upper center', ncol=5)

    # Adjust layout to fit legend
    plt.tight_layout(rect=[0, 0, 1, 0.9])
    plt.show()


def pareto_plot_hybrid(cost_data, ems_data, uses, ep_cv_cases, bg_energy_factor, bm_in):

    manual_colors = {
        'upgr': 'darkorange', 'meth': 'sandybrown',
        'smr': 'teal', 'e-smr': 'lightseagreen', 'mp': 'aquamarine'
    }

    def get_conv(pw):
        base = pw.split("__")[0]
        parts = base.split("_")
        if parts[0] == "smr" and len(parts) > 1 and parts[1] == "el":
            return "e-smr"
        elif parts[0] == "smr":
            return "smr"
        else:
            return parts[0]

    def pareto_optimal(costs, emissions):
        n = len(costs)
        is_pareto = np.ones(n, dtype=bool)
        for i in range(n):
            for j in range(n):
                if (costs[j] <= costs[i] and emissions[j] <= emissions[i]) and \
                   (costs[j] < costs[i] or emissions[j] < emissions[i]):
                    is_pareto[i] = False
                    break
        return is_pareto
    
    # Define figure
    n = len(uses)
    m = 1
    
    if n > 4:
        m = 2
        n = int(n / 2)
    fig, axes = plt.subplots(m, n)#, sharex=True, sharey=True)
    axes = np.array(axes).flatten()
    # Ensure axes iterable
    if n == 1:
        axes = [axes]

    ep_cv_styles = {
    ep_cv_cases[0]: {'linestyle': ':', 'alpha': 0.7, 'color': 'lightgreen'},
    ep_cv_cases[1]: {'linestyle': '-.', 'alpha': 0.1, 'color': 'lightcoral'},
    ep_cv_cases[2]: {'linestyle': '--', 'alpha': 0.1, 'color': 'lightblue'},
    ep_cv_cases[3]: {'linestyle': '-', 'alpha': 0.7, 'color': 'khaki'},
    }
    ep_cv_colors = {
    ep_cv_cases[0]: 'lightgreen',
    ep_cv_cases[1]: 'lightcoral',
    ep_cv_cases[2]: 'lightblue',
    ep_cv_cases[3]: 'khaki',
    }
    ep_cv_alpha = {
    ep_cv_cases[0]: 0.4,
    ep_cv_cases[1]: 0.3,
    ep_cv_cases[2]: 0.3,
    ep_cv_cases[3]: 0.4,
    }

    for ax, use in zip(axes, uses):
        min_cost = []
        max_cost = []
        min_ems = []
        max_ems = []
        # Loop over selected EP–CV cases
        for (ep, cv) in ep_cv_cases:
    
            key = f"EP: {ep}, CV: {cv}"
    
            cost_pw = cost_data[key]
            em_pw = ems_data[key]
    
            costs = []
            emissions = []
            colors = []
    
            for pw in cost_pw:
    
                if pw.split("__")[2] != use:
                    continue
    
                em = em_pw.get(pw, None)
                if em is None:
                    continue
    
                costs.append(cost_pw[pw])
                emissions.append(-em)
                colors.append(manual_colors.get(get_conv(pw), 'gray'))
    
            if len(costs) == 0:
                continue
    
            costs = np.array(costs) * bg_energy_factor
            emissions = np.array(emissions) * 1000 / bm_in # * bg_energy_factor * 1000
            
            style = ep_cv_styles.get((ep, cv))#, {'linestyle': ':', 'alpha': 0.3, 'color': 0.5})
            
            # # Create case surfaces
            # points = np.vstack([costs, emissions]).T
            # hull = ConvexHull(points)
            # # Fill area
            # ax.fill(points[hull.vertices,0],
            #         points[hull.vertices,1],
            #         color=ep_cv_colors[(ep, cv)],
            #         alpha=0.2
            #         )
            
            # Example points (5 points per EP-CV case)
            points_case = np.column_stack((costs, emissions))

            # Compute centroid
            centroid = points_case.mean(axis=0)

            # Compute angles of points relative to centroid
            angles = np.arctan2(points_case[:,1] - centroid[1],
                                points_case[:,0] - centroid[0])

            # Sort points by angle (counter-clockwise)
            order = np.argsort(angles)
            points_sorted = points_case[order]

            # Create a closed polygon
            poly = Polygon(points_sorted, closed=True,
                           facecolor=ep_cv_colors[(ep, cv)], alpha=ep_cv_alpha[(ep, cv)])
            ax.add_patch(poly)
            
            # Plot all points (faint)
            ax.scatter(costs, emissions, c=colors, alpha=1, s=30, linewidth=1, edgecolor=style['color'], zorder=3)
    
            # Connect all points of the same EP–CV case with a light line
            # Sort points by cost for a nice line
            # all_order = np.argsort(costs)
            # ax.plot(costs[all_order], emissions[all_order], linestyle=style['linestyle'], color=style['color'], linewidth=1, alpha=style['alpha'])
    
            # Pareto front
            pareto_mask = pareto_optimal(costs, emissions)
    
            costs_p = costs[pareto_mask]
            ems_p = emissions[pareto_mask]
            colors_p = np.array(colors)[pareto_mask]
    
            # Sort for line
            order = np.argsort(costs_p)
            costs_p = costs_p[order]
            ems_p = ems_p[order]
            colors_p = colors_p[order]
            
            # Connect front
            ax.plot(costs_p, ems_p, linestyle='-', color=style['color'], linewidth=1.5,
                    label=f"EP={ep}, CV={cv}", markersize=0, zorder=1)
            
            # Plot Pareto points
            ax.scatter(costs_p, ems_p, c=colors_p, s=30, linewidth=1, edgecolor=style['color'], zorder=5)
            
            # Min and max values
            min_cost.append(min(costs))
            max_cost.append(max(costs))
            min_ems.append(min(emissions))
            max_ems.append(max(emissions))
            
        # Axis limits
        x_min = math.floor(min(min_cost)/5e1)*5e1
        x_max = math.ceil(max(max_cost)/5e1)*5e1
        y_min = math.floor(min(min_ems)/5e-1)*5e-1
        y_max = math.ceil(max(max_ems)/5e-1)*5e-1
        if use == 'hdr':
            x_min = -200
            x_max = 300
            y_min = -900#300#600
            y_max = -300#900#2000
            ax.set_xticks([-200,-100,0,100,200,300])#ax.set_xticks([0,75,150,225,300])#
        elif use == 'nh3_ccs':
            x_min = -50
            x_max = 150
            y_min = -300#250#600
            y_max = -250#300#700
            ax.set_xticks([-50,0,50,100,150])
        elif use == 'meoh_ccs':
            x_min = -50
            x_max = 200
            y_min = -280#230#550
            y_max = -230#280#650
            # ax.set_yticks([550,570,590,610,630,650])
            ax.set_xticks([-50,0,50,100,150,200])
        ax.set_xlim(x_min, x_max)
        ax.set_ylim(y_min, y_max)
        # ax.set_xlim(-100000000,300000000)
        # ax.set_ylim(0,1500000)
        
        # LCCA lines
        # candidate_lcca = np.array(range(-500,500,50))
        # candidate_lcca = np.array([-300,-200,-100,100,200,300])
        
        # # Select only LCCA lines that appear in the subplot
        # visible_lcca = []
        # for lcca in candidate_lcca:
        #     if lcca == 0:
        #         # 0 slope line is horizontal at y=0
        #         if y_min <= 0 <= y_max:
        #             visible_lcca.append(lcca)
        #     else:
        #         # Compute y at x_min and x_max
        #         y_start = x_min / lcca
        #         y_end   = x_max / lcca
        #         # Check if line intersects y-axis range
        #         if (y_min <= y_start <= y_max) or (y_min <= y_end <= y_max) or (y_start < y_min and y_end > y_max) or (y_start > y_max and y_end < y_min):
        #             visible_lcca.append(lcca)
        
        # x_vals = np.linspace(x_min, x_max, 100)

        # for lcca in visible_lcca:
        #     if lcca == 0:
        #         # horizontal line at y=0
        #         if y_min <= 0 <= y_max:
        #             ax.hlines(0, x_min, x_max, linestyle='dashed', color='gray', linewidth=0.8)
        #             # Place label at top of subplot
        #             ax.text(x_max, y_max, f"{lcca}", fontsize=8, verticalalignment='bottom', horizontalalignment='right')
        #         continue
    
        #     # Compute x at y_min and y_max
        #     x_at_ymin = lcca * y_min
        #     x_at_ymax = lcca * y_max
    
            # # The x-range is clipped by axis limits
            # x_line_min = max(min(x_at_ymin, x_at_ymax), x_min)
            # x_line_max = min(max(x_at_ymin, x_at_ymax), x_max)
    
            # x_vals = np.linspace(x_line_min, x_line_max, 100)
            # y_vals = x_vals / lcca
    
            # ax.plot(x_vals, y_vals, linestyle='dashed', color='gray', linewidth=0.8)
            # # Force label at the **top of the plot**
            # x_label = lcca * y_max
            # x_label = np.clip(x_label, x_min, x_max)  # ensure it stays inside x-limits
            # ax.text(x_label, y_max, f"{lcca}", fontsize=8, verticalalignment='bottom', horizontalalignment='center')
        # ---------------------------
        # Iso-LCCA lines
        # ---------------------------
        # lcca_vals = [-200, -100, -50, 0, 50, 100, 200]
    
        # x = np.linspace(ax.get_xlim()[0], ax.get_xlim()[1], 100)
    
        # for lcca in lcca_vals:
        #     y = x / lcca if lcca != 0 else np.zeros_like(x)
    
        #     ax.plot(x, y, linestyle='dashed', linewidth=0.8, color='gray')
    
        #     # Label (optional)
        #     if lcca != 0:
        #         ax.text(x[-1], y[-1], f"{lcca}", fontsize=8)
    
        # Axis labels
        ax.set_xlabel("Total cost difference [€/MWh]")
        ax.set_ylabel("Total GHG emission reduction [kgCO₂eq/MWh]")
        ax.grid(True)
        ax.set_title(use)
    plt.show()
    

def npc_breakdown(data, uses):
    """
    """
    def get_conv(pw): # function for extracting pw
        base = pw.split("__")[0]
        parts = base.split("_")
        if parts[0] == "smr" and len(parts) > 1 and parts[1] == "el":
            return "e-smr"
        elif parts[0] == "smr":
            return "smr"
        else:
            return parts[0]
    
    # Define figure
    n = len(uses)
    m = 1
    
    if n > 4:
        m = 2
        n = int(n / 2)
    fig, axes = plt.subplots(m, n)#, sharex=True, sharey=True)
    axes = np.array(axes).flatten()
    # Ensure axes iterable
    if n == 1:
        axes = [axes]
    plt.grid(True,zorder=1, axis='y')
    
    pos_colors = ['seagreen','mediumseagreen','springgreen','gold','darkgray','lightgray','teal']#,'lightseagreen','mediumturquoise']
    pos_hatch = ['','','','','','','']
    pos_edge = ['seagreen','mediumseagreen','springgreen','gold','darkgray','lightgray','teal']
    neg_colors = ['darkgray','lightgray']#, 'lightgray','k']
    neg_hatch = ['//','//']#,'','']
    neg_edge = ['gray','gray']#, 'lightgray','k']
    
    width = 0.5
    x_labels = []
    x_positions = []
    min_lim = 0
    max_lim = 0
    z = 0 # ax counter
    for ax, use in zip(axes, uses):
        y = 0 # PW counter
        for pw in data.pathways:
            if pw.split("__")[2] != use: # Only keep pathways with the chosen utilisation sector
                continue
            x_labels.append(get_conv(pw))
            
            # Create PW and REF groups
            group_spacing = 0.6   # distance between pathway groups
            # bar_offset = 0.4      # distance between pathway and reference bar
            width = 0.3
            x_base = y * group_spacing
            # x_pw = x_base - bar_offset
            # x_ref = x_base + bar_offset
            
            x_positions.append(x_base)
            
            npc_data = {
                'Biogas': (data.pathways[pw]['Conversion'].prod_npc_bg) * data.pathways[pw]['Conversion'].bg_energy_factor,
                'Conversion technology': (data.pathways[pw]['Conversion'].prod_npc_tech) * data.pathways[pw]['Conversion'].bg_energy_factor,
                'Distribution': (data.pathways[pw]['Distribution'].dist_npc - data.pathways[pw]['Distribution'].dist_npc_el) * data.pathways[pw]['Conversion'].bg_energy_factor,
                'Electricity': (data.pathways[pw]['Conversion'].prod_npc_el + data.pathways[pw]['Distribution'].dist_npc_el + data.pathways[pw]['End-use'].pw_tot_el_cost) * data.pathways[pw]['Conversion'].bg_energy_factor,
                'CDR cost': (data.pathways[pw]['Conversion'].prod_npc_cdr + data.pathways[pw]['End-use'].pw_tot_cdr_cost) * data.pathways[pw]['Conversion'].bg_energy_factor,
                'CO2 cost': (data.pathways[pw]['End-use'].pw_tot_co2_cost) * data.pathways[pw]['Conversion'].bg_energy_factor, #   
                'End-use technology': (data.pathways[pw]['End-use'].pw_use_capex) * data.pathways[pw]['Conversion'].bg_energy_factor,
                }
            ref_data = data.pathways[pw]['End-use'].ref_npc * data.pathways[pw]['Conversion'].bg_energy_factor
            bottom_pos = np.zeros(1)
            
            i = 0 # counter
            for boolean, npc_dat in npc_data.items():
                p = ax.bar(x_base, npc_dat, width, label=boolean if x_base == 0 else None, bottom=bottom_pos, color=pos_colors[i], hatch=pos_hatch[i], edgecolor=pos_edge[i], zorder=2)
                bottom_pos += npc_dat
                i += 1
            if sum(npc_data.values()) > max_lim:
                max_lim = math.ceil(sum(npc_data.values())/100) * 100
                
            negative_data = {
                # 'By-products': (data.pathways[pw]['Conversion'].prod_npc_bp) * data.pathways[pw]['Conversion'].bg_energy_factor,
                # 'Carbon balance': (data.pathways[pw]['Conversion'].prod_npc_co2 + data.pathways[pw]['End-use'].pw_tot_co2_cost - data.pathways[pw]['End-use'].pw_tot_co2_income) * data.pathways[pw]['Conversion'].bg_energy_factor, #   
                'CDR credits': (data.pathways[pw]['Conversion'].prod_npc_co2 - data.pathways[pw]['End-use'].pw_tot_co2_income) * data.pathways[pw]['Conversion'].bg_energy_factor, #   
                # 'Carbon balance (inc)': (-data.pathways[pw]['End-use'].pw_tot_co2_income) * data.pathways[pw]['Conversion'].bg_energy_factor, #
                'Avoided fossil': -data.pathways[pw]['NPC ref'] * data.pathways[pw]['Conversion'].bg_energy_factor,
                }
            
            i = 0 # counter
            bottom_neg = np.zeros(1)
            for boolean, neg_data in negative_data.items():
                p = ax.bar(x_base, neg_data, width, label=boolean if x_base == 0 else None, bottom=bottom_neg, color=neg_colors[i], hatch=neg_hatch[i], edgecolor=neg_edge[i], zorder=2)
                bottom_neg += neg_data
                i += 1
            if sum(negative_data.values()) < min_lim:
                min_lim = math.floor(sum(negative_data.values())/100) * 100

            # Plot total values as markers
            total_values = np.array([(data.pathways[pw]['NPC total'] - data.pathways[pw]['NPC ref']) * data.pathways[pw]['Conversion'].bg_energy_factor])
            # total_values = np.array([(data.pathways[pw]['NPC total'] + (data.pathways[pw]['Conversion'].prod_npc_co2 + data.pathways[pw]['End-use'].pw_tot_co2_cost - data.pathways[pw]['End-use'].pw_tot_co2_income)) * data.pathways[pw]['Conversion'].bg_energy_factor])
            # ax.plot(x_pw, total_values, ls='', marker='o', color='k', zorder=2)
            ax.plot(x_base, total_values, ls='', marker='o', color='k', zorder=2)
            
            # Plot reference cost
            # ref_data = {
            #     'Low': np.array([data.pathways[pw]['NPC ref'] * data.pathways[pw]['Conversion'].bg_energy_factor]),
            #     'High': np.array([(((data.pathways[pw]['End-use'].pw_ref_npc_breakdown['El']+data.pathways[pw]['End-use'].pw_ref_npc_breakdown['CO2 cost'])*1)) * data.pathways[pw]['Conversion'].bg_energy_factor]),
            #     }
            # ax.plot(x_pw, ref_values, ls='-', marker='d', color='k', zorder=2)
            # ax.bar(x_ref, ref_values_low, width, color='lightgray', edgecolor='black', hatch='//', label='Reference (low)' if y == 0 else None, zorder=2)
            # ax.bar(x_ref, ref_values_high, width, color='white', edgecolor='black', hatch='//', label='Reference (high)' if y == 0 else None, zorder=2)
            # # ax.plot([x_pw, x_ref], [total_values, ref_values], color='black', linewidth=1)
            
            # if sum(ref_values_high) > max_lim:
            #     max_lim = math.ceil(sum(ref_values_high)/50) * 50
                
            # i = 0 # counter
            # bottom_ref = np.zeros(1)
            # for boolean, ref_dat in ref_data.items():
            #     p = ax.bar(x_ref, ref_dat, width, label=boolean if x_pw == 0 else None, bottom=bottom_ref, color=ref_colors[i], hatch=ref_hatch[i], edgecolor=ref_edge[i], zorder=2)
            #     bottom_ref += ref_dat
            #     i += 1
            # if sum(ref_data.values()) > max_lim:
            #     max_lim = math.ceil(sum(ref_data.values())/100) * 100
            
            y += 1
            
            ax.grid(True,zorder=1, axis='y')
            ax.set_xticks(x_positions)
            ax.set_xticklabels(x_labels, rotation=45, ha='center')
            ax.set_ylim(min_lim,max_lim)
            # ax.set_ylim(-100,700)
            if z == 0:
                ax.set_ylabel('C$_{PW}$ per input biogas [€/MWh]')
        z += 1
    plt.legend(loc='upper left')
    plt.tight_layout()
    plt.show()

    
def npc_breakdown_sens(data, uses):
    """
    """
    def get_conv(pw): # function for extracting pw
        base = pw.split("__")[0]
        parts = base.split("_")
        if parts[0] == "smr" and len(parts) > 1 and parts[1] == "el":
            return "e-smr"
        elif parts[0] == "smr":
            return "smr"
        else:
            return parts[0]
    
    # Define figure
    n = len(uses)
    m = 1
    
    if n > 4:
        m = 2
        n = int(n / 2)
    fig, axes = plt.subplots(m, n)#, sharex=True, sharey=True)
    axes = np.array(axes).flatten()
    # Ensure axes iterable
    if n == 1:
        axes = [axes]
    plt.grid(True,zorder=1, axis='y')
    
    pos_colors = ['seagreen','mediumseagreen','springgreen','teal','lightgray','gold','lemonchiffon']#,'lightseagreen','mediumturquoise']
    pos_hatch = ['','','','','','','...']
    pos_edge = ['seagreen','mediumseagreen','springgreen','teal','lightgray','gold','gold']
    neg_colors = ['mediumpurple','gray','darkgray']#, 'lightgray','k']
    neg_hatch = ['','','...']#,'','']
    neg_edge = ['mediumpurple','gray','gray']#, 'lightgray','k']
    ref_colors = ['lightgrey','white']
    ref_hatch = ['///','///']
    ref_edge = ['k','k']
    
    width = 0.5
    x_labels = []
    x_positions = []
    min_lim = 0
    max_lim = 0
    z = 0 # ax counter
    for ax, use in zip(axes, uses):
        y = 0 # PW counter
        for pw in data.pathways:
            if pw.split("__")[2] != use: # Only keep pathways with the chosen utilisation sector
                continue
            x_labels.append(get_conv(pw))
            
            # Create PW and REF groups
            group_spacing = 2.0   # distance between pathway groups
            bar_offset = 0.4      # distance between pathway and reference bar
            width = 0.6
            x_base = y * group_spacing
            x_pw = x_base - bar_offset
            x_ref = x_base + bar_offset
            
            x_positions.append(x_base)
            
            npc_data = {
                'Biogas': (data.pathways[pw]['Conversion'].prod_npc_bg) * data.pathways[pw]['Conversion'].bg_energy_factor,
                'Conversion technology': (data.pathways[pw]['Conversion'].prod_npc_tech) * data.pathways[pw]['Conversion'].bg_energy_factor,
                'Distribution': (data.pathways[pw]['Distribution'].dist_npc - data.pathways[pw]['Distribution'].dist_npc_el) * data.pathways[pw]['Conversion'].bg_energy_factor,
                'End-use technology': (data.pathways[pw]['End-use'].pw_use_capex) * data.pathways[pw]['Conversion'].bg_energy_factor,
                'CDR': (data.pathways[pw]['Conversion'].prod_npc_cdr + data.pathways[pw]['End-use'].pw_tot_cdr_cost) * data.pathways[pw]['Conversion'].bg_energy_factor,
                'Electricity low': (data.pathways[pw]['Conversion'].prod_npc_el + data.pathways[pw]['Distribution'].dist_npc_el + data.pathways[pw]['End-use'].pw_tot_el_cost) * data.pathways[pw]['Conversion'].bg_energy_factor,
                'Electricity high': (data.pathways[pw]['Conversion'].prod_npc_el + data.pathways[pw]['Distribution'].dist_npc_el + data.pathways[pw]['End-use'].pw_tot_el_cost) * data.pathways[pw]['Conversion'].bg_energy_factor,
                }
            ref_data = data.pathways[pw]['End-use'].ref_npc * data.pathways[pw]['Conversion'].bg_energy_factor
            bottom_pos = np.zeros(1)
            
            i = 0 # counter
            for boolean, npc_dat in npc_data.items():
                p = ax.bar(x_pw, npc_dat, width, label=boolean if x_pw == 0 else None, bottom=bottom_pos, color=pos_colors[i], hatch=pos_hatch[i], edgecolor=pos_edge[i], zorder=2)
                bottom_pos += npc_dat
                i += 1
            if sum(npc_data.values()) > max_lim:
                max_lim = math.ceil(sum(npc_data.values())/100) * 100
                
            negative_data = {
                'By-products': (data.pathways[pw]['Conversion'].prod_npc_bp) * data.pathways[pw]['Conversion'].bg_energy_factor,
                'Carbon balance (low)': (data.pathways[pw]['Conversion'].prod_npc_co2 + data.pathways[pw]['End-use'].pw_tot_co2_cost - data.pathways[pw]['End-use'].pw_tot_co2_income) * data.pathways[pw]['Conversion'].bg_energy_factor, #   
                # 'Carbon balance (CDR)': (data.pathways[pw]['Conversion'].prod_npc_co2) * data.pathways[pw]['Conversion'].bg_energy_factor, #   
                # 'Carbon balance (CCU)': (-data.pathways[pw]['End-use'].pw_tot_co2_cost) * data.pathways[pw]['Conversion'].bg_energy_factor, #   
                # 'Carbon balance (inc)': (- data.pathways[pw]['End-use'].pw_tot_co2_income) * data.pathways[pw]['Conversion'].bg_energy_factor, #   
                'Carbon balance (high)': (data.pathways[pw]['Conversion'].prod_npc_co2 + data.pathways[pw]['End-use'].pw_tot_co2_cost - data.pathways[pw]['End-use'].pw_tot_co2_income) * data.pathways[pw]['Conversion'].bg_energy_factor, #   
                }
            
            i = 0 # counter
            bottom_neg = np.zeros(1)
            for boolean, neg_data in negative_data.items():
                p = ax.bar(x_pw, neg_data, width, label=boolean if x_pw == 0 else None, bottom=bottom_neg, color=neg_colors[i], hatch=neg_hatch[i], edgecolor=neg_edge[i], zorder=2)
                bottom_neg += neg_data
                i += 1
            if sum(negative_data.values()) < min_lim:
                min_lim = math.floor(sum(negative_data.values())/100) * 100

            # Plot total values as markers
            # total_values = np.array([data.pathways[pw]['NPC total'] * data.pathways[pw]['Conversion'].bg_energy_factor])
            total_values_min = np.array([(data.pathways[pw]['NPC total'] + (data.pathways[pw]['Conversion'].prod_npc_co2 + data.pathways[pw]['End-use'].pw_tot_co2_cost - data.pathways[pw]['End-use'].pw_tot_co2_income)) * data.pathways[pw]['Conversion'].bg_energy_factor])
            total_values_max = np.array([(data.pathways[pw]['NPC total'] + (data.pathways[pw]['Conversion'].prod_npc_el + data.pathways[pw]['Distribution'].dist_npc_el + data.pathways[pw]['End-use'].pw_tot_el_cost)) * data.pathways[pw]['Conversion'].bg_energy_factor])
            # ax.plot(x_pw, total_values, ls='', marker='o', color='k', zorder=2)
            ax.plot(x_pw, total_values_min, ls='', marker='o', color='k', zorder=2)
            ax.plot(x_pw, total_values_max, ls='', marker='o', color='k', zorder=2)
            ax.plot([x_pw, x_pw], [total_values_min, total_values_max], color='black', linewidth=1)
            
            # Plot reference cost
            ref_data = {
                'Low': np.array([data.pathways[pw]['NPC ref'] * data.pathways[pw]['Conversion'].bg_energy_factor]),
                'High': np.array([(((data.pathways[pw]['End-use'].pw_ref_npc_breakdown['El']+data.pathways[pw]['End-use'].pw_ref_npc_breakdown['CO2 cost'])*1)) * data.pathways[pw]['Conversion'].bg_energy_factor]),
                }
            # ax.plot(x_pw, ref_values, ls='-', marker='d', color='k', zorder=2)
            # ax.bar(x_ref, ref_values_low, width, color='lightgray', edgecolor='black', hatch='//', label='Reference (low)' if y == 0 else None, zorder=2)
            # ax.bar(x_ref, ref_values_high, width, color='white', edgecolor='black', hatch='//', label='Reference (high)' if y == 0 else None, zorder=2)
            # # ax.plot([x_pw, x_ref], [total_values, ref_values], color='black', linewidth=1)
            
            # if sum(ref_values_high) > max_lim:
            #     max_lim = math.ceil(sum(ref_values_high)/50) * 50
                
            i = 0 # counter
            bottom_ref = np.zeros(1)
            for boolean, ref_dat in ref_data.items():
                p = ax.bar(x_ref, ref_dat, width, label=boolean if x_pw == 0 else None, bottom=bottom_ref, color=ref_colors[i], hatch=ref_hatch[i], edgecolor=ref_edge[i], zorder=2)
                bottom_ref += ref_dat
                i += 1
            if sum(ref_data.values()) > max_lim:
                max_lim = math.ceil(sum(ref_data.values())/100) * 100
            
            y += 1
            
            ax.grid(True,zorder=1, axis='y')
            ax.set_xticks(x_positions)
            ax.set_xticklabels(x_labels, rotation=45, ha='center')
            ax.set_ylim(min_lim,max_lim)
            # ax.set_ylim(-100,700)
            if z == 0:
                ax.set_ylabel('C$_{PW}$ per input biogas [€/MWh]')
        z += 1
    plt.legend(loc='upper left')
    plt.tight_layout()
    plt.show()
    
   
def npc_breakdown_comb(data_ref, data_pro, uses):
    """
    """
    def get_conv(pw): # function for extracting pw
        base = pw.split("__")[0]
        parts = base.split("_")
        if parts[0] == "smr" and len(parts) > 1 and parts[1] == "el":
            return "e-smr"
        elif parts[0] == "smr":
            return "smr"
        else:
            return parts[0]
    
    # Define figure
    n = len(uses)
    m = 1
    
    if n > 4:
        m = 2
        n = int(n / 2)
    fig, axes = plt.subplots(m, n)#, sharex=True, sharey=True)
    axes = np.array(axes).flatten()
    # Ensure axes iterable
    if n == 1:
        axes = [axes]
    plt.grid(True,zorder=1, axis='y')
    
    pos_colors = ['seagreen','mediumseagreen','springgreen','gold','darkgray','lightgray','teal']#,'lightseagreen','mediumturquoise']
    pos_colors_pro = ['#6cae89ff','#66cc93ff','#4effa6ff','#ffea75ff','#c5c5c5ff','#e4e4e4ff','#2fb9b9ff']
    pos_hatch = ['','','','','','','']
    pos_edge = ['seagreen','mediumseagreen','springgreen','gold','darkgray','lightgray','teal']
    neg_colors = ['dimgray','0.3']#, 'lightgray','k']
    neg_colors_pro = ['#969696ff','#818181ff']
    neg_hatch = ['','']#,'','']
    neg_edge = ['dimgray','0.3']#, 'lightgray','k']
    
    x_labels = []
    x_positions = []
    
    width = 0.22
    offset = 0.14
    group_spacing = 0.7
    
    plot_data = []
    
    z = 0 # ax counter
    for ax, use in zip(axes, uses):
        y = 0 # PW counter
        min_lim = 0
        max_lim = 0
        for pw in data_ref.pathways:
            if pw.split("__")[2] != use:
                continue
            conv = get_conv(pw)

            # Find corresponding pathway in prospective dataset
            pw_pro = next(
                p for p in data_pro.pathways
                if get_conv(p) == conv and p.split("__")[2] == use
            )

            x_base = y * group_spacing
            x_ref = x_base - offset
            x_pro = x_base + offset
            
            x_positions.append(x_base)
            x_labels.append(conv)
            
            npc_data = {
                'Biogas': (data_ref.pathways[pw]['Conversion'].prod_npc_bg) * data_ref.pathways[pw]['Conversion'].bg_energy_factor,
                'Conversion technology': (data_ref.pathways[pw]['Conversion'].prod_npc_tech) * data_ref.pathways[pw]['Conversion'].bg_energy_factor,
                'Distribution': (data_ref.pathways[pw]['Distribution'].dist_npc - data_ref.pathways[pw]['Distribution'].dist_npc_el) * data_ref.pathways[pw]['Conversion'].bg_energy_factor,
                'Electricity': (data_ref.pathways[pw]['Conversion'].prod_npc_el + data_ref.pathways[pw]['Distribution'].dist_npc_el + data_ref.pathways[pw]['End-use'].pw_tot_el_cost) * data_ref.pathways[pw]['Conversion'].bg_energy_factor,
                'CDR cost': (data_ref.pathways[pw]['Conversion'].prod_npc_cdr + data_ref.pathways[pw]['End-use'].pw_tot_cdr_cost) * data_ref.pathways[pw]['Conversion'].bg_energy_factor,
                'CO2 cost': (data_ref.pathways[pw]['End-use'].pw_tot_co2_cost) * data_ref.pathways[pw]['Conversion'].bg_energy_factor, #   
                'End-use technology': (data_ref.pathways[pw]['End-use'].pw_use_capex) * data_ref.pathways[pw]['Conversion'].bg_energy_factor,
                }
            ref_data = data_ref.pathways[pw]['End-use'].ref_npc * data_ref.pathways[pw]['Conversion'].bg_energy_factor

            bottom_pos = np.zeros(1)
            for i, (label, value) in enumerate(npc_data.items()):
                ax.bar(x_ref,value,width,bottom=bottom_pos,color=pos_colors[i],hatch=pos_hatch[i],edgecolor=pos_edge[i],label=label if x_base == 0 else None,zorder=2)
                bottom_pos += value
                
            neg_data = {
                # 'By-products': (data.pathways[pw]['Conversion'].prod_npc_bp) * data.pathways[pw]['Conversion'].bg_energy_factor,
                # 'Carbon balance': (data.pathways[pw]['Conversion'].prod_npc_co2 + data.pathways[pw]['End-use'].pw_tot_co2_cost - data.pathways[pw]['End-use'].pw_tot_co2_income) * data.pathways[pw]['Conversion'].bg_energy_factor, #   
                'CDR credits': (data_ref.pathways[pw]['Conversion'].prod_npc_co2 - data_ref.pathways[pw]['End-use'].pw_tot_co2_income) * data_ref.pathways[pw]['Conversion'].bg_energy_factor, #   
                # 'Carbon balance (inc)': (-data.pathways[pw]['End-use'].pw_tot_co2_income) * data.pathways[pw]['Conversion'].bg_energy_factor, #
                'Avoided fossil': -data_ref.pathways[pw]['NPC ref'] * data_ref.pathways[pw]['Conversion'].bg_energy_factor,
                }
            
            # i = 0 # counter
            bottom_neg = np.zeros(1)
            for i, (label, value) in enumerate(neg_data.items()):
                ax.bar(x_ref,value,width,bottom=bottom_neg,color=neg_colors[i],hatch=neg_hatch[i],edgecolor=neg_edge[i],zorder=2)
                bottom_neg += value

            # Plot total values as markers
            total_values = np.array([(data_ref.pathways[pw]['NPC total'] - data_ref.pathways[pw]['NPC ref']) * data_ref.pathways[pw]['Conversion'].bg_energy_factor])
            # total_values = np.array([(data.pathways[pw]['NPC total'] + (data.pathways[pw]['Conversion'].prod_npc_co2 + data.pathways[pw]['End-use'].pw_tot_co2_cost - data.pathways[pw]['End-use'].pw_tot_co2_income)) * data.pathways[pw]['Conversion'].bg_energy_factor])
            # ax.plot(x_pw, total_values, ls='', marker='o', color='k', zorder=2)
            ax.plot(x_ref, total_values, ls='', marker='o', color='k', zorder=2)
            
            for component, value in {**npc_data, **neg_data}.items():
                plot_data.append({
                    'Use': use,
                    'Technology': conv,
                    'Pathway': pw,
                    'Dataset': 'Reference',
                    'Component': component,
                    'Value': value
                    })
                
            total_value = (
                data_ref.pathways[pw]['NPC total']
                - data_ref.pathways[pw]['NPC ref']
                ) * data_ref.pathways[pw]['Conversion'].bg_energy_factor
            
            plot_data.append({
                'Use': use,
                'Technology': conv,
                'Pathway': pw,
                'Dataset': 'Reference',
                'Component': 'Total',
                'Value': total_value
                })
            
            npc_data_pro = {
                'Biogas': (data_pro.pathways[pw_pro]['Conversion'].prod_npc_bg) * data_pro.pathways[pw_pro]['Conversion'].bg_energy_factor,
                'Conversion technology': (data_pro.pathways[pw_pro]['Conversion'].prod_npc_tech) * data_pro.pathways[pw_pro]['Conversion'].bg_energy_factor,
                'Distribution': (data_pro.pathways[pw_pro]['Distribution'].dist_npc - data_pro.pathways[pw_pro]['Distribution'].dist_npc_el) * data_pro.pathways[pw_pro]['Conversion'].bg_energy_factor,
                'Electricity': (data_pro.pathways[pw_pro]['Conversion'].prod_npc_el + data_pro.pathways[pw_pro]['Distribution'].dist_npc_el + data_pro.pathways[pw_pro]['End-use'].pw_tot_el_cost) * data_pro.pathways[pw_pro]['Conversion'].bg_energy_factor,
                'CDR cost': (data_pro.pathways[pw_pro]['Conversion'].prod_npc_cdr + data_pro.pathways[pw_pro]['End-use'].pw_tot_cdr_cost) * data_pro.pathways[pw_pro]['Conversion'].bg_energy_factor,
                'CO2 cost': (data_pro.pathways[pw_pro]['End-use'].pw_tot_co2_cost) * data_pro.pathways[pw_pro]['Conversion'].bg_energy_factor,
                'End-use technology': (data_pro.pathways[pw_pro]['End-use'].pw_use_capex) * data_pro.pathways[pw_pro]['Conversion'].bg_energy_factor,
                }
            
            

            bottom_pos = np.zeros(1)
            for i, (label, value) in enumerate(npc_data_pro.items()):
                ax.bar(x_pro,value,width,bottom=bottom_pos,color=pos_colors_pro[i],hatch='///',edgecolor=pos_edge[i],zorder=2)
                bottom_pos += value

            neg_data_pro = {
                'CDR credits': (data_pro.pathways[pw_pro]['Conversion'].prod_npc_co2 - data_pro.pathways[pw_pro]['End-use'].pw_tot_co2_income) * data_pro.pathways[pw_pro]['Conversion'].bg_energy_factor,
                'Avoided fossil': -data_pro.pathways[pw_pro]['NPC ref'] * data_pro.pathways[pw_pro]['Conversion'].bg_energy_factor,
                }
            
            i = 0 # counter
            bottom_neg = np.zeros(1)
            for i, (label, value) in enumerate(neg_data_pro.items()):
                ax.bar(x_pro,value,width,bottom=bottom_neg,color=neg_colors_pro[i],hatch='///',edgecolor=neg_edge[i],zorder=2)
                bottom_neg += value

            # Plot total values as markers
            total_values = np.array([(data_pro.pathways[pw_pro]['NPC total'] - data_pro.pathways[pw_pro]['NPC ref']) * data_pro.pathways[pw_pro]['Conversion'].bg_energy_factor])
            # total_values = np.array([(data.pathways[pw]['NPC total'] + (data.pathways[pw]['Conversion'].prod_npc_co2 + data.pathways[pw]['End-use'].pw_tot_co2_cost - data.pathways[pw]['End-use'].pw_tot_co2_income)) * data.pathways[pw]['Conversion'].bg_energy_factor])
            # ax.plot(x_pw, total_values, ls='', marker='o', color='k', zorder=2)
            ax.plot(x_pro, total_values, ls='', marker='o', color='k', zorder=2)
            
            for component, value in {**npc_data_pro, **neg_data_pro}.items():
                plot_data.append({
                    'Use': use,
                    'Technology': conv,
                    'Pathway': pw_pro,
                    'Dataset': 'Prospective',
                    'Component': component,
                    'Value': value
                    })
                
            total_value_pro = (
                data_pro.pathways[pw_pro]['NPC total']
                - data_pro.pathways[pw_pro]['NPC ref']
                ) * data_pro.pathways[pw_pro]['Conversion'].bg_energy_factor

            plot_data.append({
                'Use': use,
                'Technology': conv,
                'Pathway': pw_pro,
                'Dataset': 'Prospective',
                'Component': 'Total',
                'Value': total_value_pro
                })
            
            y += 1
            
            if z == 0:
                max_lim = math.ceil(max(max_lim,sum(npc_data.values()),sum(npc_data_pro.values()))/200)*200
                min_lim = math.floor(min(min_lim,sum(neg_data.values()),sum(neg_data_pro.values()))/200)*200
            else:
                max_lim = math.ceil(max(max_lim,sum(npc_data.values()),sum(npc_data_pro.values()))/100)*100
                min_lim = math.floor(min(min_lim,sum(neg_data.values()),sum(neg_data_pro.values()))/100)*100
            
        ax.grid(True,zorder=1, axis='y')
        ax.set_xticks(x_positions)
        ax.set_xticklabels(x_labels, rotation=45, ha='center')
        tot_lim = max(max_lim,abs(min_lim))
        ax.set_ylim(-tot_lim,tot_lim)
        # ax.set_ylim(-100,700)
        if z == 0:
            ax.set_ylabel('C$_{PW}$ per input biogas [€/MWh]')
        z += 1
    plt.legend(loc='upper left')
    plt.tight_layout()
    plt.show()
    
    plot_df = pd.DataFrame(plot_data)
    return plot_df
    
   
def energy_breakdown(data, uses):
    """
    """
    def get_conv(pw): # function for extracting pw
        base = pw.split("__")[0]
        parts = base.split("_")
        if parts[0] == "smr" and len(parts) > 1 and parts[1] == "el":
            return "e-smr"
        elif parts[0] == "smr":
            return "smr"
        else:
            return parts[0]
    
    # Define figure
    n = len(uses)
    m = 1
    
    if n > 4:
        m = 2
        n = int(n / 2)
    fig, axes = plt.subplots(m, n)#, sharex=True, sharey=True)
    axes = np.array(axes).flatten()
    # Ensure axes iterable
    if n == 1:
        axes = [axes]
    plt.grid(True,zorder=1, axis='y')
    
    # For now making all electricity look the same
    pos_colors = ['seagreen','gold','gold','gold','lightcoral','sienna']#,'lightseagreen','mediumturquoise'] # lemonchiffon for light yellow
    pos_hatch = ['','','///','...','','']
    pos_edge = ['seagreen','gold','gold','gold','lightcoral',None]
    
    # width = 0.5
    x_labels = []
    x_positions = []
    min_lim = 0
    max_lim = 0
    z = 0 # ax counter
    
    for ax, use in zip(axes, uses):
        y = 0 # PW counter
        for pw in data.pathways:
            if pw.split("__")[2] != use: # Only keep pathways with the chosen utilisation sector
                continue
            x_labels.append(get_conv(pw))
            
            # Create PW and REF groups
            group_spacing = 0.6 # distance between pathway groups
            width = 0.3
            x_base = y * group_spacing
            x_positions.append(x_base)
            
            en_data = {
                'Biogas': data.pathways[pw]['Energy breakdown'][0] / data.pathways[pw]['Energy breakdown'][-1],
                'Conversion electricity': data.pathways[pw]['Energy breakdown'][1] / data.pathways[pw]['Energy breakdown'][-1],
                'Distribution electricity': data.pathways[pw]['Energy breakdown'][3] / data.pathways[pw]['Energy breakdown'][-1],
                'End-use electricity': data.pathways[pw]['Energy breakdown'][5] / data.pathways[pw]['Energy breakdown'][-1],
                'Conversion heat': data.pathways[pw]['Energy breakdown'][2] / data.pathways[pw]['Energy breakdown'][-1],
                'Distribution fuel': data.pathways[pw]['Energy breakdown'][4] / data.pathways[pw]['Energy breakdown'][-1],
                }
            bottom_pos = np.zeros(1)
            
            i = 0 # counter
            for boolean, en_dat in en_data.items():
                p = ax.bar(x_base, en_dat, width, label=boolean if x_base == 0 else None, bottom=bottom_pos, color=pos_colors[i], hatch=pos_hatch[i], edgecolor=pos_edge[i], zorder=2)
                bottom_pos += en_dat
                i += 1
            if sum(en_data.values()) > max_lim:
                max_lim = math.ceil(sum(en_data.values())/10) * 10
            
            y += 1
            
            ax.grid(True,zorder=1, axis='y')
            ax.set_xticks(x_positions)
            ax.set_xticklabels(x_labels, rotation=45, ha='center')
            ax.set_ylim(min_lim,max_lim)
            # ax.set_ylim(-100,700)
            if use == 'hdr':
                ax.set_ylabel('e$_{PW}$ per end-use service provided [kWh/km]')
            elif use == 'nh3_ccs' or use == 'nh3':
                ax.set_ylabel('e$_{PW}$ per end-use service provided [kWh/kg NH$_3$]')
            elif use == 'meoh_ccs' or use == 'meoh':
                ax.set_ylabel('e$_{PW}$ per end-use service provided [kWh/kg MeOH]')
        z += 1
    plt.legend(loc='upper left')
    plt.tight_layout()
    plt.show()
        
    
def energy_breakdown_comb(data_ref, data_pro, uses):
    """
    """

    def get_conv(pw):
        base = pw.split("__")[0]
        parts = base.split("_")
        if parts[0] == "smr" and len(parts) > 1 and parts[1] == "el":
            return "e-smr"
        elif parts[0] == "smr":
            return "smr"
        else:
            return parts[0]

    # Define figure
    n = len(uses)
    m = 1

    if n > 4:
        m = 2
        n = int(n / 2)

    fig, axes = plt.subplots(m, n)
    axes = np.array(axes).flatten()

    if n == 1:
        axes = [axes]

    plt.grid(True, zorder=1, axis='y')

    pos_colors = ['seagreen','lightcoral','orange','gold','yellow','sienna']
    pos_colors_pro = ['#6cae89ff','#f6afafff','#ffc967ff','#ffea75ff','#ffff6aff','#d3835fff']
    pos_hatch = ['','','','','','']
    pos_edge = ['seagreen','lightcoral','orange','gold','yellow','sienna']

    x_labels = []
    x_positions = []
    min_lim = 0
    max_lim = 0

    width = 0.22
    offset = 0.14
    group_spacing = 0.7

    for ax, use in zip(axes, uses):
        y = 0 # PW counter
        for pw in data_ref.pathways:
            if pw.split("__")[2] != use:
                continue
            conv = get_conv(pw)

            # Find corresponding pathway in prospective dataset
            pw_pro = next(
                p for p in data_pro.pathways
                if get_conv(p) == conv and p.split("__")[2] == use
            )

            x_base = y * group_spacing
            x_ref = x_base - offset
            x_pro = x_base + offset

            x_positions.append(x_base)
            x_labels.append(conv)

            # Reference scenario
            en_data = {
                'Biogas': data_ref.pathways[pw]['Energy breakdown'][0] / data_ref.pathways[pw]['Energy breakdown'][-1],
                'Conversion heat': data_ref.pathways[pw]['Energy breakdown'][2] / data_ref.pathways[pw]['Energy breakdown'][-1],
                'Conversion electricity': data_ref.pathways[pw]['Energy breakdown'][1] / data_ref.pathways[pw]['Energy breakdown'][-1],
                'Distribution electricity': data_ref.pathways[pw]['Energy breakdown'][3] / data_ref.pathways[pw]['Energy breakdown'][-1],
                'End-use electricity': data_ref.pathways[pw]['Energy breakdown'][5] / data_ref.pathways[pw]['Energy breakdown'][-1],
                'Distribution fuel': data_ref.pathways[pw]['Energy breakdown'][4] / data_ref.pathways[pw]['Energy breakdown'][-1],
            }

            bottom = np.zeros(1)

            for i, (label, value) in enumerate(en_data.items()):
                ax.bar(x_ref,value,width,bottom=bottom,color=pos_colors[i],hatch=pos_hatch[i],edgecolor=pos_edge[i],label=label if x_base == 0 else None,zorder=2)
                bottom += value

            # Prospective scenario
            en_data_pro = {
                'Biogas': data_pro.pathways[pw_pro]['Energy breakdown'][0] / data_pro.pathways[pw_pro]['Energy breakdown'][-1],
                'Conversion heat': data_pro.pathways[pw_pro]['Energy breakdown'][2] / data_pro.pathways[pw_pro]['Energy breakdown'][-1],
                'Conversion electricity': data_pro.pathways[pw_pro]['Energy breakdown'][1] / data_pro.pathways[pw_pro]['Energy breakdown'][-1],
                'Distribution electricity': data_pro.pathways[pw_pro]['Energy breakdown'][3] / data_pro.pathways[pw_pro]['Energy breakdown'][-1],
                'End-use electricity': data_pro.pathways[pw_pro]['Energy breakdown'][5] / data_pro.pathways[pw_pro]['Energy breakdown'][-1],
                'Distribution fuel': data_pro.pathways[pw_pro]['Energy breakdown'][4] / data_pro.pathways[pw_pro]['Energy breakdown'][-1],
            }

            bottom = np.zeros(1)

            for i, (label, value) in enumerate(en_data_pro.items()):
                ax.bar(x_pro,value,width,bottom=bottom,color=pos_colors_pro[i],hatch='///',edgecolor=pos_edge[i],zorder=2)
                bottom += value

            max_lim = max(max_lim,
                          sum(en_data.values()),
                          sum(en_data_pro.values()))

            y += 1

        ax.grid(True, zorder=1, axis='y')
        ax.set_xticks(x_positions)
        ax.set_xticklabels(x_labels, rotation=45, ha='center')
        ax.set_ylim(min_lim, math.ceil(max_lim/10)*10)

        if use == 'hdr':
            ax.set_ylabel('e$_{PW}$ per end-use service provided [kWh/km]')
        elif use in ['nh3_ccs','nh3']:
            ax.set_ylabel('e$_{PW}$ per end-use service provided [kWh/kg NH$_3$]')
        elif use in ['meoh_ccs','meoh']:
            ax.set_ylabel('e$_{PW}$ per end-use service provided [kWh/kg MeOH]')

    plt.legend(loc='upper left')
    plt.tight_layout()
    plt.show()
    
    
def ems_breakdown(data, uses):
    """
    """
    def get_conv(pw): # function for extracting pw
        base = pw.split("__")[0]
        parts = base.split("_")
        if parts[0] == "smr" and len(parts) > 1 and parts[1] == "el":
            return "e-smr"
        elif parts[0] == "smr":
            return "smr"
        else:
            return parts[0]
    
    # Define figure
    n = len(uses)
    m = 1
    
    if n > 4:
        m = 2
        n = int(n / 2)
    fig, axes = plt.subplots(m, n)#, sharex=True, sharey=True)
    axes = np.array(axes).flatten()
    # Ensure axes iterable
    if n == 1:
        axes = [axes]
    plt.grid(True,zorder=1, axis='y')
    
    pos_colors = ['seagreen','lightcoral','sienna','darkgray','gold']#,'lightgray']#,'lightseagreen','mediumturquoise']
    pos_hatch = ['','','','','']#,'..']
    pos_edge = ['seagreen','lightcoral','sienna','darkgray','gold']#,'darkgray']
    neg_colors = ['darkgray','lightgray']#, 'lightgray','k']
    neg_hatch = ['//','//',]#,'','']
    neg_edge = ['gray','gray']#, 'lightgray','k']
    
    hgh_el = 1000 # Maximum electricity emission factor
    # width = 0.5
    x_labels = []
    x_positions = []
    min_lim = 0
    max_lim = 0
    z = 0 # ax counter
    for ax, use in zip(axes, uses):
        y = 0 # PW counter
        for pw in data.pathways:
            if pw.split("__")[2] != use: # Only keep pathways with the chosen utilisation sector
                continue
            x_labels.append(get_conv(pw))
            
            # Create PW and REF groups
            group_spacing = 0.6 # distance between pathway groups
            # bar_offset = 0.4      # distance between pathway and reference bar
            width = 0.3
            x_base = y * group_spacing
            # x_pw = x_base - bar_offset
            # x_ref = x_base + bar_offset
            
            x_positions.append(x_base)
            
            ems_data = {
                'Biogas': data.pathways[pw]['Conversion'].bcmp_biogas,
                'Conversion heat': data.pathways[pw]['Conversion'].bcmp_heat,
                'Distribution fuel': data.pathways[pw]['Distribution'].bcmp_fuel,
                'CDR': data.pathways[pw]['Conversion'].bcmp_cdr + (data.pathways[pw]['End-use'].pw_co2_cdr * 1000 / (data.biogas.bg_ch4_yr*13.9/1000)),
                'Electricity': data.pathways[pw]['Conversion'].bcmp_el + data.pathways[pw]['Distribution'].bcmp_el + (data.pathways[pw]['End-use'].pw_co2_el * 1000 / (data.biogas.bg_ch4_yr*13.9/1000)),
                # 'External CO2': data.pathways[pw]['End-use'].pw_ext_co2 * 1000 / (data.biogas.bg_ch4_yr*13.9/1000),
                # 'Conversion electricity': data.pathways[pw]['Conversion'].bcmp_el,
                # 'Distribution electricity': data.pathways[pw]['Distribution'].bcmp_el,
                # 'End-use electricity': data.pathways[pw]['End-use'].pw_co2_el * 1000 / (data.biogas.bg_ch4_yr*13.9/1000),
                
                }
            bottom_pos = np.zeros(1)
            
            i = 0 # counter
            for boolean, ems_dat in ems_data.items():
                p = ax.bar(x_base, ems_dat, width, label=boolean if x_base == 0 else None, bottom=bottom_pos, color=pos_colors[i], hatch=pos_hatch[i], edgecolor=pos_edge[i], zorder=2)
                bottom_pos += ems_dat
                i += 1
            if sum(ems_data.values()) > max_lim:
                max_lim = math.ceil(sum(ems_data.values())/100) * 100
                
            negative_data = {
                'Negative emissions': -data.pathways[pw]['Conversion'].bcmp_cdr_neg - (data.pathways[pw]['End-use'].pw_co2_cap * 1000 / (data.biogas.bg_ch4_yr*13.9/1000)), #   
                # 'Carbon balance (CDR)': (data.pathways[pw]['Conversion'].prod_npc_co2) * data.pathways[pw]['Conversion'].bg_energy_factor, #   
                # 'Carbon balance (CCU)': (-data.pathways[pw]['End-use'].pw_tot_co2_cost) * data.pathways[pw]['Conversion'].bg_energy_factor, #   
                # 'Carbon balance (inc)': (- data.pathways[pw]['End-use'].pw_tot_co2_income) * data.pathways[pw]['Conversion'].bg_energy_factor, #   
                'Avoided emissions': (((-data.pathways[pw]['End-use'].pw_ref_co2_ems * 1000)) / (data.biogas.bg_ch4_yr*13.9/1000)), #   
                }
            
            i = 0 # counter
            bottom_neg = np.zeros(1)
            for boolean, neg_data in negative_data.items():
                p = ax.bar(x_base, neg_data, width, label=boolean if x_base == 0 else None, bottom=bottom_neg, color=neg_colors[i], hatch=neg_hatch[i], edgecolor=neg_edge[i], zorder=2)
                bottom_neg += neg_data
                i += 1
            if sum(negative_data.values()) < min_lim:
                min_lim = math.floor(sum(negative_data.values())/100) * 100

            # Plot total values as markers
            # total_values = np.array([data.pathways[pw]['NPC total'] * data.pathways[pw]['Conversion'].bg_energy_factor])
            total_values = np.array([ems_data['Biogas'] + ems_data['Conversion heat'] + ems_data['Distribution fuel'] + ems_data['CDR'] + ems_data['Electricity'] + sum(negative_data.values())])
            # ax.plot(x_pw, total_values, ls='', marker='o', color='k', zorder=2)
            ax.plot(x_base, total_values, ls='', marker='o', color='k', zorder=2)
            
            y += 1
            
            ax.grid(True,zorder=1, axis='y')
            ax.set_xticks(x_positions)
            ax.set_xticklabels(x_labels, rotation=45, ha='center')
            min_lim = -1000
            max_lim = 200
            ax.set_ylim(min_lim,max_lim)
            ax.set_title(use)
            # ax.set_yticks([-800,-700,-600,-500,-400,-300,-200,-100,0,100,200])
            # ax.set_ylim(-100,700)
            if z == 0:
                ax.set_ylabel('ems$_{PW}$ per input biogas [kgCO2eq/MWh]')
        z += 1
    plt.legend(loc='upper left')
    plt.tight_layout()
    plt.show()
    
    
def ems_breakdown_comb(data_ref, data_pro, uses):
    """
    """
    def get_conv(pw): # function for extracting pw
        base = pw.split("__")[0]
        parts = base.split("_")
        if parts[0] == "smr" and len(parts) > 1 and parts[1] == "el":
            return "e-smr"
        elif parts[0] == "smr":
            return "smr"
        else:
            return parts[0]
    
    # Define figure
    n = len(uses)
    m = 1
    
    if n > 4:
        m = 2
        n = int(n / 2)
    fig, axes = plt.subplots(m, n)#, sharex=True, sharey=True)
    axes = np.array(axes).flatten()
    # Ensure axes iterable
    if n == 1:
        axes = [axes]
    plt.grid(True,zorder=1, axis='y')
    
    pos_colors = ['seagreen','lightcoral','gold','darkgray','sienna']#,'lightgray']#,'lightseagreen','mediumturquoise']
    pos_colors_pro = ['#6cae89ff','#f6afafff','#ffea75ff','#c5c5c5ff','#d3835fff']#,'lightgray']#,'lightseagreen','mediumturquoise']
    pos_hatch = ['','','','','']#,'..']
    pos_edge = ['seagreen','lightcoral','gold','darkgray','sienna']#,'darkgray']
    neg_colors = ['dimgray','0.3']#, 'lightgray','k']
    neg_colors_pro = ['#969696ff','#818181ff']#, 'lightgray','k']
    neg_hatch = ['','',]#,'','']
    neg_edge = ['dimgray','0.3']#, 'lightgray','k']
    
    # width = 0.5
    x_labels = []
    x_positions = []
    min_lim = 0
    max_lim = 0
    
    width = 0.22
    offset = 0.14
    group_spacing = 0.7
    
    # For data saving
    plot_data = []
    
    z = 0 # ax counter
    for ax, use in zip(axes, uses):
        y = 0 # PW counter
        for pw in data_ref.pathways:
            if pw.split("__")[2] != use: # Only keep pathways with the chosen utilisation sector
                continue
            conv = get_conv(pw)
            
            # Find corresponding pathway in prospective dataset
            pw_pro = next(
                p for p in data_pro.pathways
                if get_conv(p) == conv and p.split("__")[2] == use
            )

            x_base = y * group_spacing
            x_ref = x_base - offset
            x_pro = x_base + offset

            x_positions.append(x_base)
            x_labels.append(conv)
            
            ems_data = {
                'Biogas': data_ref.pathways[pw]['Conversion'].bcmp_biogas,
                'Conversion heat': data_ref.pathways[pw]['Conversion'].bcmp_heat,
                'Electricity': data_ref.pathways[pw]['Conversion'].bcmp_el + data_ref.pathways[pw]['Distribution'].bcmp_el + (data_ref.pathways[pw]['End-use'].pw_co2_el * 1000 / (data_ref.biogas.bg_ch4_yr*13.9/1000)),
                'CDR': data_ref.pathways[pw]['Conversion'].bcmp_cdr + (data_ref.pathways[pw]['End-use'].pw_co2_cdr * 1000 / (data_ref.biogas.bg_ch4_yr*13.9/1000)),
                'Distribution fuel': data_ref.pathways[pw]['Distribution'].bcmp_fuel,
                # 'External CO2': data.pathways[pw]['End-use'].pw_ext_co2 * 1000 / (data.biogas.bg_ch4_yr*13.9/1000),
                # 'Conversion electricity': data.pathways[pw]['Conversion'].bcmp_el,
                # 'Distribution electricity': data.pathways[pw]['Distribution'].bcmp_el,
                # 'End-use electricity': data.pathways[pw]['End-use'].pw_co2_el * 1000 / (data.biogas.bg_ch4_yr*13.9/1000),
                }
            bottom_pos = np.zeros(1)
            
            for i, (label, value) in enumerate(ems_data.items()):
                ax.bar(x_ref,value,width,bottom=bottom_pos,color=pos_colors[i],hatch=pos_hatch[i],edgecolor=pos_edge[i],label=label if x_base == 0 else None,zorder=2)
                bottom_pos += value
            
            # i = 0 # counter
            # for boolean, ems_dat in ems_data.items():
            #     p = ax.bar(x_base, ems_dat, width, label=boolean if x_base == 0 else None, bottom=bottom_pos, color=pos_colors[i], hatch=pos_hatch[i], edgecolor=pos_edge[i], zorder=2)
            #     bottom_pos += ems_dat
            #     i += 1
            # if sum(ems_data.values()) > max_lim:
            #     max_lim = math.ceil(sum(ems_data.values())/100) * 100
                
            negative_data = {
                'Negative emissions': -data_ref.pathways[pw]['Conversion'].bcmp_cdr_neg - (data_ref.pathways[pw]['End-use'].pw_co2_cap * 1000 / (data_ref.biogas.bg_ch4_yr*13.9/1000)), #   
                # 'Carbon balance (CDR)': (data.pathways[pw]['Conversion'].prod_npc_co2) * data.pathways[pw]['Conversion'].bg_energy_factor, #   
                # 'Carbon balance (CCU)': (-data.pathways[pw]['End-use'].pw_tot_co2_cost) * data.pathways[pw]['Conversion'].bg_energy_factor, #   
                # 'Carbon balance (inc)': (- data.pathways[pw]['End-use'].pw_tot_co2_income) * data.pathways[pw]['Conversion'].bg_energy_factor, #   
                'Avoided emissions': (((-data_ref.pathways[pw]['End-use'].pw_ref_co2_ems * 1000)) / (data_ref.biogas.bg_ch4_yr*13.9/1000)), #   
                }
            bottom_neg = np.zeros(1)

            bottom_neg = np.zeros(1)
            for i, (label, value) in enumerate(negative_data.items()):
                ax.bar(x_ref,value,width,bottom=bottom_neg,color=neg_colors[i],hatch=neg_hatch[i],edgecolor=neg_edge[i],zorder=2)
                bottom_neg += value
            
            # i = 0 # counter
            # for boolean, neg_data in negative_data.items():
            #     p = ax.bar(x_base, neg_data, width, label=boolean if x_base == 0 else None, bottom=bottom_neg, color=neg_colors[i], hatch=neg_hatch[i], edgecolor=neg_edge[i], zorder=2)
            #     bottom_neg += neg_data
            #     i += 1
            # if sum(negative_data.values()) < min_lim:
            #     min_lim = math.floor(sum(negative_data.values())/100) * 100

            # Plot total values as markers
            # total_values = np.array([data.pathways[pw]['NPC total'] * data.pathways[pw]['Conversion'].bg_energy_factor])
            total_values = np.array([ems_data['Biogas'] + ems_data['Conversion heat'] + ems_data['Distribution fuel'] + ems_data['CDR'] + ems_data['Electricity'] + sum(negative_data.values())])
            # ax.plot(x_pw, total_values, ls='', marker='o', color='k', zorder=2)
            ax.plot(x_ref, total_values, ls='', marker='o', color='k', zorder=2)
            
            # Save reference data
            for component, value in {**ems_data, **negative_data}.items():
                plot_data.append({
                    'Use': use,
                    'Technology': conv,
                    'Pathway': pw,
                    'Dataset': 'Reference',
                    'Component': component,
                    'Value': value
                })
            
            # Prospective data
            ems_data_pro = {
                'Biogas': data_pro.pathways[pw_pro]['Conversion'].bcmp_biogas,
                'Conversion heat': data_pro.pathways[pw_pro]['Conversion'].bcmp_heat,
                'Electricity': data_pro.pathways[pw_pro]['Conversion'].bcmp_el + data_pro.pathways[pw_pro]['Distribution'].bcmp_el + (data_pro.pathways[pw_pro]['End-use'].pw_co2_el * 1000 / (data_pro.biogas.bg_ch4_yr*13.9/1000)),
                'CDR': data_pro.pathways[pw_pro]['Conversion'].bcmp_cdr + (data_pro.pathways[pw_pro]['End-use'].pw_co2_cdr * 1000 / (data_pro.biogas.bg_ch4_yr*13.9/1000)),
                'Distribution fuel': data_pro.pathways[pw_pro]['Distribution'].bcmp_fuel,
                # 'External CO2': data.pathways[pw]['End-use'].pw_ext_co2 * 1000 / (data.biogas.bg_ch4_yr*13.9/1000),
                # 'Conversion electricity': data.pathways[pw]['Conversion'].bcmp_el,
                # 'Distribution electricity': data.pathways[pw]['Distribution'].bcmp_el,
                # 'End-use electricity': data.pathways[pw]['End-use'].pw_co2_el * 1000 / (data.biogas.bg_ch4_yr*13.9/1000),
                }
            bottom_pos = np.zeros(1)
            
            for i, (label, value) in enumerate(ems_data_pro.items()):
                ax.bar(x_pro,value,width,bottom=bottom_pos,color=pos_colors_pro[i],hatch='///',edgecolor=pos_edge[i],zorder=2)
                bottom_pos += value
                
            negative_data_pro = {
                'Negative emissions': -data_pro.pathways[pw_pro]['Conversion'].bcmp_cdr_neg - (data_pro.pathways[pw_pro]['End-use'].pw_co2_cap * 1000 / (data_pro.biogas.bg_ch4_yr*13.9/1000)), #   
                # 'Carbon balance (CDR)': (data.pathways[pw]['Conversion'].prod_npc_co2) * data.pathways[pw]['Conversion'].bg_energy_factor, #   
                # 'Carbon balance (CCU)': (-data.pathways[pw]['End-use'].pw_tot_co2_cost) * data.pathways[pw]['Conversion'].bg_energy_factor, #   
                # 'Carbon balance (inc)': (- data.pathways[pw]['End-use'].pw_tot_co2_income) * data.pathways[pw]['Conversion'].bg_energy_factor, #   
                'Avoided emissions': (((-data_pro.pathways[pw_pro]['End-use'].pw_ref_co2_ems * 1000)) / (data_pro.biogas.bg_ch4_yr*13.9/1000)), #   
                }
            bottom_neg = np.zeros(1)

            for i, (label, value) in enumerate(negative_data_pro.items()):
                ax.bar(x_pro,value,width,bottom=bottom_neg,color=neg_colors_pro[i],hatch='//',edgecolor=neg_edge[i],alpha=0.7,zorder=2)
                bottom_neg += value
                
            # Plot total values as markers
            # total_values = np.array([data.pathways[pw]['NPC total'] * data.pathways[pw]['Conversion'].bg_energy_factor])
            total_values = np.array([ems_data_pro['Biogas'] + ems_data_pro['Conversion heat'] + ems_data_pro['Distribution fuel'] + ems_data_pro['CDR'] + ems_data_pro['Electricity'] + sum(negative_data_pro.values())])
            # ax.plot(x_pw, total_values, ls='', marker='o', color='k', zorder=2)
            ax.plot(x_pro, total_values, ls='', marker='o', color='k', zorder=2)
            
            # Save prospective data
            for component, value in {**ems_data_pro, **negative_data_pro}.items():
                plot_data.append({
                    'Use': use,
                    'Technology': conv,
                    'Pathway': pw_pro,
                    'Dataset': 'Prospective',
                    'Component': component,
                    'Value': value
                })
            
            y += 1
            
            ax.grid(True,zorder=1, axis='y')
            ax.set_xticks(x_positions)
            ax.set_xticklabels(x_labels, rotation=45, ha='center')
            min_lim = -1000
            max_lim = 200
            ax.set_ylim(min_lim,max_lim)
            ax.set_title(use)
            # ax.set_yticks([-800,-700,-600,-500,-400,-300,-200,-100,0,100,200])
            # ax.set_ylim(-100,700)
            if z == 0:
                ax.set_ylabel('ems$_{PW}$ per input biogas [kgCO2eq/MWh]')
        z += 1
    plt.legend(loc='upper left')
    plt.tight_layout()
    plt.show()
    
    plot_df = pd.DataFrame(plot_data)
    return plot_df
    
    
def ems_breakdown_sens(data, uses):
    """
    """
    def get_conv(pw): # function for extracting pw
        base = pw.split("__")[0]
        parts = base.split("_")
        if parts[0] == "smr" and len(parts) > 1 and parts[1] == "el":
            return "e-smr"
        elif parts[0] == "smr":
            return "smr"
        else:
            return parts[0]
    
    # Define figure
    n = len(uses)
    m = 1
    
    if n > 4:
        m = 2
        n = int(n / 2)
    fig, axes = plt.subplots(m, n)#, sharex=True, sharey=True)
    axes = np.array(axes).flatten()
    # Ensure axes iterable
    if n == 1:
        axes = [axes]
    plt.grid(True,zorder=1, axis='y')
    
    pos_colors = ['seagreen','lightcoral','sienna','lightgray','gold','lemonchiffon','lemonchiffon']#,'lightseagreen','mediumturquoise']
    pos_hatch = ['','','','','','///','...']
    pos_edge = ['seagreen','lightcoral','sienna','lightgray','gold','gold','gold']
    neg_colors = ['gray','darkgray']#, 'lightgray','k']
    neg_hatch = ['','',]#,'','']
    neg_edge = ['gray','gray']#, 'lightgray','k']
    
    hgh_el = 1000 # Maximum electricity emission factor
    # width = 0.5
    x_labels = []
    x_positions = []
    min_lim = 0
    max_lim = 0
    z = 0 # ax counter
    for ax, use in zip(axes, uses):
        y = 0 # PW counter
        for pw in data.pathways:
            if pw.split("__")[2] != use: # Only keep pathways with the chosen utilisation sector
                continue
            x_labels.append(get_conv(pw))
            
            # Create PW and REF groups
            group_spacing = 0.6 # distance between pathway groups
            # bar_offset = 0.4      # distance between pathway and reference bar
            width = 0.3
            x_base = y * group_spacing
            # x_pw = x_base - bar_offset
            # x_ref = x_base + bar_offset
            
            x_positions.append(x_base)
            
            ems_data = {
                'Biogas': data.pathways[pw]['Conversion'].bcmp_biogas,
                'Conversion heat': data.pathways[pw]['Conversion'].bcmp_heat,
                'Distribution fuel': data.pathways[pw]['Distribution'].bcmp_fuel,
                'CDR': data.pathways[pw]['Conversion'].bcmp_cdr + (data.pathways[pw]['End-use'].pw_co2_cdr * 1000 / (data.biogas.bg_ch4_yr*13.9/1000)),
                'Electricity (low)': data.pathways[pw]['Conversion'].bcmp_el + data.pathways[pw]['Distribution'].bcmp_el + (data.pathways[pw]['End-use'].pw_co2_el * 1000 / (data.biogas.bg_ch4_yr*13.9/1000)),
                'Electricity (high)': hgh_el/data.electricity.ems * (data.pathways[pw]['Conversion'].bcmp_el + data.pathways[pw]['Distribution'].bcmp_el + (data.pathways[pw]['End-use'].pw_co2_el * 1000 / (data.biogas.bg_ch4_yr*13.9/1000))),
                # 'Conversion electricity': data.pathways[pw]['Conversion'].bcmp_el,
                # 'Distribution electricity': data.pathways[pw]['Distribution'].bcmp_el,
                # 'End-use electricity': data.pathways[pw]['End-use'].pw_co2_el * 1000 / (data.biogas.bg_ch4_yr*13.9/1000),
                
                }
            bottom_pos = np.zeros(1)
            
            i = 0 # counter
            for boolean, ems_dat in ems_data.items():
                p = ax.bar(x_base, ems_dat, width, label=boolean if x_base == 0 else None, bottom=bottom_pos, color=pos_colors[i], hatch=pos_hatch[i], edgecolor=pos_edge[i], zorder=2)
                bottom_pos += ems_dat
                i += 1
            if sum(ems_data.values()) > max_lim:
                max_lim = math.ceil(sum(ems_data.values())/100) * 100
                
            negative_data = {
                'Negative emissions': -data.pathways[pw]['Conversion'].bcmp_cdr_neg - (data.pathways[pw]['End-use'].pw_co2_cap * 1000 / (data.biogas.bg_ch4_yr*13.9/1000)), #   
                # 'Carbon balance (CDR)': (data.pathways[pw]['Conversion'].prod_npc_co2) * data.pathways[pw]['Conversion'].bg_energy_factor, #   
                # 'Carbon balance (CCU)': (-data.pathways[pw]['End-use'].pw_tot_co2_cost) * data.pathways[pw]['Conversion'].bg_energy_factor, #   
                # 'Carbon balance (inc)': (- data.pathways[pw]['End-use'].pw_tot_co2_income) * data.pathways[pw]['Conversion'].bg_energy_factor, #   
                'Avoided emissions': (-data.pathways[pw]['End-use'].pw_ref_co2_ems * 1000 / (data.biogas.bg_ch4_yr*13.9/1000)), #   
                }
            
            i = 0 # counter
            bottom_neg = np.zeros(1)
            for boolean, neg_data in negative_data.items():
                p = ax.bar(x_base, neg_data, width, label=boolean if x_base == 0 else None, bottom=bottom_neg, color=neg_colors[i], hatch=neg_hatch[i], edgecolor=neg_edge[i], zorder=2)
                bottom_neg += neg_data
                i += 1
            if sum(negative_data.values()) < min_lim:
                min_lim = math.floor(sum(negative_data.values())/100) * 100

            # Plot total values as markers
            # total_values = np.array([data.pathways[pw]['NPC total'] * data.pathways[pw]['Conversion'].bg_energy_factor])
            total_values_min = np.array([ems_data['Biogas'] + ems_data['Conversion heat'] + ems_data['Distribution fuel'] + ems_data['CDR'] + ems_data['Electricity (low)'] + sum(negative_data.values())])
            total_values_max = np.array([ems_data['Biogas'] + ems_data['Conversion heat'] + ems_data['Distribution fuel'] + ems_data['CDR'] + ems_data['Electricity (high)'] + sum(negative_data.values())])
            # ax.plot(x_pw, total_values, ls='', marker='o', color='k', zorder=2)
            ax.plot(x_base, total_values_min, ls='', marker='o', color='k', zorder=2)
            ax.plot(x_base, total_values_max, ls='', marker='o', color='k', zorder=2)
            ax.plot([x_base, x_base], [total_values_min, total_values_max], color='black', linewidth=1)
            
            y += 1
            
            ax.grid(True,zorder=1, axis='y')
            ax.set_xticks(x_positions)
            ax.set_xticklabels(x_labels, rotation=45, ha='center')
            min_lim = -1000
            max_lim = 1500
            ax.set_ylim(min_lim,max_lim)
            ax.set_title(use)
            # ax.set_yticks([-800,-700,-600,-500,-400,-300,-200,-100,0,100,200])
            # ax.set_ylim(-100,700)
            if z == 0:
                ax.set_ylabel('ems$_{PW}$ per input biogas [kgCO2eq/MWh]')
        z += 1
    plt.legend(loc='upper left')
    plt.tight_layout()
    plt.show()
    

def cc_sens():
    """
    

    Returns
    -------
    None.

    """
    tech_colors = {
        'upgr': 'orange',
        'meth': 'navajowhite',
        'smr': 'teal',
        'e-smr': 'lightseagreen',
        'mp': 'aquamarine'
    }
    # Capture rate
    cc = [0,20,40,60,80,100]
    # Reference scenario
    # Ammonia cost
    upgr_nh3_npc = [1.32,1.38,1.44,1.51,1.57,1.63]
    meth_nh3_npc = [33.74,33.84,33.94,34.04,34.15,34.25]
    smr_nh3_npc = [53.93,53.44,52.95,52.46,51.97,51.48]
    esmr_nh3_npc = [40.92,40.18,39.44,38.70,37.96,37.22]
    pmp_nh3_npc = [66.30,65.94,65.59,65.23,64.88,64.52]
    # Methanol cost
    upgr_meoh_npc = [1.54,1.55,1.57,1.59,1.61,1.63]
    meth_meoh_npc = [34.09,34.12,34.16,34.19,34.22,34.25]
    smr_meoh_npc = [110.40,110.27,110.13,110.00,109.87,109.73]
    esmr_meoh_npc = [126.49,126.29,126.09,125.88,125.68,125.48]
    pmp_meoh_npc = [107.37,107.27,107.18,107.08,106.98,106.88]
    # Ammonia emissions
    upgr_nh3_ems = np.array([642.39,642.39,642.39,642.39,642.39,642.39]) / 2.3419694762992043
    meth_nh3_ems = np.array([610.49,610.49,610.49,610.49,610.49,610.49]) / 2.3419694762992043
    smr_nh3_ems = np.array([1108.55,1000.34,892.13,783.92,675.70,567.49]) / 2.3419694762992043
    esmr_nh3_ems = np.array([1412.55,1248.59,1084.63,920.67,756.71,592.75]) / 2.3419694762992043
    pmp_nh3_ems = np.array([962.40,883.70,805.00,726.30,647.60,551.20]) / 2.3419694762992043
    # Methanol emissions
    upgr_meoh_ems = np.array([641.88,641.88,641.88,641.88,641.88,641.88]) / 2.3419694762992043
    meth_meoh_ems = np.array([609.65,609.65,609.65,609.65,609.65,609.65]) / 2.3419694762992043
    smr_meoh_ems = np.array([691.52,661.85,632.18,602.51,572.83,543.16]) / 2.3419694762992043
    esmr_meoh_ems = np.array([780.69,735.73,690.77,645.81,600.85,555.89]) / 2.3419694762992043
    pmp_meoh_ems = np.array([659.11,637.52,615.94,594.36,572.78,568.90]) / 2.3419694762992043
    
    fig, (ax1,ax2) = plt.subplots(1,2, sharey=True)
    # NH3 ems
    ax1.plot(cc,upgr_nh3_ems,color='orange',label='upgr')
    ax1.plot(cc,meth_nh3_ems,color='navajowhite',label='meth')
    ax1.plot(cc,smr_nh3_ems,color='teal',label='smr')
    ax1.plot(cc,esmr_nh3_ems,color='lightseagreen',label='esmr')
    ax1.plot(cc,pmp_nh3_ems,color='aquamarine',label='pmp')
    # MeOH ems
    ax2.plot(cc,upgr_meoh_ems,color='orange',label='upgr')
    ax2.plot(cc,meth_meoh_ems,color='navajowhite',label='meth')
    ax2.plot(cc,smr_meoh_ems,color='teal',label='smr')
    ax2.plot(cc,esmr_meoh_ems,color='lightseagreen',label='esmr')
    ax2.plot(cc,pmp_meoh_ems,color='aquamarine',label='pmp')
    
    ax1.set_ylim(0,600)
    ax2.set_ylim(0,600)
    # ax1.set_yticks([0,200,400,600])
    # ax2.set_yticks([0,200,400,600])
    ax1.set_xlim(0,100)
    ax2.set_xlim(0,100)
    ax1.set_ylabel('Total GHG emission reduction [kgCO2eq/MWh]')
    ax1.set_xlabel('CO2 capture rate [%]')
    ax2.set_xlabel('CO2 capture rate [%]')
    ax1.grid(True)
    ax2.grid(True)
    plt.legend(loc='upper left')
    plt.tight_layout()
    plt.show()
    
    
def mpc_sens():
    """
    

    Returns
    -------
    None.

    """
    # Capture rate
    mpc = [0,500,1000,1500,2000,2500,3000]
    # Reference scenario
    # HDR
    upgr_hdr_npc_ref = [68.81,68.81,68.81,68.81,68.81,68.81,68.81]
    meth_hdr_npc_ref = [146.22,146.22,146.22,146.22,146.22,146.22,146.22]
    smr_hdr_npc_ref = [149.64,149.64,149.64,149.64,149.64,149.64,149.64]
    esmr_hdr_npc_ref = [185.95,185.95,185.95,185.95,185.95,185.95,185.95]
    pmp_hdr_npc_ref = [162.41,138.32,114.23,90.15,66.06,41.97,17.89]    
    # Ammonia cost
    upgr_nh3_npc_ref = [1.60,1.60,1.60,1.60,1.60,1.60,1.60]
    meth_nh3_npc_ref = [34.20,34.20,34.20,34.20,34.20,34.20,34.20]
    smr_nh3_npc_ref = [51.72,51.72,51.72,51.72,51.72,51.72,51.72]
    esmr_nh3_npc_ref = [37.59,37.59,37.59,37.59,37.59,37.59,37.59]
    pmp_nh3_npc_ref = [91.19,67.11,43.02,18.93,-5.15,-29.24,-53.33]
    # Methanol cost
    upgr_meoh_npc_ref = [1.62,1.62,1.62,1.62,1.62,1.62,1.62]
    meth_meoh_npc_ref = [34.23,34.23,34.23,34.23,34.23,34.23,34.23]
    smr_meoh_npc_ref = [109.80,109.80,109.80,109.80,109.80,109.80,109.80]
    esmr_meoh_npc_ref = [125.58,125.58,125.58,125.58,125.58,125.58,125.58]
    pmp_meoh_npc_ref = [133.43,109.34,85.26,61.17,37.08,13.00,-11.09]
    
    # Prospective scenario
    # HDR
    upgr_hdr_npc_pro = [45.06,45.06,45.06,45.06,45.06,45.06,45.06]
    meth_hdr_npc_pro = [98.07,98.07,98.07,98.07,98.07,98.07,98.07]
    smr_hdr_npc_pro = [-57.56,-57.56,-57.56,-57.56,-57.56,-57.56,-57.56]
    esmr_hdr_npc_pro = [-117.45,-117.45,-117.45,-117.45,-117.45,-117.45,-117.45]
    pmp_hdr_npc_pro = [-2.35,-26.44,-50.53,-74.61,-98.70,-122.79,-146.87]
    # Ammonia cost
    upgr_nh3_npc_pro = [-6.05,-6.05,-6.05,-6.05,-6.05,-6.05,-6.05]
    meth_nh3_npc_pro = [12.87,12.87,12.87,12.87,12.87,12.87,12.87]
    smr_nh3_npc_pro = [19.76,19.76,19.76,19.76,19.76,19.76,19.76]
    esmr_nh3_npc_pro = [-0.29,-0.29,-0.29,-0.29,-0.29,-0.29,-0.29]
    pmp_nh3_npc_pro = [53.88,29.79,5.71,-18.38,-42.47,-66.55,-90.64]
    # Methanol cost
    upgr_meoh_npc_pro = [-6.03,-6.03,-6.03,-6.03,-6.03,-6.03,-6.03]
    meth_meoh_npc_pro = [12.90,12.90,12.90,12.90,12.90,12.90,12.90]
    smr_meoh_npc_pro = [68.26,68.26,68.26,68.26,68.26,68.26,68.26]
    esmr_meoh_npc_pro = [73.18,73.18,73.18,73.18,73.18,73.18,73.18]
    pmp_meoh_npc_pro = [89.15,65.06,40.97,16.89,-7.20,-31.29,-55.37]
    
    # Ref plot
    fig, (ax1,ax2,ax3) = plt.subplots(1,3)
    # HDR
    ax1.plot(mpc,upgr_hdr_npc_ref,color='orange',label='upgr')
    ax1.plot(mpc,meth_hdr_npc_ref,color='navajowhite',label='meth')
    ax1.plot(mpc,smr_hdr_npc_ref,color='teal',label='smr')
    ax1.plot(mpc,esmr_hdr_npc_ref,color='lightseagreen',label='esmr')
    ax1.plot(mpc,pmp_hdr_npc_ref,color='aquamarine',label='pmp')    
    # NH3
    ax2.plot(mpc,upgr_nh3_npc_ref,color='orange',label='upgr')
    ax2.plot(mpc,meth_nh3_npc_ref,color='navajowhite',label='meth')
    ax2.plot(mpc,smr_nh3_npc_ref,color='teal',label='smr')
    ax2.plot(mpc,esmr_nh3_npc_ref,color='lightseagreen',label='esmr')
    ax2.plot(mpc,pmp_nh3_npc_ref,color='aquamarine',label='pmp')
    # MeOH
    ax3.plot(mpc,upgr_meoh_npc_ref,color='orange',label='upgr')
    ax3.plot(mpc,meth_meoh_npc_ref,color='navajowhite',label='meth')
    ax3.plot(mpc,smr_meoh_npc_ref,color='teal',label='smr')
    ax3.plot(mpc,esmr_meoh_npc_ref,color='lightseagreen',label='esmr')
    ax3.plot(mpc,pmp_meoh_npc_ref,color='aquamarine',label='pmp')
    
    ax1.set_ylim(-200,200)
    ax2.set_ylim(-200,200)
    ax3.set_ylim(-200,200)
    # ax1.set_yticks([0,300,600,900,1200,1500])
    # ax2.set_yticks([0,300,600,900,1200,1500])
    # ax3.set_yticks([0,300,600,900,1200,1500])
    ax1.set_xlim(0,3000)
    ax2.set_xlim(0,3000)
    ax3.set_xlim(0,3000)
    ax1.set_ylabel('Total cost reduction [€/MWh]')
    ax1.set_xlabel('MPC value [€/t]')
    ax2.set_xlabel('MPC value [€/t]')
    ax3.set_xlabel('MPC value [€/t]')
    ax1.grid(True)
    ax2.grid(True)
    ax3.grid(True)
    plt.legend(loc='upper left')
    plt.tight_layout()
    plt.show()
    
    # Pro plot
    fig, (ax1,ax2,ax3) = plt.subplots(1,3)
    # HDR
    ax1.plot(mpc,upgr_hdr_npc_pro,color='orange',label='upgr')
    ax1.plot(mpc,meth_hdr_npc_pro,color='navajowhite',label='meth')
    ax1.plot(mpc,smr_hdr_npc_pro,color='teal',label='smr')
    ax1.plot(mpc,esmr_hdr_npc_pro,color='lightseagreen',label='esmr')
    ax1.plot(mpc,pmp_hdr_npc_pro,color='aquamarine',label='pmp')    
    # NH3
    ax2.plot(mpc,upgr_nh3_npc_pro,color='orange',label='upgr')
    ax2.plot(mpc,meth_nh3_npc_pro,color='navajowhite',label='meth')
    ax2.plot(mpc,smr_nh3_npc_pro,color='teal',label='smr')
    ax2.plot(mpc,esmr_nh3_npc_pro,color='lightseagreen',label='esmr')
    ax2.plot(mpc,pmp_nh3_npc_pro,color='aquamarine',label='pmp')
    # MeOH
    ax3.plot(mpc,upgr_meoh_npc_pro,color='orange',label='upgr')
    ax3.plot(mpc,meth_meoh_npc_pro,color='navajowhite',label='meth')
    ax3.plot(mpc,smr_meoh_npc_pro,color='teal',label='smr')
    ax3.plot(mpc,esmr_meoh_npc_pro,color='lightseagreen',label='esmr')
    ax3.plot(mpc,pmp_meoh_npc_pro,color='aquamarine',label='pmp')
    
    ax1.set_ylim(-200,200)
    ax2.set_ylim(-200,200)
    ax3.set_ylim(-200,200)
    # ax1.set_yticks([0,300,600,900,1200,1500])
    # ax2.set_yticks([0,300,600,900,1200,1500])
    # ax3.set_yticks([0,300,600,900,1200,1500])
    ax1.set_xlim(0,3000)
    ax2.set_xlim(0,3000)
    ax3.set_xlim(0,3000)
    ax1.set_ylabel('Total cost reduction [€/MWh]')
    ax1.set_xlabel('MPC value [€/t]')
    ax2.set_xlabel('MPC value [€/t]')
    ax3.set_xlabel('MPC value [€/t]')
    ax1.grid(True)
    ax2.grid(True)
    ax3.grid(True)
    plt.legend(loc='upper left')
    plt.tight_layout()
    plt.show()
    
    
    
    
    
    
    
    
    
    
    