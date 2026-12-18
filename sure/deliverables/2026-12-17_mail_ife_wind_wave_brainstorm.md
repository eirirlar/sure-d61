Subject: Ideas for wind and waves at the outer edge

Hi Hallvard and Gulshan,

Thanks for suggesting that we look at wind loads at the edges. Here is some brainstorming on how to combine wind and waves, keep the work small and still get results we can use in the design.

The case we are most concerned about is a wave lifting the outer module so that wind gets underneath. The lift then grows as the module tilts, until the next row follows. A useful result would be one simple chart of wind speed against wave height, showing where the outer edge stays down.

Three possible levels of detail:

A. Hand calculation. Compare the wind lift on a tilted edge module with its weight and the holding force from the hinge. This is quick and shows which wind speeds matter.
B. CFD and 3DFloat used separately. CFD gives the wind forces for a few fixed module positions, and 3DFloat uses them as a lookup table while the modules move in the waves.
C. Fully coupled CFD with wind, waves and moving modules. This is the most complete, but probably too heavy for a design study.

Starting with A and then moving to B looks like the best balance. C could be saved for a single check case, if it is needed at all.

Ideas for keeping B small:

1. Model one line of modules, for example 6 to 10, with wind and waves straight towards the edge.
2. Run the CFD in 2D with fixed positions: tilt of 0, 5, 10 and 15 degrees, with the gap under the edge open or closed. That is fewer than ten runs.
3. Run the CFD at one wind speed and scale the forces with wind speed squared.
4. Use separate wind forces only for the two or three outermost modules, and one common value for the rest.
5. In 3DFloat, use regular waves and a constant gust speed. For example, flat water and wave heights of 0.5, 1.0 and 1.5 m, at 20, 30 and 40 m/s. That is 12 runs.
6. Use a simple failure criterion: the edge module does not come back down before the next wave.
7. Take only the one or two worst cases into SiSim, with the same detailed hinge model as for the 3x3 work.

Once the base case works, the same 12 runs could be repeated to compare design changes:

1. Heavier edge modules, or ballast in the outer rods.
2. A skirt or a rounded profile along the edge, to keep wind from getting underneath.
3. Mooring lines that hold the edge down.
4. Stiffer hinges in the outer rows.
5. The outer row lost, to see whether the next row stays down.

Things that could wait: irregular waves, fatigue and breakwaters. Wind at an angle and the corner modules fit well as a second step, since the corners may see higher lift than the 2D model shows.

Ideas for checking the model against reality:

1. Lift the edge of a few connected prototypes and measure the force and the hinge bending.
2. Put wind and tilt sensors on the edge modules at Skien havn, to get full-scale data later.

Even the first steps would be useful for us. The hand calculation gives a first estimate of the critical wind speed, the 2D CFD gives wind forces for the edge design, and the 12 runs in 3DFloat give the chart. Each step gives a result we can use in D6.2, even if the next one takes longer.

Best regards,
Eirik
