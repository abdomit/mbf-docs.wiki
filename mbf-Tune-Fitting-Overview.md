# Tune Fitting Overview



This screen shows the result of tune fitting on detector data from the associated MBF IOC.

## PV Prefix Naming

The tune fitting PVs are provided by the tune fitting IOC which is run separately from the main MBF IOC.  The screens are created on the assumption that there are tune fitter PVs for each axis with the prefix `tune_prefix` set according to the axis name `$(device):$(axis)`.  All PVs described here are prefixed with `:TUNE`, so the overall prefix is `$(device):$(axis):TUNE`.

## Tune

The measured tune and phase are shown at the top of this page together with a control for selecting the source of the fitted tune.

| Title | PV | Description |
| --- | --- | --- |
| Tune | `:TUNE:TUNE` | Measured tune based on centre peak position or the maximum power, depending on `:TUNE:SELECT_S`. |
| Phase | `:TUNE:PHASE` | Measured tune phase. |
| Select tune | `:TUNE:SELECT_S` | Selects whether `:TUNE:TUNE` reflects the value of `:TUNE:CENTRE:TUNE` based on fitting the tune model, or aSelects one of the following sources for the value of `:TUNE:TUNE`:SettingSource PVDescriptionFitted`:TUNE:CENTRE:TUNE`Normal default: use tune computed from model fit to tune sweep.Maximum`:TUNE:ATMAX`Fall-back setting for use when tune fitting is failing: use position of maximum power for reported tune value.Tune PLL`:PLL:NCO:TUNE`If this is selected the frequency measured by <https://diamondlightsource.atlassian.net/wiki/spaces/DIAGTECHWEB/pages/851988/Tune+PLL> is reported as the system tune. |
| Setting | Source PV | Description |
| Fitted | `:TUNE:CENTRE:TUNE` | Normal default: use tune computed from model fit to tune sweep. |
| Maximum | `:TUNE:ATMAX` | Fall-back setting for use when tune fitting is failing: use position of maximum power for reported tune value. |
| Tune PLL | `:PLL:NCO:TUNE` | If this is selected the frequency measured by <https://diamondlightsource.atlassian.net/wiki/spaces/DIAGTECHWEB/pages/851988/Tune+PLL> is reported as the system tune. |

## Tune Fit

The measured and modelled tune and phase are shown at the top of this section.  In the middle parameters of the three largest peaks (with the largest in the centre, taken to be the tune measurement) are shown, and at the bottom the differences in tune parameters and other inferred information is shown.  All PVs are prefixed with `$(tune_prefix``)`, the peaks are prefixed with `$(side)` which is `:LEFT`, `:CENTRE`, `:RIGHT` as appropriate, and the differences are prefixed with `:LEFT` or `:RIGHT`.

| Title | PV | Description |
| --- | --- | --- |
| Valid | `:TUNE:$(side):VALID` | "Ok" if this peak was successfully fitted, "Invalid" otherwise.  If invalid then all other fields will return nan as value. |
| Tune | `:TUNE:$(side):TUNE` | Centre frequency of this peak. |
| Phase | `:TUNE:$(side):PHASE` | Phase of this peak. |
| Area | `:TUNE:$(side):AREA` | Area (computed as integral of power) of the peak in rather arbitrary units. |
| Width | `:TUNE:$(side):WIDTH` | Width of peak (at -3dB point) in tune units. |
| Height | `:TUNE:$(side):HEIGHT` | Height of peak in rather arbitrary units. |
| Delta Tune | `:TUNE:$(side):DTUNE` | Difference between selected side peak and the centre tune. |
| Delta Phase | `:TUNE:$(side):DPHASE` | Difference in phase between side peak and centre. |
| Rel. Area | `:TUNE:$(side):RAREA` | Ratio of the areas of the side and centre peaks. |
| Rel. Width | `:TUNE:$(side):RWIDTH` | Ratio of widths. |
| Rel. Height | `:TUNE:$(side):RHEIGHT` | Ratio of heights. |
| Synchrotron tune | `:TUNE:SYNCTUNE` | This is computed as half the difference between the left and right hand peaks.  Note that this measurement tends to disagree with the synchrotron tune as directly measured by LMBF! |
| Fit info | `:TUNE:LAST_ERROR` | This provides some information about the internal progress of the fitting algorithm. |
| Fit error | `:TUNE:FIT_ERROR` | This is a weighted assessment of how well the peak fitting has succeeded in matching the tune sweep. |
| Fit length | `:TUNE:FIT_LENGTH` | This records how many samples were used for the tune fit. |
| Fit time | `:TUNE:FIT_TIME` | Records how long this fit took to compute. |
| Tune at max power | `:TUNE:ATMAX` | This implements a simple fall-back tune fitting algorithm that should not fail: the frequency at maximum power is recorded here. |
