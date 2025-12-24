# -*- coding: utf-8 -*-
"""
Created on Wed Aug 20 13:03:50 2025

@author: prags
"""

# import cosmics
import numpy as np

import matplotlib.pylab as plt

plt.close('all')
plt.figure(figsize=(15, 14))

bw, bf = np.loadtxt('D:/V612_Sct/spectral evolution plot/normalized_text/day_10_45_norm.txt', unpack = True)
#cw, cf = np.loadtxt('com_text', unpack = True) 
#sdw, sdf = np.loadtxt('sdss23py.txt', unpack = True)

        
plt.plot(bw, bf +0.8, 'k-', label = "10_45", rasterized=True)

plt.xlabel('Wavelength ($\AA$)', fontsize = 20)
plt.ylabel('Arbitrary flux', fontsize=20)
plt.xticks(np.arange(5000, 9000, 200), fontsize = 20)

plt.yticks(fontsize = 20)
#plt.legend(loc='best', numpoints=1).get_frame().set_alpha(0.5)
#plt.ticklabel_format(style='sci', axis='y', scilimits=(0,0))


#####################################################################

bw, bf = np.loadtxt('D:/V612_Sct/spectral evolution plot/normalized_text/day_10_87_norm.txt', unpack = True)



plt.plot(bw, bf + 2.7, 'k-', label = "10_87", rasterized=True)

plt.xlabel('Wavelength ($\AA$)', fontsize = 20)
plt.ylabel('Arbitrary flux', fontsize=20)
plt.xticks(np.arange(4000, 8000, 400), fontsize = 20)
plt.ylim(2.38, 3.8)
plt.xlim(4000,8000)
plt.yticks(fontsize = 20)
#plt.legend(loc='best', numpoints=1).get_frame().set_alpha(0.5)
#plt.ticklabel_format(style='sci', axis='y', scilimits=(0,0))
#####################################################################

#####################################################################
bw, bf = np.loadtxt('D:/V612_Sct/spectral evolution plot/normalized_text/day_12_93_norm.txt', unpack = True)
#cw, cf = np.loadtxt('com_text', unpack = True) 
#sdw, sdf = np.loadtxt('sdss23py.txt', unpack = True)

#z_test = 0.5383 
#bf = (bf / 10**5) * 0.007 / 0.0016
#npix= 30
#smbf = np.convolve(bf, np.ones(npix)/float(npix), mode='same')

plt.plot(bw, bf+5, 'k-', label = "12_93", rasterized=True)

#plt.plot(cw, smcf, 'k-', alpha = 0.3, label = 'Companion')
#plt.plot(sdw_obs,sdf, 'r-', label = 'Reference')
plt.xlabel('Wavelength ($\AA$)', fontsize = 20)
plt.ylabel('Arbitrary flux', fontsize=20)
plt.xticks(np.arange(4000, 8400, 400), fontsize = 20)
plt.xlim(4000,8001)
plt.ylim(2.6, 3.8)
plt.yticks(fontsize = 18)
#plt.legend(loc='best', numpoints=1).get_frame().set_alpha(0.5)
#plt.ticklabel_format(style='sci', axis='y', scilimits=(0,0))

#####################################################################

#####################################################################
bw, bf = np.loadtxt('D:/V612_Sct/spectral evolution plot/normalized_text/day_14_88_norm.txt', unpack = True)
#cw, cf = np.loadtxt('com_text', unpack = True) 
#sdw, sdf = np.loadtxt('sdss23py.txt', unpack = True)


plt.plot(bw, bf +7, 'k-', label = "14_88", rasterized=True)

#plt.plot(cw, smcf, 'k-', alpha = 0.3, label = 'Companion')
#plt.plot(sdw_obs,sdf, 'r-', label = 'Reference')
plt.xlabel('Wavelength ($\AA$)', fontsize = 20)
plt.ylabel('Arbitrary flux', fontsize=20)
plt.xticks(np.arange(4000, 8400, 400), fontsize = 20)
plt.xlim(4000,8001)
plt.ylim(2.6, 3.8)
plt.yticks(fontsize = 18)
#plt.legend(loc='best', numpoints=1).get_frame().set_alpha(0.5)
#plt.ticklabel_format(style='sci', axis='y', scilimits=(0,0))

