

| Waveform View | 
| I/Q 2-D View | 
|  --- | 
|  --- | 
| ![](images/storage/detwf.png)

 | 
| ![](images/storage/detiq.png)

 | 

These windows shows views of the most recent capture from the selected detector, illustrating the following waveform PVs (each PV prefixed with $(device):$(axis) and n running from 0 to 3):



| Title | PV | Description | 
|  --- |  --- |  --- | 
| Power | :DET:n:POWER | Logarithm in dB of the measured response.  The 0dB point is full scale for detector measurement. | 
| Phase | :DET:n:PHASE | Phase of the measured response in degrees. | 
| I/Q | :DET:n:I, :DET:n:Q | Raw I and Q measured response. | 

The X axis for all three graphs can be switched between Frequency scale (from PV :DET:SCALE) and Timebase (from PV :DET:TIMEBASE).  The maximum detected power (PV :DET:n:MAX_POWER) and capture overflow status (PV :DET:n:OUT_OVF) are shown, and the overall detector gain can be selected (PV :DET:n:SCALING_S). 



*****

[[category.storage-team]] 
[[category.confluence]] 
