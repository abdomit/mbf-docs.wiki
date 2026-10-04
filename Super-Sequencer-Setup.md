![](images/storage/ss.png)

This screen shows the offsets current programmed into the super sequencer and shows how long each programme will take.  The following PVs are on this screen:



| Title | PV | Description | 
|  --- |  --- |  --- | 
| Super Sequencer Offsets | :SEQ:SUPER:OFFSET_S | This waveform can be set to the super sequencer frequency offset to apply to each round of sequencer operation as the super sequencer steps through its states.  The points in this waveform are applied in ascending numerical order as the super sequencer counts down. | 
| Super count | :SEQ:SUPER:COUNT_S | This shows how many states of the super sequencer will be in use for the current programme. | 
| Reset Offsets | :SEQ:SUPER:RESET_S | Processing this PV (pressing this button) will reset the super sequencer offsets so that state n has frequency offset n. | 
| Capture count | :SEQ:LENGTH | This shows the number of samples in a single cycle of the sequencer. | 
|  | :SEQ:TOTAL:LENGTH | This shows the total number of samples to be captured taking the super sequencer into account. | 
| Duration | :SEQ:DURATION, :SEQ:DURATION:S | This shows the duration in turns and seconds of a single sequencer cycle. | 
|  | :SEQ:TOTAL:DURATION, :SEQ:TOTAL:DURATION:S | This shows the total duration in turns and in seconds of the complete sequencer programme. | 

A note on capture capacity.  The sequencer programme in the illustration above captures nearly 4M samples.  This will fit into detector memory, but only if at most two detectors are enabled.



*****

[[category.storage-team]] 
[[category.confluence]] 
