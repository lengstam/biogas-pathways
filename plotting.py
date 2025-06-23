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
            if all(x in scenarios[scen].full_scenario for x in scen_plot):
                if all(x in pw for x in pw_plot):
                    plt.plot(-scenarios[scen].pathways[pw]['End-use'].d_ems_mwh, scenarios[scen].pathways[pw]['End-use'].d_cost_mwh, marker='o', color='red', markersize=7)
                    # plt.plot(-scenarios[scen].pathways[pw]['CI reduction'], scenarios[scen].pathways[pw]['Cost change'], marker='o', color='red', markersize=7)
            # Define gas
            if 'upgr' in pw or 'meth' in pw:
                color = 'forestgreen'
            elif 'smr' in pw or 'mp' in pw:
                color = 'steelblue'
            # Plot
            plt.plot(-scenarios[scen].pathways[pw]['End-use'].d_ems_mwh, scenarios[scen].pathways[pw]['End-use'].d_cost_mwh, marker='o', color=color, markersize=5)
            # plt.plot(-scenarios[scen].pathways[pw]['CI reduction'], scenarios[scen].pathways[pw]['Cost change'], marker='o', color='red', markersize=7)
    plt.xlim(-1.5,0)
    plt.ylim(-200,1000)
    plt.xlabel('Emission reduction [kgCO2eq/MWh]')
    plt.ylabel('Cost difference [€/MWh]')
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
    
    
    
    
    
    
    
    
    
    
    