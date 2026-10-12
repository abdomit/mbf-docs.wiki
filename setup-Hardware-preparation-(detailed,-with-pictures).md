# Hardware preparation \(detailed, with pictures\)



Some precautions have to be taken when installing the FMC cards on the FMC carrier AMC525.

# Installing FMC cards

First un-screw the front panel.


The two FMC cards just need to be plugged in the FMC connector, but unfortunately the mechanical tolerances are a bit tight and you cannot plug the FMC-500 due to the FPGA heat sink. You just have to gently pinch the heat sink with a pair of pliers.


After that the FMC-500 will fit in the FMC connector.


You can also add spacers (like [these ones](http://uk.farnell.com/duratool/dtrfahssffm2-5-10-5/standoff-hex-female-steel-10mm/dp/2505968)).


# Avoid short-circuits with DIO FMC card

Another mechanical tolerance issue was encounter regarding the DIO FMC card, leading to a short-circuit. The symptom of this problem was an LED from the front panel that was more intense than the second one, and its colour turned yellow instead of green. This LED was always shining even when it was not expected.

  


This was due to a short circuit between one leg of the LED and the grounded metallic frame of the AMC525.


To avoid this it is therefore advised to cut all the components' legs as short as possible.


And add an insulating rubber tape on the two FMC cards to avoid short-circuits.