#####################################################################


#####################################################################
bw, bf = np.loadtxt('D:/V612_Sct/spectral evolution plot/normalized_text/day_16_45_norm.txt', unpack = True)
#cw, cf = np.loadtxt('com_text', unpack = True) 
#sdw, sdf = np.loadtxt('sdss23py.txt', unpack = True)


plt.plot(bw, bf +9.1, 'k-', label = "16_45", rasterized=True)

#plt.plot(cw, smcf, 'k-', alpha = 0.3, label = 'Companion')
#plt.plot(sdw_obs,sdf, 'r-', label = 'Reference')
plt.xlabel('Wavelength ($\AA$)', fontsize = 20)
plt.ylabel('Arbitrary flux', fontsize=20)
plt.xticks(np.arange(4000, 8400, 400), fontsize = 20)
plt.xlim(4000,8001)
plt.ylim(2.6, 3.8)
plt.yticks(fontsize = 18)
#plt.legend(loc='best', numpoints=1).get_frame().set_alpha(0.5)
#plt.ticklabel_format(style='sci', axis='y', scilimits=(0,0))

#####################################################################


#####################################################################
bw, bf = np.loadtxt('D:/V612_Sct/spectral evolution plot/normalized_text/day_17_05_norm.txt', unpack = True)
#cw, cf = np.loadtxt('com_text', unpack = True) 
#sdw, sdf = np.loadtxt('sdss23py.txt', unpack = True)


plt.plot(bw, bf +11.2, 'k-', label = "17_05", rasterized=True)

#plt.plot(cw, smcf, 'k-', alpha = 0.3, label = 'Companion')
#plt.plot(sdw_obs,sdf, 'r-', label = 'Reference')
plt.xlabel('Wavelength ($\AA$)', fontsize = 20)
plt.ylabel('Arbitrary flux', fontsize=20)
plt.xticks(np.arange(4000, 9000, 400), fontsize = 20)
plt.xlim(4000,8001)
plt.ylim(0.0, 15)
plt.yticks(fontsize = 20)
#plt.legend(loc='best', numpoints=1).get_frame().set_alpha(0.5)
#plt.ticklabel_format(style='sci', axis='y', scilimits=(0,0))

#####################################################################

#####################################################################
bw, bf = np.loadtxt('D:/V612_Sct/spectral evolution plot/normalized_text/day_17_49_norm.txt', unpack = True)
#cw, cf = np.loadtxt('com_text', unpack = True) 
#sdw, sdf = np.loadtxt('sdss23py.txt', unpack = True)


#plt.plot(bw, bf +11.2, 'k-', label = "17_49", rasterized=True)

#plt.plot(cw, smcf, 'k-', alpha = 0.3, label = 'Companion')
#plt.plot(sdw_obs,sdf, 'r-', label = 'Reference')
plt.xlabel('Wavelength ($\AA$)', fontsize = 20)
plt.ylabel('Normalized flux', fontsize=20)
plt.xticks(np.arange(4000, 9000, 400), fontsize = 20)
plt.xlim(4000,8001)
plt.ylim(0.0, 15)
plt.yticks(fontsize = 20)
#plt.legend(loc='best', numpoints=1).get_frame().set_alpha(0.5)
#plt.ticklabel_format(style='sci', axis='y', scilimits=(0,0))

#####################################################################




#####################################################################

#plt.text(7400, 6.,"$t_{peak} = 40$", color = 'red', fontsize = 20)
plt.text(4200, 2.2, "H$\\delta$", color = 'black')
plt.text(4730, 2.2, "H$\\beta$", color = 'black')
#plt.text(5050, 3.75, "[O III]", color = 'red')
plt.text(5020, 2.4, "He I", color = 'black')
plt.text(5020, 2.1, "5016", color = 'magenta', fontsize=16)
    
