Subject: FEM simulations of the Prototype 4 hinge: load cases, inputs and expected loads

Hi Hallvard and Gulshan,

For the FEM simulations of the hinge, I have attached a drawing (PDF) with six load cases, 1a to 1f, and six measurement points, 2a to 2f. The goal is a hinge that takes the load around the rod (2d and 2f) and keeps it away from the bonds to glass and aluminium (2a, 2b, 2c and 2e), since those bonds are where water can get in.

The input ranges can be estimated from the open SUREWAVE articles and datasets. Balram Panjwani at SINTEF can give you these, along with the other public SUREWAVE reports. Please use them when you set the input parameters. The most useful ones are:

1. Bunnik et al. 2026, hydrodynamic simulations of a 2 MW farm (doi.org/10.3390/en19071609). Figure 20 gives the forces between modules in 50-year storms, and Table 3 gives the hinge stiffness used.
2. van der Zanden et al. 2024, wave basin tests (doi.org/10.3390/en17092059), with the dataset at doi.org/10.5281/zenodo.10960432. It has measured module motions, which can be used as imposed movements. Hinge forces were not measured.
3. SUREWAVE D6.3, SINTEF's tests and FEM model of an earlier version of this hinge. It is the best case for checking your model.
4. SUREWAVE D6.1, with PU material data (doi.org/10.5281/zenodo.22830589). The stiffness is about 41 MPa at 5 % strain, and Poisson's ratio is close to 0.5.

Suggested starting values, to be refined with the sources above. The forces are read from Figure 20 in Bunnik et al. and divided by the 1.88 m module edge. The three steps are roughly a typical hinge, a heavily loaded hinge and the most loaded hinge in the farm.

1a, XY bending: 0.5, 1 and 2 degrees. This is my own guess, since the articles give no loads for this case.
1b, XZ bending: 5, 10 and 20 degrees between the modules. A wave 1 m high and 15 m long gives about 6 to 12 degrees.
1c, XY compression: 5, 10 and 20 kN per metre of joint.
1d, XY stretch: 5, 10 and 20 kN per metre of joint.
1e, YZ bending: 5, 10 and 40 kNm on the whole joint.
1f, XZ shear: 1, 4 and 8 kN per metre of joint.

These are loads for an offshore site in the Mediterranean, with Generation 1 floats and heavy marine growth, so they should be on the high side for us. The highest loads came in short, steep waves with a significant wave height of about 1.5 to 2.5 m, so they are also relevant closer to shore.

We don't know the loads at the measurement points yet, but here are my guesses. They are simple hand estimates, assuming a ring wall of about 4 mm and rings covering half of the joint length.

2d and 2f, PU around the rod: about 1 MPa for a typical hinge and 4 to 5 MPa for the most loaded one in stretch. Local peaks could pass 10 MPa. For comparison, SINTEF's model of the earlier hinge gave 11 MPa just before the parts came loose.
2e, back of the frame: about 0.1 MPa typical and 0.5 MPa at the highest load, mainly in stretch (1d) and shear (1f).
2a and 2b, top of the frame and glass: about 0.1 to 0.2 MPa typical and 0.5 to 1 MPa at the highest load, mainly in bending (1b) and stretch (1d). 2b is the point I worry about most, since the glass bond came loose on Prototype 3 in steep waves.
2c, bottom plate: about 0.1 MPa typical and 0.5 MPa at the highest load, mainly in stretch (1d).

The stress at the edges of the bonds could be several times higher than these averages.

I also expect the two modules to behave differently, because the rod sits well below the frame on the higher module and close to mid-height on the lower one. In stretch, the bottom plate bond (2c) on the higher module is probably the most exposed. In compression, it is probably the glass bond (2b) on the same module.

If time is limited, I suggest starting with 1b, 1d and 1f, since they are closest to what happens in waves. The bond stresses can then be compared with your adhesion tests on Prototype 3.

Best regards,
Eirik

Attachment: 2026-12-17_p4_hinge_load_cases_measurement_points.pdf
