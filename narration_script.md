# Narration for the video (one paragraph per scene; the synthetic voiceover reads a lightly shortened version, 2:18 total)

**0:00 Title (9 s).** Hi, I'm Sakibul Islam Sazzad. For challenge 1.5, I predict photoluminescence of a halide perovskite film below the diffraction limit, using correlated AFM, with error bars.

**0:09 Problem (13 s).** The same 20 by 10 micron region was measured with AFM, time-resolved EFM, Kelvin probe and PL. The AFM resolves single wrinkles at 0.16 microns. The PL is blurred by optics and by carrier diffusion into half-micron pixels.

**0:22 Registration (13 s).** First I register the raw PL onto the AFM frame by matching it against blurred topography. That gives a flip, a 275-degree rotation and unit scale. Each PL pixel becomes a known footprint on the AFM grid, with a fitted PSF sigma of 0.6 microns.

**0:35 Method (12 s).** That footprint is a forward operator. The true PL is modelled as AFM features plus a smooth residual, and it must reproduce the measured PL once blurred. With Gaussian priors, the posterior mean and the per-pixel uncertainty are exact.

**0:47 Result (20 s).** Deconvolution alone gives a smooth map. The AFM-guided reconstruction resolves bright bands about one micron wide on individual wrinkle ridges. The line profile passes through the measured pixels, with a two-sigma band of about 50 counts.

**1:07 Validation (15 s).** On held-out 2.5-micron blocks predicted through the forward operator, R-squared is 0.71, against 0.41 without AFM. The error bars are calibrated: 72 and 97 percent coverage at one and two sigma.

**Physics.** PL is brighter on wrinkle ridges, where the EFM photo-charging dip is deeper. But PL lifetimes (11 to 14 nanoseconds) and the slow, ion-like recovery (about 300 microseconds) are both uniform. So ridges generate or emit more light; they do not recombine more slowly.

**1:37 Limits (13 s).** With synthetic ground truth, sub-PSF detail is recovered at a correlation of 0.98. Texture that no AFM channel sees is lost, and the error bars become over-confident there, so I report the uncertainty as model-conditional.

**1:50 Takeaways (10 s).** In short: a physics-first pipeline explains 71 percent of held-out PL from AFM, with honest uncertainty. It runs in two minutes on a laptop. The code is on GitHub. Thanks.