plt.text(4550, 2.4, "N III", color = 'black')
plt.text(4550, 2.1, "4638", color = 'red', fontsize=16)

plt.text(5900, 2.4, "He I", color = 'black')
plt.text(5900, 2.1, "5876", color = 'magenta', fontsize=16)
plt.text(6400, 2.4, "H$\\alpha$", color = 'black')
plt.text(6650, 2.4, "He I", color = 'black')
plt.text(6650, 2.1, "6678", color = 'magenta', fontsize=16)

plt.text(6930, 2.4, "He I", color = 'black')
plt.text(6930, 2.1, "7065", color = 'magenta', fontsize=16)
plt.text(5620, 2.4, "N II", color = 'black')
plt.text(5620, 2.1, "5679", color = 'red', fontsize=16)

plt.text(7150, 2.5, "[10]", color = 'black')
plt.text(7150, 3.9, "[11]", color = 'black')
plt.text(7150, 6.1, "[12]", color = 'black')
plt.text(7150, 8.3, "[14]", color = 'black')
plt.text(7150, 10.5, "[16]", color = 'black')
plt.text(7150, 12.7, "[17]", color = 'black')
#plt.text(7150, 12.8, "[17_49]", color = 'red')

plt.text(4900, 6.5, "FeII", color = 'black')
plt.text(4900, 6.2, "(42)", color = 'blue', fontsize=16)
plt.text(5100, 6.7, "Fe II", color = 'black')
plt.text(5100, 6.4, "(42)", color = 'blue', fontsize=16)
plt.text(5300, 6.5, "Fe II", color = 'black')
plt.text(5300, 6.2, "(48,49)", color = 'blue', fontsize=16)
#plt.text(6650, 6.0, "He I", color = 'red')
#plt.text(7000, 6.0, "He I", color = 'red')
plt.text(4500, 6.5, "Fe II", color = 'black')
plt.text(4500, 6.2, "(37,38)", color = 'blue', fontsize=16)
'''

plt.text(5020, 9., "He I", color = 'black')
plt.text(5020, 8.75, "5016", color = 'magenta', fontsize=16)
plt.text(5650, 9., "[N II]", color = 'black')
plt.text(5640, 8.75, "5755", color = 'red', fontsize=16)
plt.text(5880, 8.9, "He I", color = 'black')
plt.text(5880, 8.65, "5876", color = 'magenta', fontsize=16)
#plt.text(6650, 7.0, "He I", color = 'red')
#plt.text(7000, 7.0, "He I", color = 'red')
plt.text(4550, 9.2, "N III", color = 'black')
plt.text(4550, 8.95, "4638", color = 'red', fontsize=16)

plt.text(4450, 11.9, "NIII", color = 'black')
plt.text(4450, 11.7, "4638", color = 'red', fontsize=16)
plt.text(4950, 11.5, "[O III]", color = 'red')
plt.text(5100, 11.8, "[O III]", color = 'black')
plt.text(5100, 11.55, "5007", color = 'green', fontsize=16)
plt.text(5650, 12, "[N II]", color = 'black')
plt.text(5650, 11.75, "5755", color = 'red', fontsize=16)
plt.text(7000, 12, "He I", color = 'black')
plt.text(7000, 11.8, "7065", color = 'magenta', fontsize=16)
plt.text(7350, 12, "[O II]", color = 'black')
plt.text(7350, 11.8, "7320", color = 'green', fontsize=16)
plt.text(5880, 11.6, "He I", color = 'black')
plt.text(5880, 11.4, "5876", color = 'magenta', fontsize=16)

'''

