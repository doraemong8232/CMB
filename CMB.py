pip install healpy
import matplotlib.pyplot as plt
import numpy as np
import healpy as hp
NSIDE = 32
print(
    "Approximate resolution at NSIDE {} is {:.2} deg".format(NSIDE, hp.nside2resol(NSIDE, arcmin=True) / 60)
)
NPIX = hp.nside2npix(NSIDE)
print(NPIX)
m = np.arange(NPIX)
hp.mollview(m, title="Mollview image RING")
hp.graticule()
plt.show()
wmap_map_I = hp.read_map("gamil-sunjidoo/CMB/wmap_imap_r9_9yr_K1_v5.fits")
