Subject: Simplified Prototype 4 geometry for the 3x3 simulation

Hi Hallvard and Gulshan,

For the 3x3 simulation of full-size modules in 3DFloat and SiSim, we suggest simplifying the Prototype 4 geometry as follows, so that it is easy to mesh.

What we remove or simplify:

1. Grounding pins, cable stubs and screw holes are removed.
2. The connecting rods become plain cylinders, without the holes and angled cuts at the ends. Neighbouring modules share one rod, so there are 12 rods inside the 3x3 array.
3. The aluminium frame gets a constant profile, without small lips and bevels.
4. The bottom plate is a flat 0.8 mm aluminium sheet, without pressed cups.
5. The glass and PV laminate is one plate with equivalent stiffness and weight.
6. The infill, which was not in the April model, is added as one plain block of PU foam.
7. All nine modules are identical, so we send one module and its rods, and you copy them in SiSim.

What we keep as designed, since this is where we need the stresses:

1. The thickness and width of the hinge rings, and the spacing between them.
2. The fillets where the rings meet the PU around the frame.
3. The bonded surfaces between PU and glass, and between PU and aluminium.
4. The height difference between the rings on opposite sides of the module.

The full-size module is 2384 x 1303 mm. We keep the hinge cross-section and ring spacing from Prototype 4 and add more rings along the longer edges.

Nine modules with full hinge detail will probably be too heavy to run. We suggest modelling one hinge joint in detail in SiSim to find its stiffness, using that stiffness for the 3x3 array in 3DFloat, and then applying the highest hinge forces from 3DFloat to the detailed joint.

Could you let us know:

1. Do these simplifications work for you, and is there anything else that makes meshing difficult?
2. Can SiSim use shell elements for the bottom plate, or do you need it as a solid?
3. Can the rods rotate and slide inside the rings in the model, or are they bonded?
4. What data do you need from us to model the PU as a non-linear material?
5. Which STEP version do you prefer, and should we deliver one solid per material with matching contact faces?

Once you have confirmed, we will prepare the STEP file.

Best regards,
Eirik
