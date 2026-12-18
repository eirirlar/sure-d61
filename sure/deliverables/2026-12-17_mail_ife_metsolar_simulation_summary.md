Subject: SuRE WP6: summary of the planned simulations of the Gen 2 floats

Hi all,

Here is a short summary of the simulation work we are discussing with IFE for the Gen 2 floats, so that everyone has the same picture. It will feed into deliverable D6.2, where we compare designs and choose the most promising prototypes.

There are three parts:

1. Array of 3x3 full-size modules (3DFloat and SiSim). IFE will look at how nine connected modules behave in waves. We have proposed a simplified Prototype 4 geometry that is easier to mesh: no small details, a flat 0.8 mm aluminium bottom plate, the glass and PV laminate as one plate, and the infill as one block of PU foam. The hinge rings and the bonds between PU, glass and aluminium are kept as designed. To limit the size of the model, we suggest simulating one hinge in detail and using its stiffness for the full array.

2. The hinge in detail (FEM). We have proposed six load cases and six measurement points, shown in the attached drawing. The goal is a hinge that takes the load around the connecting rod and keeps it away from the bonds to glass and aluminium, where water can get in. Starting values for the loads can be taken from public results from the SUREWAVE project.

3. Wind and waves at the outer edge. The main concern is that a wave lifts the outer module so that wind gets underneath. We have suggested starting with a hand calculation, followed by a small number of CFD and 3DFloat runs. The aim is one chart showing the wind speeds and wave heights where the edge stays down.

This connects to Metsolar's work in two places:

1. Infill. The model needs the stiffness and density of the infill, so results from the foam and honeycomb work can be used directly. In return, the simulations will show how much load the infill has to carry.
2. Adhesion. The simulations will estimate the stress in the PU-glass and PU-aluminium bonds. Adhesion results from Metsolar's box samples and from IFE's tests will show whether the bonds can take it.

The geometry and the load values are first proposals and will be adjusted as IFE sets up the models. I will send an update when we have the first results.

Best regards,
Eirik

Attachment: 2026-12-17_p4_hinge_load_cases_measurement_points.pdf
