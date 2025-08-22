# -*- coding: utf-8 -*-
"""
Created on Thu Jun 19 09:52:56 2025

@author: enls0001
"""

import matplotlib.pyplot as plt
import numpy as np

""" Plotting simulation results """

def cost_ems(scenarios, scen_plot, pw_plot):
    """
    """
    fig = plt.subplots()
    plt.axhline(0, color='gray')
    for scen in scenarios:
        for pw in scenarios[scen].pathways:
            if all(x in scenarios[scen].full_scenario for x in scen_plot) and (scen_plot or pw_plot):
                if all(x in pw for x in pw_plot) and (scen_plot or pw_plot):
                    plt.plot(-scenarios[scen].pathways[pw]['End-use'].pw_d_ems_bg, scenarios[scen].pathways[pw]['End-use'].pw_d_cost_bg, marker='o', color='red', markersize=7)
            # Define gas
            if 'upgr' in pw or 'meth' in pw:
                color = 'forestgreen'
            elif 'smr' in pw or 'mp' in pw:
                color = 'steelblue'
            # Plot
            plt.plot(-scenarios[scen].pathways[pw]['End-use'].pw_d_ems_bg, scenarios[scen].pathways[pw]['End-use'].pw_d_cost_bg, marker='o', color=color, markersize=5)
    plt.xlim(-1,0)
    plt.ylim(-250,500)
    plt.xlabel('Carbon abatement [tCO2eq/MWh biogas]')
    plt.ylabel('Cost difference [€/MWh biogas]')
    plt.show()
    

def cac_ems(scenarios, scen_plot, pw_plot):
    """
    """
    fig = plt.subplots()
    plt.axhline(0, color='gray')
    for scen in scenarios:
        for pw in scenarios[scen].pathways:
            if all(x in scenarios[scen].full_scenario for x in scen_plot) and (scen_plot or pw_plot):
                if all(x in pw for x in pw_plot) and (scen_plot or pw_plot):
                    plt.plot(-scenarios[scen].pathways[pw]['End-use'].pw_d_ems_bg, scenarios[scen].pathways[pw]['CAC'], marker='o', color='red', markersize=7)
            # Define gas
            if 'upgr' in pw or 'meth' in pw:
                color = 'forestgreen'
            elif 'smr' in pw or 'mp' in pw:
                color = 'steelblue'
            # Plot
            plt.plot(-scenarios[scen].pathways[pw]['End-use'].pw_d_ems_bg, scenarios[scen].pathways[pw]['CAC'], marker='o', color=color, markersize=5)
    plt.xlim(-1,0)
    plt.ylim(-250,500)
    plt.xlabel('Biogas climate mitigation potential [tCO2eq/MWh biogas]')
    plt.ylabel('Cost abatement cost [€/tCO2eq]')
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
    
    
def breakdown(scenarios, scen_plot, pw_plot):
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
    
    
    
    
    
    
    
    
    
    
    