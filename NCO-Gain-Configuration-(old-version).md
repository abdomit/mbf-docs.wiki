(This is a 1.3 page)

![](images/storage/nco_gain.png)This pop-up page is used to edit the gain for any of the programmable NCOs.  The gain can be set by selecting from a range of fixed gains, entering a gain in dB, or entering a scalar fraction.  The following PVs are controlled here:



|  **Name**  |  **PV**  |  **Description**  | 
|  --- |  --- |  --- | 
| Db | :GAIN_DB_S | Gain can be entered as a value in dB from 0 down to around -90dB. | 
|  | :GAIN_S | Gain can be selected from a drop-down list of powers of 2 scalar gains from 0 to -84dB.  This option is backwards compatible with version 1.2 of MBF. | 
| Scalar | :GAIN_SCALAR_S | Gain can be entered as a scalar value in the range 0 to 1. | 
| Enable | :ENABLE_S | This NCO can be enabled or disabled without changing the overall gain setting. | 





*****

[[category.storage-team]] 
[[category.confluence]] 