plt.text (5016,1.2, '|', color = 'magenta', fontsize = 20)
plt.text (4340,1.2, '|', color = 'black', fontsize = 20)
plt.text (4861,1.2, '|', color = 'black', fontsize = 20)
plt.text (6563,1.2, '|', color = 'black', fontsize = 20)
plt.text (5679,1.2, '|', color = 'red', fontsize = 20)
plt.text (5876,1.2, '|', color = 'magenta', fontsize = 20)
plt.text (6678,1.2, '|', color = 'magenta', fontsize = 20)
plt.text (7065,1.2, '|', color = 'magenta', fontsize = 20)
plt.text (4638,1.2, '|', color = 'red', fontsize = 20)


plt.text (4924,5.4, '|', color = 'blue', fontsize = 20)
plt.text (5169,5.4, '|', color = 'blue', fontsize = 20)
plt.text (5018,5.4, '|', color = 'blue', fontsize = 20)
plt.text (5198,5.4, '|', color = 'blue', fontsize = 20)
plt.text (5235,5.4, '|', color = 'blue', fontsize = 20)
plt.text (5265,5.4, '|', color = 'blue', fontsize = 20)
plt.text (5276,5.4, '|', color = 'blue', fontsize = 20)
plt.text (5287,5.4, '|', color = 'blue', fontsize = 20)
plt.text (5317,5.4, '|', color = 'blue', fontsize = 20)
plt.text (5363,5.4, '|', color = 'blue', fontsize = 20)
plt.text (5425,5.4, '|', color = 'blue', fontsize = 20)

plt.text (4491,5.4, '|', color = 'blue', fontsize = 20)
plt.text (4501,5.4, '|', color = 'blue', fontsize = 20)
plt.text (4515,5.4, '|', color = 'blue', fontsize = 20)
plt.text (4523,5.4, '|', color = 'blue', fontsize = 20)
plt.text (4549,5.4, '|', color = 'blue', fontsize = 20)
plt.text (4556,5.4, '|', color = 'blue', fontsize = 20)
plt.text (4584,5.4, '|', color = 'blue', fontsize = 20)

'''
plt.text (7773,3.8, '|', color = 'green', fontsize = 20)


plt.text (5876,8., '|', color = 'magenta', fontsize = 20)
#plt.text (6678,8., '|', color = 'magenta', fontsize = 20)
#plt.text (7065,8., '|', color = 'magenta', fontsize = 20)
plt.text (5016,8., '|', color = 'magenta', fontsize = 20)
plt.text (5755,8., '|', color = 'red', fontsize = 20)
plt.text (4638,8., '|', color = 'red', fontsize = 20)



plt.text (5007,10.9, '|', color = 'green', fontsize = 20)
plt.text (5755,10.6, '|', color = 'red', fontsize = 20)
plt.text (5876,10.6, '|', color = 'magenta', fontsize = 20)
plt.text (7320,11, '|', color = 'green', fontsize = 20)
plt.text (7065,11, '|', color = 'magenta', fontsize = 20)
plt.text (4638,10.9, '|', color = 'red', fontsize = 20)
'''


#####################################################################
#plt.text(4050, 3.625, "R$\\approx$ 14000", color = 'black')
#plt.text(4050, 3.255, "R$\\approx$ 1000", color = 'blue')
#plt.text(4050, 2.98, "R$\\approx$ 14000", color = 'green')
#plt.text(4050, 2.7, "R$\\approx$ 1500", color = 'm')
#####################################################################
plt.ylim(0.5, 13.5)
plt.title("V612 Sct spectral evolution 1")

plt.xticks(np.arange(4200, 7800, 400), fontsize=20)  # evenly spaced ticks
plt.xlim(4200, 7410)  # consistent wavelength range
#plt.grid(which='both', linestyle='--', linewidth=0.5, alpha=0.7)
plt.grid(False)
plt.tick_params(width=3,length=8)
plt.tick_params(which='minor', width=2,length=4)
plt.rcParams.update({'font.size': 20})
plt.tight_layout()
plt.savefig('V612_Sct_main_spec_1.pdf')
#plt.savefig('test')
#plt.plot(x,y, 'k--')
#####################################################################

plt.show()
