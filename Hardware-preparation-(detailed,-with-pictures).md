* [Installing FMC cards](#installing-fmc-cards)
* [Avoid short-circuits with DIO FMC card](#avoid-short-circuits-with-dio-fmc-card)


Some precautions have to be taken when installing the FMC cards on the FMC carrier AMC525.


# Installing FMC cards
First un-screw the front panel.

![](images/storage/Install_01.jpg)

The two FMC cards just need to be plugged in the FMC connector, but unfortunately the mechanical tolerances are a bit tight and you cannot plug the FMC-500 due to the FPGA heat sink. You just have to gently pinch the heat sink with a pair of pliers.

![](images/storage/Install_02.jpg)

After that the FMC-500 will fit in the FMC connector.

![](images/storage/Install_04.jpg)

You can also add spacers (like [these ones](http://uk.farnell.com/duratool/dtrfahssffm2-5-10-5/standoff-hex-female-steel-10mm/dp/2505968)).

![](images/storage/Install_03.jpg)


# Avoid short-circuits with DIO FMC card
Another mechanical tolerance issue was encounter regarding the DIO FMC card, leading to a short-circuit. The symptom of this problem was an LED from the front panel that was more intense than the second one, and its colour turned yellow instead of green. This LED was always shining even when it was not expected.



![](images/storage/Install_05.jpg)

This was due to a short circuit between one leg of the LED and the grounded metallic frame of the AMC525.

![](images/storage/Install_06.jpg)

To avoid this it is therefore advised to cut all the components' legs as short as possible.

![](images/storage/Install_08.jpg)

And add an insulating rubber tape on the two FMC cards to avoid short-circuits.

![](images/storage/Install_09.jpg)



*****

[[category.storage-team]] 
[[category.confluence]] 
