# Bunch by Bunch FIR - comment

*by Guenther Rehm, May 24, 2018*

Not related to software, but it is nice these filters can be externally verified with a VNA. Measure S-parameter from ADC to DAC:

1) transverse filter: sweep shows exactly one revolution bandwidth, bright yellow FIR 2/8, dark yellow FIR 1/8, blue straight trough.

![](images/fir_com_1.png)

2) transverse filter FIR 2/8, now with wider sweep, showing repetition every revolution harmonic.

![](images/fir_com_2.png)

3) longitudinal filter FIR 2/8 with decimation 10. Same sweep as above, filter passbands move closer together around revolution harmonics.

![](images/fir_com_3.png)
